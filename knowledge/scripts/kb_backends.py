"""Configuration, embedding services and vector databases.

To add a vector database, write a class with upsert(records), query(vector, top_k,
filters) and delete(ids), then register it in TYPES and open_store.
"""
import json
import re
import urllib.error
import urllib.parse
import urllib.request

from kb_documents import KBError

PINECONE_VERSION = "2026-07"
PINECONE_VECTOR_FIELD = "embedding"
PINECONE_MAX_REQUEST_BYTES = 1_800_000
LOOPBACK = ("localhost", "127.0.0.1", "::1")
CERTIFICATE_HINT = ("Python cannot verify certificates. On macOS with Python from python.org run \"Install Certificates.command\" "
            "in its Applications folder, or set SSL_CERT_FILE=/etc/ssl/cert.pem. Never disable verification.")

# type -> keys accepted in the configuration and their defaults (None means required)
TYPES = {
    "backend": {
        "chroma-local": {},
        "chroma-server": {"url": "http://localhost:8000", "api_key_env": "", "auth_header": "Authorization"},
        "pinecone": {"url": None, "api_key_env": "PINECONE_API_KEY"},
    },
    "embedder": {
        "ollama": {"url": "http://localhost:11434", "model": "bge-m3"},
        "http": {"url": "https://api.openai.com/v1/embeddings", "model": None,
                 "api_key_env": "OPENAI_API_KEY", "input_type": False},
        "chroma-default": {},
    },
}


def validate_config(config):
    """Return a complete configuration or raise KBError."""
    if not isinstance(config, dict) or set(config) != {"backend", "embedder"}:
        raise KBError("configuration must have exactly 'backend' and 'embedder'")
    result = {}
    for part, kinds in TYPES.items():
        given = config[part]
        if not isinstance(given, dict) or given.get("type") not in kinds:
            raise KBError(f"{part}.type must be one of: {', '.join(kinds)}")
        defaults = dict(kinds[given["type"]])
        if part == "backend":
            defaults["collection"] = "rental-team"
        unknown = set(given) - set(defaults) - {"type"}
        if unknown:
            raise KBError(f"unknown keys in {part}: {', '.join(sorted(unknown))}. "
                          "Keys and passwords never go in this file.")
        merged = {**defaults, **given}
        missing = [key for key, value in merged.items() if value is None]
        if missing:
            raise KBError(f"{part} needs: {', '.join(missing)}")
        for key, value in merged.items():
            if key != "input_type" and not isinstance(value, str):
                raise KBError(f"{part}.{key} must be text")
        if "url" in merged:
            merged["url"] = _check_url(merged["url"], part)
        env = merged.get("api_key_env")
        if env and not re.fullmatch(r"[A-Z][A-Z0-9_]*(_API_KEY|_TOKEN)", env):
            raise KBError(f"{part}.api_key_env is the NAME of an environment variable ending in _API_KEY or _TOKEN")
        result[part] = merged
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{1,61}[a-z0-9]", result["backend"]["collection"]):
        raise KBError("backend.collection: 3 to 63 lowercase letters, digits, '-' or '_'")
    if result["backend"].get("auth_header") not in (None, "Authorization", "X-Chroma-Token"):
        raise KBError("backend.auth_header must be Authorization or X-Chroma-Token")
    return result


def _check_url(url, part):
    if "://" not in url:
        url = "https://" + url
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise KBError(f"{part}.url is not a valid http(s) address")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise KBError(f"{part}.url must not contain credentials, query or fragment")
    if parsed.scheme != "https" and parsed.hostname not in LOOPBACK:
        raise KBError(f"{part}.url must use https outside this computer")
    return url.rstrip("/")


