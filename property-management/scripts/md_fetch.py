"""Polite page fetching. These limits are not configurable below their floor.

Only public web addresses of the approved source, robots.txt obeyed (which needs a
Python that reads all its rules), one request at a time with a pause, no cookies or
login, and the source stops as soon as the site refuses or shows a human check.
"""
import ipaddress
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser

AGENT = "claude-rental-team-collector"
MIN_DELAY = 2.0
MAX_BYTES = 3 * 1024 * 1024
MAX_REDIRECTS = 5
TIMEOUT = 30
CONTENT_TYPES = ("text/html", "application/xhtml+xml", "text/xml", "application/xml")
REFUSALS = (401, 403, 407, 429, 451, 503)
# Text of pages that ask for a human check. Scripts that protection services add to normal pages are not listed.
CHALLENGES = ("cf-challenge-running", "<title>just a moment", "<title>attention required", "px-captcha",
              "verify you are human", "verifique que voc\u00ea \u00e9 humano", "verifique que voce e humano")
CERTIFICATE_HINT = ("Python cannot verify certificates. On macOS with Python from python.org run "
                    "\"Install Certificates.command\" in its Applications folder, or set "
                    "SSL_CERT_FILE=/etc/ssl/cert.pem. Never disable verification.")


class FetchError(Exception):
    """This page could not be read."""


class Blocked(FetchError):
    """The site refuses automated access: stop collecting from this source."""


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def robots_supported(version=None):
    """Whether Python reads wildcards and rule order in robots.txt: from 3.13.14 in 3.13, and from 3.14.5."""
    version = tuple(version or sys.version_info)[:3]
    return version >= (3, 14, 5) or (3, 13, 14) <= version < (3, 14)


def bare_host(url):
    host = (urllib.parse.urlsplit(url).hostname or "").lower()
    return host.removeprefix("www.")


class Fetcher:
    def __init__(self, allowed_urls, delay, version, contact="", allow_private=False, sleep=time.sleep):
        if not robots_supported():
            raise FetchError("collecting needs Python 3.14.5 or newer, or 3.13.14 or a later 3.13. Found "
                             "%d.%d.%d, which ignores some robots.txt rules. Install a newer version and run again."
                             % sys.version_info[:3])
        self.hosts = {bare_host(u) for u in allowed_urls}
        # the pause is skipped only for local test sites, which the command line cannot reach
        self.delay = 0.0 if allow_private else max(float(delay), MIN_DELAY)
        self.agent = f"{AGENT}/{version}" + (f" (+{contact})" if contact else "")
        self.allow_private = allow_private  # tests only: never set from the command line
        self.sleep = sleep
        self.robots = {}
        self.last = 0.0

    def check_address(self, url):
        parts = urllib.parse.urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.hostname or parts.username or parts.password:
            raise FetchError(f"not a plain http(s) address: {url}")
        if bare_host(url) not in self.hosts:
            raise FetchError(f"outside the approved site: {url}")
        if self.allow_private:
            return
        try:
            found = socket.getaddrinfo(parts.hostname, parts.port or 443, proto=socket.IPPROTO_TCP)
        except OSError as error:
            raise FetchError(f"unknown host: {parts.hostname}") from error
        if not all(ipaddress.ip_address(item[4][0].split("%")[0]).is_global for item in found):
            raise FetchError(f"address of a private or local network refused: {parts.hostname}")

    def _request(self, url):
        """One request without following redirects: (status, headers, body)."""
        wait = self.delay - (time.monotonic() - self.last)
        if wait > 0:
            self.sleep(wait)
        request = urllib.request.Request(url, headers={"User-Agent": self.agent, "Accept": "text/html,application/xml"})
        handlers = [_NoRedirect()]
        if self.allow_private:
            handlers.append(urllib.request.ProxyHandler({}))
        try:
            with urllib.request.build_opener(*handlers).open(request, timeout=TIMEOUT) as response:
                return response.status, response.headers, response.read(MAX_BYTES + 1)
        except urllib.error.HTTPError as error:
            with error:
                return error.code, error.headers, b""
        except (urllib.error.URLError, OSError) as error:
            reason = str(getattr(error, "reason", error))
            hint = ". " + CERTIFICATE_HINT if "CERTIFICATE_VERIFY_FAILED" in reason else ""
            raise FetchError(f"could not reach {url}: {reason}{hint}") from error
        finally:
            self.last = time.monotonic()

    def _follow(self, url, checked_by_robots):
        for _ in range(MAX_REDIRECTS + 1):
            self.check_address(url)
            if checked_by_robots:
                self.require_allowed(url)
            status, headers, body = self._request(url)
            if status in (301, 302, 303, 307, 308) and headers.get("Location"):
                url = urllib.parse.urljoin(url, headers["Location"])
                continue
            return url, status, headers, body
        raise FetchError(f"too many redirects: {url}")

    def robots_for(self, url):
        parts = urllib.parse.urlsplit(url)
        origin = f"{parts.scheme}://{parts.netloc}"
        if origin not in self.robots:
            _, status, _, body = self._follow(origin + "/robots.txt", checked_by_robots=False)
            parser = urllib.robotparser.RobotFileParser()
            if status == 200:
                parser.parse(body[:MAX_BYTES].decode("utf-8", "replace").splitlines())
            elif status in (404, 410):
                parser.parse([])
            else:  # refused or unavailable: assume nothing is allowed
                raise Blocked(f"robots.txt of {origin} answered {status}: not collecting")
            self.robots[origin] = parser
            if crawl := parser.crawl_delay(AGENT):
                self.delay = max(self.delay, float(crawl))
        return self.robots[origin]

    def require_allowed(self, url):
        if not self.robots_for(url).can_fetch(AGENT, url):
            raise FetchError(f"robots.txt does not allow: {url}")

    def get(self, url):
        """Return (final address, text)."""
        url, status, headers, body = self._follow(url, checked_by_robots=True)
        if status in REFUSALS:
            raise Blocked(f"the site answered {status}: collection stopped ({url})")
        if status != 200:
            raise FetchError(f"the site answered {status}: {url}")
        kind = (headers.get("Content-Type") or "").split(";")[0].strip().lower()
        if kind not in CONTENT_TYPES:
            raise FetchError(f"not a web page ({kind or 'unknown type'}): {url}")
        if len(body) > MAX_BYTES:
            raise FetchError(f"page larger than {MAX_BYTES // 1024 // 1024} MB: {url}")
        text = body.decode(headers.get_content_charset() or "utf-8", "replace")
        if any(mark in text.lower() for mark in CHALLENGES):
            raise Blocked(f"the site asks for a human check: collection stopped ({url})")
        return url, text
