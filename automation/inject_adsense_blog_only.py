"""Ensure Google AdSense (ca-pub-6415277800729792) is present on all blog/ pages only, plus ads.txt."""

from __future__ import annotations

from pathlib import Path

REPO = Path(r"C:\Users\T-GAMER\Documents\Projects\benni-os.github.io")
ADS_TXT = "google.com, pub-6415277800729792, DIRECT, f08c47fec0942fa0\n"
SNIPPET = (
    "  <!-- Google AdSense -->\n"
    '  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6415277800729792" crossorigin="anonymous"></script>\n'
    "</head>"
)


def main() -> int:
    (REPO / "ads.txt").write_text(ADS_TXT, encoding="utf-8")
    (REPO / "public" / "ads.txt").write_text(ADS_TXT, encoding="utf-8")

    updated = 0
    total = 0
    for html_file in (REPO / "blog").rglob("*.html"):
        total += 1
        txt = html_file.read_text(encoding="utf-8")
        if "ca-pub-6415277800729792" in txt:
            continue
        if "</head>" in txt:
            txt = txt.replace("</head>", SNIPPET, 1)
            html_file.write_text(txt, encoding="utf-8")
            updated += 1
            print("Injected:", html_file.relative_to(REPO))

    # Verify root & portfolio remain AdSense-free
    for clean_path in (REPO / "index.html", REPO / "portfolio" / "index.html"):
        if clean_path.exists() and "ca-pub-" in clean_path.read_text(encoding="utf-8"):
            raise RuntimeError(f"Unexpected AdSense tag found in {clean_path}")

    print(f"Done. Blog HTMLs checked: {total} | Newly injected: {updated} | Root/Portfolio: CLEAN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
