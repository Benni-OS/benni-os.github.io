"""Fetch all unanswered DEV.to comments across Benni's published articles."""

from __future__ import annotations

import html
import json
import os
import re
import ssl
import sys
import urllib.request


def _ctx() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


def main() -> int:
    key = os.getenv("DEV_TO_API_KEY", "").strip()
    if not key:
        print("DEV_TO_API_KEY missing", file=sys.stderr)
        return 1

    req = urllib.request.Request(
        "https://dev.to/api/articles/me?per_page=100",
        headers={"api-key": key, "User-Agent": "BenniOS/1.0"},
    )
    articles = json.loads(urllib.request.urlopen(req, context=_ctx(), timeout=30).read().decode("utf-8"))

    found: list[dict] = []
    for art in articles:
        if (art.get("comments_count") or 0) == 0:
            continue
        aid = art["id"]
        creq = urllib.request.Request(
            f"https://dev.to/api/comments?a_id={aid}",
            headers={"api-key": key, "User-Agent": "BenniOS/1.0"},
        )
        comments = json.loads(urllib.request.urlopen(creq, context=_ctx(), timeout=30).read().decode("utf-8"))

        def walk(nodes: list[dict]) -> None:
            for c in nodes:
                user = (c.get("user") or {}).get("username", "")
                children = c.get("children") or []
                has_benni = any(((ch.get("user") or {}).get("username", "") == "bennialencar") for ch in children)
                if user and user != "bennialencar" and not has_benni:
                    raw_txt = html.unescape(re.sub(r"<[^>]+>", " ", c.get("body_html", "")))
                    txt = re.sub(r"\s+", " ", raw_txt).strip()
                    cid = c["id_code"]
                    found.append({
                        "url": f"https://dev.to/{user}/comment/{cid}",
                        "author": user,
                        "date": c.get("created_at", ""),
                        "article": art["title"],
                        "text": txt,
                    })
                walk(children)

        walk(comments)

    print(f"Unanswered DEV.to comments: {len(found)}")
    for item in found[:15]:
        print("---")
        print("URL:", item["url"])
        print("Author:", item["author"], "| Date:", item["date"])
        print("Article:", item["article"])
        print("Text:", item["text"][:450])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
