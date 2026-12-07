"""Replace kernel.benni-os.net with kernel.benni-os.net across repos, blog, OpenMausBot, and DEV.to."""

from __future__ import annotations

import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

OLD_HOST = "kernel.benni-os.net"
NEW_HOST = "kernel.benni-os.net"


def replace_in_file(path: Path) -> bool:
    if not path.exists():
        return False
    txt = path.read_text(encoding="utf-8")
    if OLD_HOST not in txt:
        return False
    path.write_text(txt.replace(OLD_HOST, NEW_HOST), encoding="utf-8")
    return True


def update_local_files() -> None:
    # 1. 5 Claude Code repos
    for r in ("claude-code-sovereign", "claude-code-swarm", "claude-code-eval", "claude-code-router", "claude-code-finops"):
        p = Path(r"C:\Users\T-GAMER\Documents\Projects") / r / "README.md"
        if replace_in_file(p):
            print("Updated repo README:", r)

    # 2. benni-os.github.io (portfolio, blog, automation)
    site = Path(r"C:\Users\T-GAMER\Documents\Projects\benni-os.github.io")
    changed = 0
    for pattern_dir in (site / "portfolio", site / "public" / "portfolio", site / "blog", site / "automation"):
        if not pattern_dir.exists():
            continue
        for f in pattern_dir.rglob("*"):
            if f.is_file() and f.suffix in (".html", ".py"):
                if replace_in_file(f):
                    changed += 1
    print(f"Updated benni-os.github.io files: {changed}")

    # 3. OpenMausBot souls & bots.json
    omb = Path(r"C:\Users\T-GAMER\.openmausbot")
    if omb.exists():
        for f in [omb / "bots.json", *(omb / "bots").rglob("SOUL.md")]:
            if replace_in_file(f):
                print("Updated OpenMausBot:", f.name)


def update_devto() -> None:
    api_key = os.getenv("DEV_TO_API_KEY", "").strip()
    if not api_key:
        print("DEV_TO_API_KEY missing, skipping DEV.to", file=sys.stderr)
        return
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    req = urllib.request.Request(
        "https://dev.to/api/articles/me?per_page=100",
        headers={"api-key": api_key, "User-Agent": "BenniOS-DomainMigration/1.0"},
    )
    items = json.loads(urllib.request.urlopen(req, context=ctx, timeout=30).read().decode("utf-8"))
    targets = [a for a in items if OLD_HOST in (a.get("body_markdown") or "")]
    print(f"DEV.to articles to update: {len(targets)}")

    updated = 0
    for idx, art in enumerate(targets, 1):
        new_body = (art.get("body_markdown") or "").replace(OLD_HOST, NEW_HOST)
        payload = json.dumps({"article": {"body_markdown": new_body}}).encode("utf-8")
        for attempt in range(1, 6):
            put_req = urllib.request.Request(
                f"https://dev.to/api/articles/{art['id']}",
                data=payload,
                headers={
                    "api-key": api_key,
                    "Content-Type": "application/json",
                    "User-Agent": "BenniOS-DomainMigration/1.0",
                },
                method="PUT",
            )
            try:
                with urllib.request.urlopen(put_req, context=ctx, timeout=30):
                    updated += 1
                    print(f"[{idx}/{len(targets)}] DEV.to UPDATED id={art['id']}")
                    break
            except urllib.error.HTTPError as exc:
                if exc.code == 429 and attempt < 5:
                    time.sleep(15)
                    continue
                print(f"[{idx}/{len(targets)}] WARN id={art['id']} HTTP {exc.code}")
                break
        time.sleep(1.1)
    print(f"DEV.to updated: {updated}/{len(targets)}")


if __name__ == "__main__":
    update_local_files()
    update_devto()
