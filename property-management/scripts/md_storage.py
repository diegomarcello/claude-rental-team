"""Local SQLite database and optional copy to MongoDB or Supabase."""
import hashlib
import json
import re
import sqlite3
import urllib.error
import urllib.parse
import urllib.request

LOOPBACK = ("localhost", "127.0.0.1", "::1")
SCHEMA = """
create table if not exists listings (
  key text primary key, source_id text not null, url text not null, status text not null,
  data text not null, first_seen text not null, last_seen text not null, changed_at text not null,
  synced text not null default '');
create table if not exists history (key text not null, at text not null, event text not null, detail text not null);
create table if not exists runs (source_id text not null, at text not null, summary text not null);
"""
SUPABASE_SQL = """create table if not exists public.{table} (
  key text primary key,
  source_id text not null,
  url text not null,
  status text not null,
  data jsonb not null,
  first_seen timestamptz not null,
  last_seen timestamptz not null,
  changed_at timestamptz not null
);
-- No policy is created: only a secret key can read or write this table.
alter table public.{table} enable row level security;
"""


class StorageError(Exception):
    """A problem the user can fix."""


def key_of(source_id, url):
    return hashlib.sha256(f"{source_id}\n{url}".encode()).hexdigest()[:32]


class Database:
    def __init__(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(path)
        self.connection.row_factory = sqlite3.Row
        self.connection.executescript(SCHEMA)

    def close(self):
        self.connection.commit()
        self.connection.close()

    def _event(self, key, at, event, detail):
        self.connection.execute("insert into history values (?,?,?,?)",
                                (key, at, event, json.dumps(detail, ensure_ascii=False)))

    def upsert(self, source_id, url, record, at, partial=False):
        """Return 'new', 'changed' or 'same'. A partial record keeps the values it does not bring."""
        key = key_of(source_id, url)
        old = self.connection.execute("select * from listings where key=?", (key,)).fetchone()
        if not old:
            self.connection.execute("insert into listings values (?,?,?,?,?,?,?,?,'')",
                                    (key, source_id, url, "active", json.dumps(record, ensure_ascii=False), at, at, at))
            self._event(key, at, "new", record)
            return "new"
        before = json.loads(old["data"])
        after = {**before, **record} if partial else record
        changes = {f: [before.get(f), after.get(f)] for f in sorted(set(before) | set(after))
                   if before.get(f) != after.get(f)}
        back = old["status"] != "active"
        changed = bool(changes) or back
        self.connection.execute(
            "update listings set data=?, status='active', last_seen=?, changed_at=? where key=?",
            (json.dumps(after, ensure_ascii=False), at, at if changed else old["changed_at"], key))
        if changed:
            self._event(key, at, "returned" if back else "changed", changes)
        return "changed" if changed else "same"

    def mark_gone(self, source_id, seen, at):
        gone = [r["key"] for r in self.connection.execute(
            "select key from listings where source_id=? and status='active'", (source_id,)) if r["key"] not in seen]
        for key in gone:
            self.connection.execute("update listings set status='gone', changed_at=? where key=?", (at, key))
            self._event(key, at, "gone", {})
        return len(gone)

    def log_run(self, source_id, at, summary):
        self.connection.execute("insert into runs values (?,?,?)", (source_id, at, json.dumps(summary, ensure_ascii=False)))

    def rows(self):
        for row in self.connection.execute("select * from listings order by first_seen desc, key"):
            yield {**{k: row[k] for k in ("key", "source_id", "url", "status", "first_seen", "last_seen",
                                          "changed_at", "synced")}, "data": json.loads(row["data"])}

    def history_since(self, since):
        query = ("select h.at, h.event, h.detail, l.source_id, l.url, l.data from history h "
                 "join listings l on l.key = h.key where h.at >= ? order by h.at")
        for row in self.connection.execute(query, (since,)):
            data = json.loads(row["data"])
            yield {"at": row["at"], "event": row["event"], "source_id": row["source_id"], "url": row["url"],
                   "title": data.get("title"), "detail": json.loads(row["detail"])}

    def purge_gone(self, before):
        keys = [r["key"] for r in self.connection.execute(
            "select key from listings where status='gone' and changed_at < ?", (before,))]
        for key in keys:
            self.connection.execute("delete from listings where key=?", (key,))
            self.connection.execute("delete from history where key=?", (key,))
        return len(keys)

    def mark_synced(self, rows):
        self.connection.executemany("update listings set synced=? where key=?",
                                    [(row["stamp"], row["key"]) for row in rows])
        self.connection.commit()


# ---------------------------------------------------------------- external copy

def validate_sync(sync):
    kinds = {"none": {}, "mongodb": {"uri_env": "RT_MONGODB_URI", "database": "rental_team",
                                     "collection": "market_listings"},
             "supabase": {"url": None, "key_env": "SUPABASE_SECRET_KEY", "table": "market_listings"}}
    if not isinstance(sync, dict) or sync.get("type") not in kinds:
        raise StorageError(f"sync.type must be one of: {', '.join(kinds)}")
    defaults = kinds[sync["type"]]
    unknown = set(sync) - set(defaults) - {"type"}
    if unknown:
        raise StorageError(f"unknown sync keys: {', '.join(sorted(unknown))}. "
                           "Addresses with passwords and keys never go in this file.")
    result = {"type": sync["type"], **defaults, **{k: v for k, v in sync.items() if k != "type"}}
    if any(not isinstance(v, str) or not v for v in result.values()):
        raise StorageError("sync settings must all be filled with text")
    for key in ("database", "collection", "table"):
        if key in result and not re.fullmatch(r"[a-z_][a-z0-9_]{0,62}", result[key]):
            raise StorageError(f"sync.{key}: lowercase letters, digits and '_'")
    for key, suffix in (("uri_env", "_URI"), ("key_env", "_KEY")):
        if key in result and not re.fullmatch(rf"[A-Z][A-Z0-9_]*{suffix}", result[key]):
            raise StorageError(f"sync.{key} is the NAME of an environment variable ending in {suffix}")
    if "url" in result:
        parts = urllib.parse.urlsplit(result["url"])
        if (not parts.hostname or parts.username or parts.query or parts.fragment
                or not (parts.scheme == "https" or (parts.scheme == "http" and parts.hostname in LOOPBACK))):
            raise StorageError("sync.url must be an https address without credentials")
        result["url"] = result["url"].rstrip("/")
    return result


def _secret(env, name):
    value = env.get(name, "")
    if not value:
        raise StorageError(f"set the environment variable {name} in your terminal (do not paste it in the chat)")
    return value


def destination(sync, env):
    """Where data would go, without credentials. Empty for this computer."""
    if sync["type"] == "none":
        return ""
    if sync["type"] == "supabase":
        parts = urllib.parse.urlsplit(sync["url"])
        return "" if parts.hostname in LOOPBACK else f"Supabase {parts.netloc}, table {sync['table']}"
    uri = _secret(env, sync["uri_env"])
    match = re.match(r"^(mongodb(?:\+srv)?)://(?:[^@/]*@)?([^/?]+)", uri)
    if not match:
        raise StorageError(f"{sync['uri_env']} is not a mongodb:// or mongodb+srv:// address")
    hosts = [h.rsplit(":", 1)[0].strip("[]") for h in match.group(2).split(",")]
    if all(h in LOOPBACK for h in hosts):
        return ""
    return f"MongoDB {match.group(2)}, {sync['database']}.{sync['collection']}"


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def _supabase(sync, env, rows):
    key = _secret(env, sync["key_env"])
    headers = {"apikey": key, "Content-Type": "application/json",
               "Prefer": "resolution=merge-duplicates,return=minimal"}
    if key.startswith("eyJ"):  # legacy service_role keys are tokens and also go here
        headers["Authorization"] = f"Bearer {key}"
    handlers = [_NoRedirect()]
    if urllib.parse.urlsplit(sync["url"]).hostname in LOOPBACK:
        handlers.append(urllib.request.ProxyHandler({}))
    request = urllib.request.Request(f"{sync['url']}/rest/v1/{sync['table']}?on_conflict=key",
                                     data=json.dumps(rows).encode(), headers=headers, method="POST")
    try:
        with urllib.request.build_opener(*handlers).open(request, timeout=60):
            pass
    except urllib.error.HTTPError as error:
        with error:
            detail = error.read(300).decode("utf-8", "replace").replace(key, "[key]")
        raise StorageError(f"Supabase answered {error.code}: {detail}") from error
    except (urllib.error.URLError, OSError) as error:
        raise StorageError(f"could not reach Supabase: {getattr(error, 'reason', error)}") from error


def _mongo(sync, env, rows):
    try:
        from pymongo import MongoClient, UpdateOne
    except ImportError as error:
        raise StorageError("install the MongoDB driver: pip install pymongo") from error
    uri = _secret(env, sync["uri_env"])
    client = None
    try:
        client = MongoClient(uri, serverSelectionTimeoutMS=10_000)
        client[sync["database"]][sync["collection"]].bulk_write(
            [UpdateOne({"_id": row["key"]}, {"$set": row}, upsert=True) for row in rows], ordered=False)
    except Exception as error:  # the driver raises many types; its messages can echo the address
        raise StorageError(f"MongoDB: {type(error).__name__}") from error
    finally:
        if client is not None:
            client.close()


def sync(settings, env, database):
    """Send new and changed listings. Return how many were sent."""
    pending = []
    for row in database.rows():
        synced = row.pop("synced")
        stamp = hashlib.sha256((json.dumps(settings, sort_keys=True) + json.dumps(row, sort_keys=True)).encode())
        if stamp.hexdigest() != synced:
            pending.append({"row": row, "key": row["key"], "stamp": stamp.hexdigest()})
    send = {"supabase": _supabase, "mongodb": _mongo}[settings["type"]]
    for start in range(0, len(pending), 500):
        batch = pending[start:start + 500]
        send(settings, env, [item["row"] for item in batch])
        database.mark_synced(batch)
    return len(pending)
