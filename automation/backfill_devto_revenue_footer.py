"""Backfill all already-published DEV.to articles with the Open-Core Pro Pack, Sandbox, B2B & PayPal Lab footer."""

from __future__ import annotations

import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.request

FOOTER = (
    "\n\n---\n\n"
    "### Production Packs, B2B Pilots & Open-Source Research Lab\n\n"
    "All core tooling in the Benni-OS suite remains 100% open source (MIT). "
    "To fund ongoing GPU benchmarks and keep these tools free for the community:\n\n"
    "1. **Live Reality Lock Sandbox (Free):** Test deterministic verification invariants across 8 engineering packs at [benni-master-os.bennialencar.workers.dev](https://benni-master-os.bennialencar.workers.dev/).\n"
    "2. **Sovereign Policy & Red-Team Pro Pack ($49):** Drop-in PreToolUse guardrails & OWASP LLM probes at [bennie6.gumroad.com/l/monxqo](https://bennie6.gumroad.com/l/monxqo).\n"
    "3. **48h Security & FinOps Audit / B2B Pilots:** Book via `bennialencar@benni-os.net` ([Portfolio & Services](https://benni-os.net/portfolio/#services)).\n"
    "4. **Sponsor the Open-Source Research Lab:** Support reproducible benchmarks and new MIT releases via PayPal (`alencaroyale@gmail.com`) or star on [GitHub Benni-OS](https://github.com/Benni-OS).\n"
)


def _ctx() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


def main() -> int:
    api_key = os.getenv("DEV_TO_API_KEY", "").strip()
    if not api_key:
        print("DEV_TO_API_KEY missing", file=sys.stderr)
        return 1

    req = urllib.request.Request(
        "https://dev.to/api/articles/me?per_page=100",
        headers={"api-key": api_key, "User-Agent": "BenniOS-Backfill/1.0"},
    )
    items = json.loads(urllib.request.urlopen(req, context=_ctx(), timeout=30).read().decode("utf-8"))
    targets = [a for a in items if "alencaroyale@gmail.com" not in (a.get("body_markdown") or "")]
    print(f"Updating {len(targets)} articles...")

    updated = 0
    for idx, art in enumerate(targets, 1):
        art_id = art["id"]
        new_body = (art.get("body_markdown") or "").rstrip() + FOOTER
        payload = json.dumps({"article": {"body_markdown": new_body}}).encode("utf-8")

        for attempt in range(1, 6):
            put_req = urllib.request.Request(
                f"https://dev.to/api/articles/{art_id}",
                data=payload,
                headers={
                    "api-key": api_key,
                    "Content-Type": "application/json",
                    "User-Agent": "BenniOS-Backfill/1.0",
                },
                method="PUT",
            )
            try:
                with urllib.request.urlopen(put_req, context=_ctx(), timeout=30):
                    updated += 1
                    print(f"[{idx}/{len(targets)}] UPDATED id={art_id}")
                    break
            except urllib.error.HTTPError as exc:
                if exc.code == 429 and attempt < 5:
                    time.sleep(15)
                    continue
                print(f"[{idx}/{len(targets)}] WARN id={art_id} HTTP {exc.code}")
                break
        time.sleep(1.2)

    print(f"Done. Updated {updated}/{len(targets)} articles.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
