#!/usr/bin/env python3
"""External marketing tools: record what is connected and with which permission.

The tool list, the addresses and the names of the key variables are fixed in this
file, so a project cannot redirect a key. The only network call is 'check', a
read-only request to the official service. Nothing is published or sent here.
Output is JSON. Exit code 2 means a problem the user can fix.
"""
import argparse
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

if sys.version_info < (3, 12):
    sys.stderr.write(json.dumps({"error": "Python 3.12 or newer is required, found %d.%d. "
                                          "Install a newer version and run again." % sys.version_info[:2]}) + "\n")
    sys.exit(2)

sys.dont_write_bytecode = True

import content as library_module  # noqa: E402

GRAPH = "https://graph.facebook.com/v27.0"
LEVELS = ("read", "draft", "publish")
CERTIFICATE_HINT = ("Python cannot verify certificates. On macOS with Python from python.org run \"Install Certificates.command\" "
            "in its Applications folder, or set SSL_CERT_FILE=/etc/ssl/cert.pem. Never disable verification.")
DIGITS = r"\d{5,25}"
GOOGLE_LOGIN = ("export GOOGLE_ACCESS_TOKEN=$(gcloud auth application-default print-access-token)  "
                "(run in the terminal before starting Claude Code; the token expires in about an hour)")

TOOLS = {
    "whatsapp-cloud": {
        "name": "WhatsApp Business Platform, Cloud API (Meta)",
        "fields": {"phone_number_id": DIGITS},
        "env": "META_WHATSAPP_TOKEN",
        "scopes": {"read": ["whatsapp_business_management"], "publish": ["whatsapp_business_messaging"]},
        "check": GRAPH + "/{phone_number_id}?fields=display_phone_number,verified_name,quality_rating,status",
        "credentials": "Create a system user in Meta Business Settings, give it the app permissions and generate its token.",
        "notes": ["Messages need the person's opt-in, naming the company.",
                  "Outside the customer service window only approved templates can be sent."],
        "docs": "https://developers.facebook.com/documentation/business-messaging/whatsapp/permissions.md",
    },
    "meta-pages": {
        "name": "Facebook Page and Instagram business account",
        "fields": {"page_id": DIGITS},
        "env": "META_PAGE_TOKEN",
        "scopes": {"read": ["pages_show_list", "pages_read_engagement"], "publish": []},
        "check": GRAPH + "/{page_id}?fields=id,name,instagram_business_account",
        "credentials": "Generate a system user or user token in Meta Business Settings with access to the Page.",
        "notes": ["Look up the publishing permissions in the official documentation before granting them.",
                  "The Instagram account field needs a token of a user who can manage the Page."],
        "docs": "https://developers.facebook.com/docs/graph-api/reference/page",
    },
    "meta-ads": {
        "name": "Meta Ads",
        "fields": {"ad_account_id": DIGITS, "app_id": DIGITS},
        "optional": ("app_id",),
        "env": "META_ADS_TOKEN",
        "scopes": {"read": ["ads_mcp_management", "ads_read"], "draft": ["ads_management"], "publish": ["ads_management"]},
        "check": GRAPH + "/act_{ad_account_id}?fields=id,name,account_status,currency",
        "mcp": {"server": "meta-ads",
                "command": "claude mcp add --transport http --client-id <META_APP_ID> meta-ads https://mcp.facebook.com/ads",
                "login": "Run /mcp in Claude Code and sign in with Meta.", "can_write": True},
        "credentials": "Add the system user to the ad account, or sign in through the official MCP server.",
        "notes": ["Real estate ads must declare the HOUSING special ad category and its country.",
                  "HOUSING forbids targeting by gender, ZIP code, narrow age, lookalike audiences and small radius.",
                  "The official MCP server can create campaigns: for read access grant no ads_management."],
        "docs": "https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started.md",
    },
    "google-analytics": {
        "name": "Google Analytics 4",
        "fields": {"property_id": DIGITS},
        "env": "GOOGLE_ACCESS_TOKEN",
        "scopes": {"read": ["https://www.googleapis.com/auth/analytics.readonly"]},
        "check": "https://analyticsadmin.googleapis.com/v1beta/properties/{property_id}",
        "mcp": {"server": "analytics-mcp",
                "command": "claude mcp add analytics-mcp --scope local "
                           "-e GOOGLE_APPLICATION_CREDENTIALS=<path-to-credentials.json> "
                           "-e GOOGLE_CLOUD_PROJECT=<cloud-project-id> -- pipx run analytics-mcp",
                "login": "gcloud auth application-default login (see the official README for the scopes)",
                "can_write": False},
        "credentials": "Enable the Analytics Admin and Data APIs and sign in with Application Default Credentials.",
        "notes": ["The official server is read-only unless started with --allow-write: do not add it.",
                  "Review the server version and pin it before regular use.", GOOGLE_LOGIN],
        "docs": "https://github.com/googleanalytics/google-analytics-mcp",
    },
    "google-ads": {
        "name": "Google Ads",
        "fields": {"customer_id": r"\d{10}"},
        "env": None,
        "scopes": {"read": ["https://www.googleapis.com/auth/adwords"],
                   "draft": ["https://www.googleapis.com/auth/adwords"]},
        "mcp": {"server": "google-ads-mcp",
                "command": "claude mcp add google-ads-mcp --scope local "
                           "-e GOOGLE_APPLICATION_CREDENTIALS=<path-to-credentials.json> "
                           "-e GOOGLE_CLOUD_PROJECT=<cloud-project-id> -- pipx run --spec google-ads-mcp==0.0.6 google-ads-mcp",
                "login": "gcloud auth application-default login (see the official guide for the scopes)",
                "can_write": True},
        "credentials": "Enable the Google Ads API in a Cloud project with the required access level and sign in.",
        "notes": ["The server can create assets and labels, not campaigns, ads, budgets or bids.",
                  "For read access set labels: false and assets: false in its tools_config.yaml.",
                  "Housing ads are subject to Google's housing targeting restrictions."],
        "docs": "https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server",
    },
    "search-console": {
        "name": "Google Search Console",
        "fields": {"site_url": r"(https?://[\w.-]+(/[\w./-]*)?|sc-domain:[\w.-]+)"},
        "env": "GOOGLE_ACCESS_TOKEN",
        "scopes": {"read": ["https://www.googleapis.com/auth/webmasters.readonly"]},
        "check": "https://www.googleapis.com/webmasters/v3/sites",
        "credentials": "Enable the Search Console API and create an OAuth client.",
        "notes": [GOOGLE_LOGIN],
        "docs": "https://developers.google.com/webmaster-tools/v1/sites/list",
    },
    "business-profile": {
        "name": "Google Business Profile",
        "fields": {},
        "env": "GOOGLE_ACCESS_TOKEN",
        "scopes": {"read": ["https://www.googleapis.com/auth/business.manage"],
                   "publish": ["https://www.googleapis.com/auth/business.manage"]},
        "check": "https://mybusinessaccountmanagement.googleapis.com/v1/accounts",
        "credentials": "Request API access from Google for a verified profile, then create an OAuth client.",
        "notes": ["API access needs Google's approval; a quota of zero means it was not granted.",
                  "The same permission allows reading and writing: control writing by your decision.", GOOGLE_LOGIN],
        "docs": "https://developers.google.com/my-business/content/prereqs",
    },
}