def destinations(config):
    """Places outside this computer that would receive company data."""
    result = []
    for part, label, receives in (
            ("embedder", "embedding service", "document text and search questions"),
            ("backend", "vector database", "vectors, ids, jurisdiction and category")):
        settings = config[part]
        url = settings.get("url")
        if not url:
            continue
        parsed = urllib.parse.urlsplit(url)
        if parsed.hostname in LOOPBACK:
            continue
        key = f", key from {settings['api_key_env']}" if settings.get("api_key_env") else ""
        model = f", model {settings['model']}" if settings.get("model") else ""
        result.append(f"{label} {parsed.scheme}://{parsed.netloc}{model}{key}: receives {receives}")
    return result


def fingerprint(config):
    """Identifies where vectors are and how they were made."""
    backend, embedder = config["backend"], config["embedder"]
    return " | ".join([
        f"{backend['type']} {backend.get('url', '')} {backend['collection']}",
        f"{embedder['type']} {embedder.get('url', '')} {embedder.get('model', '')}",
    ])


def _secret(settings, env):
    name = settings.get("api_key_env")
    if not name:
        return ""
    value = env.get(name, "")
    if not value:
        raise KBError(f"set the environment variable {name} in your terminal (do not paste the key in the chat)")
    return value


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # a redirect could send the key and the data somewhere else


def post_json(url, body, headers, secret=""):
    handlers = [_NoRedirect()]
    if urllib.parse.urlsplit(url).hostname in LOOPBACK:
        handlers.append(urllib.request.ProxyHandler({}))
    request = urllib.request.Request(
        url, data=json.dumps(body).encode(), method="POST",
        headers={"Content-Type": "application/json", **headers})
    try:
        with urllib.request.build_opener(*handlers).open(request, timeout=120) as response:
            raw = response.read()
        return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as error:
        with error:
            detail = error.read(300).decode("utf-8", "replace")
        if secret:
            detail = detail.replace(secret, "[key]")
        raise KBError(f"{url} answered {error.code}: {detail}") from error
    except (urllib.error.URLError, OSError) as error:
        reason = getattr(error, "reason", error)
        hint = ". " + CERTIFICATE_HINT if "CERTIFICATE_VERIFY_FAILED" in str(reason) else ""
        raise KBError(f"could not reach {url}: {reason}{hint}") from error
    except ValueError as error:
        raise KBError(f"{url} did not answer with JSON") from error


def _check_vectors(vectors, expected):
    if (not isinstance(vectors, list) or len(vectors) != expected
            or not all(isinstance(v, list) and v and len(v) == len(vectors[0]) for v in vectors)):
        raise KBError("the embedding service returned an unexpected result")
    return vectors


def open_embedder(config, env):
    """Return embed(texts, kind) where kind is 'document' or 'query'."""
    settings = config["embedder"]
    if settings["type"] == "chroma-default":
        try:
            from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
        except ImportError as error:
            raise KBError('install ChromaDB: pip install "chromadb>=1.5.4"') from error
        function = DefaultEmbeddingFunction()
        return lambda texts, kind: [[float(x) for x in v] for v in function(texts)]

    if settings["type"] == "ollama":
        def embed(texts, kind):
            answer = post_json(f"{settings['url']}/api/embed",
                               {"model": settings["model"], "input": texts, "truncate": False}, {})
            return _check_vectors(answer.get("embeddings"), len(texts))
        return embed

    secret = _secret(settings, env)

    def embed(texts, kind):
        body = {"model": settings["model"], "input": texts}
        if settings["input_type"]:
            body["input_type"] = kind
        headers = {"Authorization": f"Bearer {secret}"} if secret else {}
        answer = post_json(settings["url"], body, headers, secret)
        try:
            data = sorted(answer["data"], key=lambda item: item["index"])
            vectors = [item["embedding"] for item in data]
        except (KeyError, TypeError) as error:
            raise KBError("the embedding service returned an unexpected result") from error
        return _check_vectors(vectors, len(texts))
    return embed


