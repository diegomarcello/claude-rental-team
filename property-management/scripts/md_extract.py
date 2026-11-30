"""Turn a web page into the fixed listing fields, without personal data."""
import datetime
import json
import re
import urllib.parse
from html.parser import HTMLParser

TEXT = ("title", "reference", "property_type", "transaction", "address", "neighborhood", "city", "state",
        "occupancy", "auction_type", "auctioneer", "currency")
MONEY = ("price", "appraisal_value", "first_bid", "second_bid")
NUMBERS = MONEY + ("area_m2",)
INTEGERS = ("bedrooms", "parking")
DATES = ("first_auction_date", "second_auction_date")
LINKS = ("notice_url",)
FIELDS = TEXT + NUMBERS + INTEGERS + DATES + LINKS
# a European source states its currency with a rule: there is no safe default
CURRENCY = {"brazil": "BRL", "united-states": "USD"}
MAX_TEXT = 200  # short fields only: free descriptions of auctions name people
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
PERSONAL = (
    r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b", r"(?<![\d.,])\d{11}(?![\d.,])", r"\b\d{3}-\d{2}-\d{4}\b",
    r"\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b", r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b",
    r"(?:\+55\s?)?\(\d{2}\)\s?9?\d{4}[-\s]?\d{4}",
)


def redact(text):
    for pattern in PERSONAL:
        text = re.sub(pattern, "[removed]", text)
    return text


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.children = tag, attrs, parent, []

    def walk(self):
        for child in self.children:
            if isinstance(child, Node):
                yield child
                yield from child.walk()

    def text(self):
        parts = [c if isinstance(c, str) else c.text() for c in self.children
                 if isinstance(c, str) or c.tag not in ("script", "style")]
        return " ".join(" ".join(parts).split())


class _Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = self.current = Node("document", {}, None)
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        node = Node(tag, {k: v or "" for k, v in attrs}, self.current)
        self.current.children.append(node)
        if tag not in VOID and self.depth < 400:
            self.current = node
            self.depth += 1

    def handle_endtag(self, tag):
        node = self.current
        steps = 0
        while node.parent and node.tag != tag:
            node, steps = node.parent, steps + 1
        if node.parent:
            self.current = node.parent
            self.depth -= steps + 1

    def handle_data(self, data):
        self.current.children.append(data)


def parse(html_text):
    builder = _Builder()
    builder.feed(html_text)
    builder.close()
    return builder.root


COMPOUND = re.compile(r"^([a-zA-Z][\w-]*)?((?:[.#][\w-]+|\[[\w:-]+(?:=\"?[^\]\"]*\"?)?\])*)$")


def _matcher(compound):
    match = COMPOUND.match(compound)
    if not match or not compound:
        raise ValueError(f"unsupported selector: '{compound}'")
    tag, rest = match.group(1), match.group(2)
    tests = re.findall(r"([.#])([\w-]+)|\[([\w:-]+)(?:=\"?([^\]\"]*)\"?)?\]", rest)

    def matches(node):
        if tag and node.tag != tag.lower():
            return False
        for symbol, name, attr, value in tests:
            if symbol == "." and name not in node.attrs.get("class", "").split():
                return False
            if symbol == "#" and node.attrs.get("id") != name:
                return False
            if attr and (attr not in node.attrs or (value and node.attrs[attr] != value)):
                return False
        return True
    return matches


def select(root, selector):
    """Support 'tag.class#id[attr=value]' compounds separated by spaces."""
    matchers = [_matcher(part) for part in selector.split()]
    if not matchers:
        raise ValueError("empty selector")
    result = []
    for node in root.walk():
        if not matchers[-1](node):
            continue
        ancestor, pending = node.parent, len(matchers) - 2
        while ancestor and pending >= 0:
            if matchers[pending](ancestor):
                pending -= 1
            ancestor = ancestor.parent
        if pending < 0:
            result.append(node)
    return result


def css_value(root, rule):
    selector, _, attribute = rule.partition("@")
    for node in select(root, selector.strip()):
        value = node.attrs.get(attribute, "") if attribute else node.text()
        if value.strip():
            return value.strip()
    return None