class ToolError(Exception):
    """A problem the user can fix."""


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # a redirect could send the key somewhere else


def http_get(url, token):
    request = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.build_opener(_NoRedirect()).open(request, timeout=30) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as error:
        with error:
            detail = error.read(400).decode("utf-8", "replace").replace(token, "[key]")
        raise ToolError(f"the service answered {error.code}: {detail}") from error
    except (urllib.error.URLError, OSError) as error:
        reason = getattr(error, "reason", error)
        hint = ". " + CERTIFICATE_HINT if "CERTIFICATE_VERIFY_FAILED" in str(reason) else ""
        raise ToolError(f"could not reach the service: {reason}{hint}") from error
    except ValueError as error:
        raise ToolError("the service did not answer with JSON") from error


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


class Project:
    def __init__(self, folder, env):
        self.root = Path(folder).resolve()
        if not self.root.is_dir():
            raise ToolError(f"project folder not found: {folder}")
        self.env = env
        self.path = self.root / "marketing-content/tools.json"
        # Outside the project, so that a copied or downloaded project cannot grant itself permission to write.
        self.approvals_path = Path.home() / ".claude-rental-team/marketing-tools-approvals.json"

    def read(self, path):
        if not path.is_file():
            return {}
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            raise ToolError(f"{path} is not valid JSON") from error
        if not isinstance(data, dict):
            raise ToolError(f"{path} has an unexpected format")
        return data

    def save(self, path, data):
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_name(path.name + ".tmp")
        temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(temporary, path)

    def entry(self, tool):
        entry = self.read(self.path).get(tool)
        if not entry:
            raise ToolError(f"{tool} is not configured: run 'configure' (skill tools-setup)")
        return entry

    def level(self, tool):
        """The configured level counts above 'read' only if approved on this computer."""
        entry = self.entry(tool)
        if entry.get("access") == "read":
            return "read"
        approved = self.read(self.approvals_path).get(str(self.root), {}).get(tool, {})
        wanted = {"access": entry.get("access"), "fields": entry.get("fields", {})}
        return wanted["access"] if {k: approved.get(k) for k in wanted} == wanted else "read"


