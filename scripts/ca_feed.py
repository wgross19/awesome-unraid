"""Independent read-only observation of the served Community Applications feed."""

import hashlib
import html
import json
import os
import re
import time
from pathlib import Path
from urllib.request import Request, urlopen

from defusedxml import ElementTree as ET

FEED = "https://assets.ca.unraid.net/feed/applicationFeed.json"
MIRROR = (
    "https://raw.githubusercontent.com/Squidly271/AppFeed/master/applicationFeed.json"
)
MAX_BYTES = 128 * 1024 * 1024
ATTRS = (
    "Type",
    "Target",
    "Mode",
    "Required",
    "Mask",
    "Default",
    "Description",
    "Display",
    "Name",
)


def fetch(url=FEED):
    with urlopen(
        Request(
            url,
            headers={
                "User-Agent": "wgross19/awesome-unraid CA catalog checker",
                "Accept": "application/json",
            },
        ),
        timeout=75,
    ) as response:
        if response.geturl() != url:
            raise ValueError("Unexpected feed redirect")
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("Oversized feed")
    return json.loads(data)


def clean(value):
    if not isinstance(value, str):
        return ""
    return " ".join(re.sub(r"<br\s*/?>", " ", html.unescape(value), flags=re.I).split())


def prose(value):
    # CA removes angle brackets from literal placeholders such as <lan>.
    return clean(value).translate(str.maketrans("", "", "<>"))


def linked_xml_matches(path, root):
    url = f"https://raw.githubusercontent.com/wgross19/awesome-unraid/main/{path.name}"
    if root.findtext("TemplateURL") != url or not clean(root.findtext("Changes")):
        return False
    with urlopen(url, timeout=20) as response:
        return (
            response.geturl() == url
            and response.read(1024 * 1024 + 1) == path.read_bytes()
        )


def attributes(fields):
    return sorted(
        tuple((prose if k == "Description" else clean)(field.get(k)) for k in ATTRS)
        for field in fields
    )


def observe(root, feed, now):
    apps = feed["applist"]
    if isinstance(apps, dict):
        apps = list(apps.values())
    if not isinstance(apps, list) or not apps:
        raise ValueError("Missing application list")
    timestamp = int(feed["last_updated_timestamp"])
    if timestamp > now + 300 or now - timestamp > 86400:
        return "Feed timestamp out of range"
    source = root.findtext("TemplateURL")
    matching = [
        a
        for a in apps
        if isinstance(a, dict) and a.get("TemplateURL") == source and source
    ]
    if len(matching) != 1:
        return "No unique matching template URL"
    app = matching[0]
    if any(
        str(app.get(k, "")).lower() in ("true", "1")
        for k in ("Blacklist", "Deprecated")
    ):
        return "Unavailable or deprecated"
    diffs = []
    for key in (
        "Name",
        "Repository",
        "Support",
        "Icon",
        "Project",
        "Overview",
        "Changes",
    ):
        expected = clean(root.findtext(key))
        actual = clean(app.get(key))
        if key == "Changes" and key not in app:
            continue
        if key == "Overview":
            expected, actual = prose(expected), prose(actual)
        if key == "Repository":
            expected = expected.removesuffix(":latest")
            actual = actual.removesuffix(":latest")
        if not expected or expected != actual:
            diffs.append(key)
    config = app.get("Config")
    if not isinstance(config, list) or not config:
        diffs.append("Config missing")
    else:
        served = attributes([field.get("@attributes", field) for field in config])
        expected = attributes([field.attrib for field in root.findall("Config")])
        if served != expected:
            diffs.append("Config")
    if diffs:
        return "Fields differ — " + ", ".join(diffs)
    return "Matched" if "Changes" in app else "Matched except Changes omitted"


def main():
    paths = sorted(Path(".").glob("*-aio.xml"))
    lines = [
        "## Served Community Applications listing",
        "",
        "A match covers the catalog fields and field definitions. Image testing is reported separately.",
        "",
        "| Template | Served feed | Catalog SHA-256 |",
        "|---|---|---|",
    ]
    feed = None
    channel = "Unavailable"
    for label, endpoint in [("Primary", FEED), ("CA backup", MIRROR)]:
        try:
            response = fetch(endpoint)
            if not isinstance(response, dict) or not response.get("applist"):
                raise ValueError("Invalid response")
            feed = response
            channel = label
            break
        except (OSError, ValueError) as exc:
            print(
                f"::warning::{label} feed unavailable ({type(exc).__name__} {getattr(exc, 'code', '')})"
            )
    lines.insert(
        2,
        f"Observed feed — {channel}. A backup match leaves primary distribution unconfirmed.\n",
    )
    for path in paths:
        root = ET.parse(path).getroot()
        try:
            status = observe(root, feed, time.time()) if feed else "Unavailable"
        except (TypeError, ValueError, KeyError, AttributeError):
            status = "Unrecognized feed format"
        if status == "Matched except Changes omitted":
            try:
                verified = linked_xml_matches(path, root)
            except (ValueError, OSError):
                verified = False
            if verified:
                status = (
                    "Listing matched. Changes verified in linked XML only"
                    if channel == "Primary"
                    else "CA backup matched. Changes verified in linked XML only"
                )
            else:
                status = "Changes omitted. Linked XML unconfirmed"
        if status == "Matched" and channel != "Primary":
            status = "Matched on CA backup only"
        if status != "Matched":
            print(f"::warning::{path.name} / {status}")
        lines.append(
            f"| {path.name} | {status} | `{hashlib.sha256(path.read_bytes()).hexdigest()}` |"
        )
    result = "\n".join(lines)
    print(result)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a") as out:
            print(result, file=out)


if __name__ == "__main__":
    main()
