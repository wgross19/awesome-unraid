"""Render public release evidence. Never accept receipts from the catalog checkout."""

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from aio_fleet.manifest import load_manifest
from aio_fleet.public_release import VERSION, decide

FLEET = "https://github.com/wgross19/aio-fleet"
API = "https://api.github.com/repos/wgross19/aio-fleet"


def get(path):
    headers = {"Accept": "application/vnd.github+json"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + token
    with urlopen(Request(API + path, headers=headers), timeout=15) as response:
        if response.geturl() != API + path:
            raise ValueError("Unexpected redirect")
        data = response.read(1_000_001)
    if len(data) > 1_000_000:
        raise ValueError("Oversized receipt")
    return json.loads(data)


def read(app, kind):
    import base64

    try:
        blob = get(f"/contents/evidence/{app}/{kind}.json?ref=main")
    except HTTPError as exc:
        if exc.code == 404:
            return None
        raise
    record = json.loads(base64.b64decode(blob["content"]))
    run_id = record["run_id"]
    if type(run_id) is not int or run_id <= 0:
        raise ValueError("Invalid evidence run")
    run = get(f"/actions/runs/{run_id}")
    if (
        run["id"] != run_id
        or run["repository"]["full_name"] != "wgross19/aio-fleet"
        or run["head_repository"]["full_name"] != "wgross19/aio-fleet"
        or run["head_branch"] != "main"
        or run["head_sha"] != record["fleet_sha"]
        or run["event"] not in ("schedule", "workflow_dispatch")
        or run["path"] != ".github/workflows/public-release.yml"
        or run["conclusion"]
        != ("success" if kind == "stable" else record["conclusion"])
        or run["conclusion"] not in {"success", "failure"}
    ):
        raise ValueError("Untrusted evidence source")
    return record


def render(repo, kind, record):
    if record is None:
        return ["Unverified", "—", "—", "—"]
    state = record["state"]
    receipt = decide(repo, state)
    version = state["version"]
    run = str(record["run_id"])
    at = datetime.fromisoformat(record["observed_at"])
    if (
        not VERSION.fullmatch(version)
        or not re.fullmatch("[1-9][0-9]*", run)
        or at.tzinfo is None
        or at > datetime.now(timezone.utc)
        or record["repo"] != repo.github_repo
        or record["kind"] != kind
        or record["schema"] != 1
        or receipt.notification not in {"issue", "passed"}
    ):
        raise ValueError("Malformed or unresolved result")
    passed = receipt.notification == "passed"
    if not passed and kind == "stable":
        raise ValueError("A failed attempt cannot replace stable")
    platforms = []
    if passed:
        for platform, digest in sorted(state["candidate"].items()):
            platforms.append(f"{platform} `{digest}`")
    status = "Passed" if passed else "Held"
    link = f"[{at.astimezone(timezone.utc):%Y-%m-%d %H:%M} UTC]({FLEET}/actions/runs/{run})"
    return [status, version, ", ".join(platforms) or "—", link]


def report(manifest, reader=read):
    rows = [
        "# AIO reliability",
        "",
        "Stable and latest attempt are independent. Unverified means evidence is missing.",
        "",
        "| Application | Record | Result | Version | Platform and digest | Test run |",
        "|---|---|---|---|---|---|",
    ]
    invalid = False
    for repo in sorted(manifest.repos.values(), key=lambda r: r.name):
        if (
            repo.raw.get("catalog_published") is not True
            or repo.raw.get("public") is not True
        ):
            continue
        name = f"[{repo.name}](https://github.com/{repo.github_repo}/releases)"
        for kind in ("stable", "attempt"):
            try:
                fields = render(repo, kind, reader(repo.name, kind))
            except (
                URLError,
                OSError,
                ValueError,
                TypeError,
                KeyError,
                AttributeError,
                OverflowError,
            ):
                fields = ["Evidence unavailable or invalid", "—", "—", "—"]
                invalid = True
            rows.append("| " + " | ".join([name, kind] + fields) + " |")
    rows.extend([
        "",
        "## Separate upgrade exercises",
        "",
        "[Read the startup measurements and recovery results]"
        "(https://github.com/wgross19/awesome-unraid/blob/main/docs/image-observations.md). "
        "These tests cover specific versions and settings. They cannot change a stable result.",
    ])
    return "\n".join(rows) + "\n", invalid


if __name__ == "__main__":
    summary, failed = report(load_manifest(Path(".aio-fleet/fleet.yml")))
    print(summary)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a") as stream:
            stream.write(summary)
    raise SystemExit(int(failed))