def jsonld_objects(root):
    found = []

    def collect(value):
        if isinstance(value, dict):
            found.append(value)
            for item in value.values():
                collect(item)
        elif isinstance(value, list):
            for item in value:
                collect(item)

    for node in select(root, 'script[type="application/ld+json"]'):
        try:
            collect(json.loads("".join(c for c in node.children if isinstance(c, str))))
        except (ValueError, RecursionError):
            continue
    return found


def jsonld_value(objects, path):
    for start in objects:
        value = start
        for key in path.split("."):
            if isinstance(value, list):
                value = value[0] if value else None
            value = value.get(key) if isinstance(value, dict) else None
        if isinstance(value, (str, int, float)) and str(value).strip():
            return value
    return None


def number(value, country):
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return round(float(value), 2) if value >= 0 else None
    # digits, then groups of exactly three (thousands), then optional decimals
    match = re.search(r"\d+(?:[.,\u00a0\u202f ]\d{3}(?!\d))*(?:[.,]\d+)?", str(value))
    if not match:
        return None
    digits = re.sub(r"[\u00a0\u202f ]", "", match.group(0))
    if country == "united-states":
        digits = digits.replace(",", "")
    elif "," in digits:
        digits = digits.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", digits):
        digits = digits.replace(".", "")
    try:
        return round(float(digits), 2)
    except ValueError:
        return None


def date(value, country):
    text = str(value)
    time_part = re.search(r"(?<!\d)(\d{1,2})[:h](\d{2})(?!\d)", text)
    if match := re.search(r"(\d{4})-(\d{2})-(\d{2})", text):
        year, month, day = match.groups()
    elif match := re.search(r"(\d{1,2})[/.](\d{1,2})[/.](\d{4})", text):
        first, second, year = match.groups()
        day, month = (second, first) if country == "united-states" else (first, second)
    else:
        return None
    try:
        result = datetime.date(int(year), int(month), int(day)).isoformat()
        if time_part:
            result += "T" + datetime.time(int(time_part.group(1)), int(time_part.group(2))).strftime("%H:%M")
    except ValueError:
        return None
    return result


def normalize(raw, country, base_url):
    """Keep only known fields, with the right types and without personal data."""
    record = {}
    for field, value in raw.items():
        if field not in FIELDS or value is None or isinstance(value, (dict, list)):
            continue
        if field in NUMBERS:
            clean = number(value, country)
        elif field in INTEGERS:
            found = number(value, country)
            clean = int(found) if found is not None and found < 1000 else None
        elif field in DATES:
            clean = date(value, country)
        elif field in LINKS:
            clean = urllib.parse.urljoin(base_url, str(value).strip())
            if urllib.parse.urlsplit(clean).scheme not in ("http", "https") or len(clean) > 500:
                clean = None
        else:
            clean = redact(" ".join(str(value).split()))[:MAX_TEXT] or None
        if clean is not None:
            record[field] = clean
    if country in CURRENCY and "currency" not in record and any(f in record for f in MONEY):
        record["currency"] = CURRENCY[country]
    return record


def complete(record):
    """A listing is usable when it has a name and a value."""
    return "title" in record and any(f in record for f in ("price", "first_bid", "second_bid", "appraisal_value"))


def extract(html_text, rules, country, url):
    root = parse(html_text)
    objects = None
    raw = {}
    visible = None
    for field, rule in rules.items():
        kind, expression = next(iter(rule.items()))
        if kind == "css":
            raw[field] = css_value(root, expression)
        elif kind == "jsonld":
            objects = jsonld_objects(root) if objects is None else objects
            raw[field] = jsonld_value(objects, expression)
        elif kind == "regex":
            visible = root.text()[:200_000] if visible is None else visible
            match = re.search(expression, visible, re.I)
            raw[field] = match.group(1 if match.groups() else 0) if match else None
        else:  # a fixed value, such as the transaction type of the whole source
            raw[field] = expression
    return normalize(raw, country, url)


def links(html_text, base_url, selector=None):
    """Absolute links of a page; with a selector, only those it matches."""
    root = parse(html_text)
    nodes = select(root, selector) if selector else (n for n in root.walk() if n.tag == "a")
    result = []
    for node in nodes:
        if href := node.attrs.get("href", "").strip():
            result.append(urllib.parse.urldefrag(urllib.parse.urljoin(base_url, href))[0])
    return result


def visible_text(html_text):
    return redact(parse(html_text).text())[:20_000]