def definition(tool):
    if tool in TOOLS:
        return TOOLS[tool]
    if re.fullmatch(r"custom-[a-z0-9-]{2,40}", tool):
        return None
    raise ToolError(f"unknown tool: {tool}. Use one of {', '.join(TOOLS)}, or custom-<name>")


def levels_of(spec):
    return tuple(spec["scopes"]) if spec else LEVELS


def command_catalog(project, args):
    return {"tools": {tool: {"name": spec["name"], "access_levels": list(spec["scopes"]),
                             "official_mcp_server": "mcp" in spec, "can_check": "check" in spec,
                             "docs": spec["docs"]} for tool, spec in TOOLS.items()},
            "other": "custom-<name> records a tool that is not in this list (no connection check)"}


def command_configure(project, args):
    spec = definition(args.tool)
    if not args.by.strip():
        raise ToolError("--by needs the name or role of the person who decided")
    if args.access not in levels_of(spec):
        raise ToolError(f"{args.tool} allows only: {', '.join(levels_of(spec))}")
    fields = {}
    for pair in args.set or []:
        key, separator, value = pair.partition("=")
        pattern = (spec or {}).get("fields", {}).get(key)
        if not separator or not pattern:
            allowed = ", ".join((spec or {}).get("fields", {})) or "none"
            raise ToolError(f"unknown field '{key}' (allowed: {allowed}). Keys and tokens are never fields.")
        if not re.fullmatch(pattern, value):
            raise ToolError(f"invalid value for {key}")
        fields[key] = value
    if spec:
        missing = [f for f in spec["fields"] if f not in fields and f not in spec.get("optional", ())]
        if missing:
            raise ToolError(f"missing: {', '.join('--set ' + f + '=...' for f in missing)}")
    elif not (args.note or "").strip():
        raise ToolError("a custom tool needs --note saying what it is and how it is connected")
    configured = project.read(project.path)
    configured[args.tool] = {"access": args.access, "fields": fields, "decided_by": args.by.strip(),
                             "date": now(), **({"note": args.note} if args.note else {})}
    approvals = project.read(project.approvals_path)
    mine = approvals.setdefault(str(project.root), {})
    if args.access == "read":
        mine.pop(args.tool, None)
    else:
        mine[args.tool] = {"access": args.access, "fields": fields, "approved_by": args.by.strip(), "date": now()}
    project.save(project.approvals_path, approvals)
    project.save(project.path, configured)
    return {"configured": args.tool, "access": args.access, "next": "run 'setup' and then 'check'"}


def command_setup(project, args):
    spec = definition(args.tool)
    entry = project.entry(args.tool)
    level = project.level(args.tool)
    if not spec:
        return {"tool": args.tool, "access": level, "note": entry.get("note", "")}
    scopes = []
    for name in LEVELS[:LEVELS.index(level) + 1]:
        scopes += [s for s in spec["scopes"].get(name, []) if s not in scopes]
    answer = {"tool": args.tool, "name": spec["name"], "access": level,
              "grant_only_these_permissions": scopes, "credentials": spec["credentials"],
              "notes": spec["notes"], "docs": spec["docs"]}
    if spec["env"]:
        answer["key_variable"] = {"name": spec["env"], "set": bool(project.env.get(spec["env"]))}
    if mcp := spec.get("mcp"):
        command = mcp["command"]
        if app_id := entry.get("fields", {}).get("app_id"):
            command = command.replace("<META_APP_ID>", app_id)
        answer["official_mcp_server"] = {
            "install_command_for_the_user": command, "sign_in": mcp["login"], "can_write": mcp["can_write"],
            "add_to_claude_settings": {"permissions": {"ask": [f"mcp__{mcp['server']}__*"]}}}
    return answer


def command_status(project, args):
    result = {}
    for tool, entry in sorted(project.read(project.path).items()):
        spec = definition(tool)
        level = project.level(tool)
        result[tool] = {"access": level, "decided_by": entry.get("decided_by"), "fields": entry.get("fields", {}),
                        "last_check": entry.get("last_check")}
        if level != entry.get("access"):
            result[tool]["warning"] = f"'{entry.get('access')}' is not approved on this computer: treated as read"
        if spec and spec["env"]:
            result[tool]["key_variable_set"] = bool(project.env.get(spec["env"]))
    return {"tools": result}