class ChromaStore:
    def __init__(self, settings, local_path, env):
        try:
            import chromadb
        except ImportError as error:
            raise KBError('install ChromaDB: pip install "chromadb>=1.5.4"') from error
        try:
            if settings["type"] == "chroma-local":
                client = chromadb.PersistentClient(path=str(local_path))
            else:
                parsed = urllib.parse.urlsplit(settings["url"])
                secret = _secret(settings, env)
                headers = {}
                if secret:
                    header = settings["auth_header"]
                    headers[header] = f"Bearer {secret}" if header == "Authorization" else secret
                client = chromadb.HttpClient(
                    host=parsed.hostname, ssl=parsed.scheme == "https", headers=headers,
                    port=parsed.port or (443 if parsed.scheme == "https" else 80))
            self.collection = client.get_or_create_collection(
                name=settings["collection"], embedding_function=None,
                configuration={"hnsw": {"space": "cosine"}})
        except KBError:
            raise
        except Exception as error:  # the client raises library specific types
            raise KBError(f"ChromaDB: {error}") from error

    def _call(self, method, **arguments):
        try:
            return getattr(self.collection, method)(**arguments)
        except Exception as error:
            raise KBError(f"ChromaDB {method}: {error}") from error

    def upsert(self, records):
        for start in range(0, len(records), 100):
            batch = records[start:start + 100]
            self._call("upsert", ids=[r["id"] for r in batch], embeddings=[r["vector"] for r in batch],
                       metadatas=[r["metadata"] for r in batch])

    def query(self, vector, top_k, filters):
        clauses = [{field: {"$in": values}} for field, values in filters.items()]
        where = {"$and": clauses} if len(clauses) > 1 else (clauses[0] if clauses else None)
        answer = self._call("query", query_embeddings=[vector], n_results=top_k, where=where,
                            include=["distances"])
        return [(i, 1 - d) for i, d in zip(answer["ids"][0], answer["distances"][0])]

    def delete(self, ids):
        for start in range(0, len(ids), 100):  # delete() refuses an empty list
            self._call("delete", ids=ids[start:start + 100])


class PineconeStore:
    """Pinecone document index with one dense vector field named 'embedding'."""

    def __init__(self, settings, env):
        self.secret = _secret(settings, env)
        self.base = f"{settings['url']}/namespaces/{settings['collection']}/documents"

    def _post(self, action, body):
        headers = {"Api-Key": self.secret, "X-Pinecone-Api-Version": PINECONE_VERSION}
        return post_json(f"{self.base}/{action}", body, headers, self.secret)

    def upsert(self, records):
        batch, size = [], 0
        for record in records:
            document = {"_id": record["id"], PINECONE_VECTOR_FIELD: record["vector"], **record["metadata"]}
            length = len(json.dumps(document))
            if batch and (len(batch) == 100 or size + length > PINECONE_MAX_REQUEST_BYTES):
                self._post("upsert", {"documents": batch})
                batch, size = [], 0
            batch.append(document)
            size += length
        if batch:
            self._post("upsert", {"documents": batch})

    def query(self, vector, top_k, filters):
        body = {
            "score_by": [{"type": "dense_vector", "fields": [PINECONE_VECTOR_FIELD], "values": vector}],
            "top_k": top_k, "include_fields": ["doc_id"],
        }
        if filters:
            body["filter"] = {field: {"$in": values} for field, values in filters.items()}
        answer = self._post("search", body)
        try:
            return [(match["_id"], match["_score"]) for match in answer["matches"]]
        except (KeyError, TypeError) as error:
            raise KBError("Pinecone returned an unexpected search result") from error

    def delete(self, ids):
        for start in range(0, len(ids), 1000):
            self._post("delete", {"ids": ids[start:start + 1000]})


def open_store(config, local_path, env):
    settings = config["backend"]
    if settings["type"] == "pinecone":
        return PineconeStore(settings, env)
    return ChromaStore(settings, local_path, env)