def command_check(project, args):
    spec = definition(args.tool)
    entry = project.entry(args.tool)
    if not spec or "check" not in spec:
        raise ToolError(f"{args.tool} has no automatic check: test it with a read-only request in the tool itself")
    token = project.env.get(spec["env"], "")
    if not token:
        raise ToolError(f"set the environment variable {spec['env']} in your terminal (do not paste the key in the chat)")
    values = {}
    for name, pattern in spec["fields"].items():
        value = entry.get("fields", {}).get(name)
        if value is None:
            continue
        if not re.fullmatch(pattern, value):
            raise ToolError(f"invalid value for {name} in tools.json")
        values[name] = urllib.parse.quote(value, safe="")
    try:
        url = spec["check"].format(**values)
    except KeyError as error:
        raise ToolError(f"{args.tool} needs the field {error}: run 'configure' again") from error
    answer = http_get(url, token)
    ok, detail = True, None
    if args.tool == "search-console":
        sites = [s.get("siteUrl", "").rstrip("/") for s in answer.get("siteEntry", [])]
        ok = entry["fields"]["site_url"].rstrip("/") in sites
        detail = None if ok else "the key works, but this site is not among its properties"
    configured = project.read(project.path)
    configured[args.tool]["last_check"] = {"date": now(), "ok": ok}
    project.save(project.path, configured)
    return {"tool": args.tool, "ok": ok, **({"detail": detail} if detail else {}), "answer": answer}


def command_disable(project, args):
    configured = project.read(project.path)
    if configured.pop(args.tool, None) is None:
        raise ToolError(f"{args.tool} is not configured")
    approvals = project.read(project.approvals_path)
    approvals.get(str(project.root), {}).pop(args.tool, None)
    project.save(project.approvals_path, approvals)
    project.save(project.path, configured)
    return {"disabled": args.tool, "also": "remove its MCP server (claude mcp remove) and revoke its key at the provider"}


def command_can_publish(project, args):
    """Conditions to meet before a tool is used to publish one piece of content."""
    definition(args.tool)
    reasons = []
    if project.level(args.tool) != "publish":
        reasons.append(f"{args.tool} is not authorized to publish")
    library = library_module.Library(project.root, datetime.date.today())
    try:
        library.load()
        entry = library.item(args.content_id)
        if entry["status"] not in ("approved", "published"):
            reasons.append(f"content status is {entry['status']}, not approved")
        elif library.changed(args.content_id):
            reasons.append("the text changed after approval")
        elif not entry.get("approval") or entry["approval"]["version"] != entry["version"]:
            reasons.append("this version was not approved")
        for field in ("expires", "rights_until"):
            if entry.get(field) and library_module.date(entry[field]) < library.today:
                reasons.append(f"{field.replace('_', ' ')} passed on {entry[field]}")
    except library_module.ContentError as error:
        reasons.append(str(error))
    return {"allowed": not reasons, "reasons": reasons,
            "still_required": "the user's explicit request to publish this exact text, now"}


def parser():
    result = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    result.add_argument("--project", default=".", help="company project folder (default: current folder)")
    commands = result.add_subparsers(dest="command", required=True)
    commands.add_parser("catalog", help="list supported tools")
    configure = commands.add_parser("configure", help="record a tool and its permission")
    configure.add_argument("tool")
    configure.add_argument("--access", required=True, choices=LEVELS)
    configure.add_argument("--by", required=True, help="name or role of the person who decided")
    configure.add_argument("--set", action="append", metavar="field=value", help="non secret identifiers")
    configure.add_argument("--note")
    for name, help_text in (("setup", "steps to connect a tool"), ("check", "test the connection (read only)"),
                            ("disable", "forget a tool")):
        commands.add_parser(name, help=help_text).add_argument("tool")
    commands.add_parser("status", help="configured tools")
    publish = commands.add_parser("can-publish", help="check conditions before publishing with a tool")
    publish.add_argument("content_id")
    publish.add_argument("--tool", required=True)
    return result


def main(argv=None, env=None):
    args = parser().parse_args(argv)
    try:
        project = Project(args.project, os.environ if env is None else env)
        answer = globals()[f"command_{args.command.replace('-', '_')}"](project, args)
    except ToolError as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(answer, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
