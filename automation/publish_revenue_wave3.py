"""Generate and publish the 3 Revenue Wave 3 articles focused on Swarm Locks, 80/20 FinOps Router, and B2B Domain Packs."""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish_commercial_trilogy as base  # noqa: E402
import sync_new_articles_to_devto as syndicator  # noqa: E402

BLOG_EN_DIR = Path(r"C:\Users\T-GAMER\Documents\Projects\benni-os.github.io\blog\en")
GUMROAD_URL = "https://bennie6.gumroad.com/l/monxqo"
SANDBOX_URL = "https://benni-master-os.bennialencar.workers.dev/"
PORTFOLIO_URL = "https://benni-os.net/portfolio/"

WAVE3_ARTICLES = [
    {
        "filename": "parallel-coding-agents-git-worktrees-sqlite-locks-roi.html",
        "title": "Why Parallel Coding Agents Corrupt Git Worktrees (And How Deterministic File Leases Eliminate Merge Chaos)",
        "description": "Running 4 parallel Claude Code workers without file-ownership leases wastes hours on broken merges. See how claude-code-swarm + Sovereign Pro Pack enforce zero-conflict execution.",
        "keywords": "claude code swarm, git worktrees, parallel coding agents, sqlite wal locks, devops roi",
        "category": "PARALLEL SWARMS & ROI",
        "read_time": "10 min read",
        "date_display": "Dec 3, 2026",
        "date_iso": "2026-12-03T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_control-plane.jpg",
        "tags": ["claudecode", "ai", "git", "architecture"],
        "lead": "Spawning multiple coding agents in parallel sounds fast until two workers refactor the same shared module simultaneously. Here is how deterministic file-ownership leases turn parallel agent runs into clean, mergeable PRs.",
        "body": f"""
      <h2>The Hidden Cost of Uncoordinated Agent Swarms</h2>
      <p>Git worktrees isolate working directories, not semantic file ownership. If Worker A modifies an interface signature while Worker B builds against the old contract, you end up paying twice: once in parallel API tokens and again in manual conflict resolution.</p>
      <p><strong><a href="https://github.com/Benni-OS/claude-code-swarm" target="_blank" rel="noopener">Benni-OS/claude-code-swarm</a></strong> enforces SQLite WAL file-ownership leases at <code>PreToolUse</code> before any worker acquires write access.</p>

      <h2>Combining Isolation With Security &amp; FinOps Gates</h2>
      <ol>
        <li><strong>File-Ownership Leases:</strong> Only the lease holder can write to a target file path; competing workers receive deterministic backoff instead of corrupting state.</li>
        <li><strong>Budget &amp; Loop Guardrails:</strong> Pair with <a href="https://github.com/Benni-OS/claude-code-finops" target="_blank" rel="noopener">claude-code-finops</a> so no parallel worker spirals past your session USD cap.</li>
        <li><strong>Enterprise PreToolUse Rules:</strong> Drop in the <a href="{GUMROAD_URL}" target="_blank" rel="noopener">Sovereign Policy &amp; Red-Team Pro Pack ($49)</a> to block credential reads and destructive infra commands across every spawned worker.</li>
      </ol>

      <div class="callout-box">
        <strong>Ready for Production Teams:</strong> Grab the <a href="{GUMROAD_URL}" target="_blank" rel="noopener">Sovereign Pro Pack ($49)</a> or book a 48h team architecture &amp; security audit ($149) via <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a>.
      </div>
""",
        "faqs": [
            ("How do file-ownership leases complement git worktrees?", "Worktrees isolate disk checkouts, while SQLite WAL leases coordinate who is permitted to modify shared interfaces across parallel runs before merge time."),
            ("Can we apply the Sovereign Pro Pack across all parallel swarm workers?", "Yes. Because hooks bind to .claude/settings.json, every spawned worker inherits the exact same PreToolUse security and FinOps boundaries."),
        ],
    },
    {
        "filename": "cut-claude-code-token-bills-80-percent-hybrid-ollama-routing.html",
        "title": "Cutting Claude Code Token Bills by 80% With Hybrid Local Ollama Routing and USD Circuit Breakers",
        "description": "Route routine file searches and boilerplate to local 8-16 GB GPUs while reserving frontier cloud models for complex architecture, backed by claude-code-router and claude-code-finops.",
        "keywords": "claude code router, ollama hybrid routing, llm finops, 80 20 token rule, reduce ai costs",
        "category": "FINOPS & COST REDUCTION",
        "read_time": "9 min read",
        "date_display": "Dec 3, 2026",
        "date_iso": "2026-12-03T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_token-economy.jpg",
        "tags": ["claudecode", "finops", "ollama", "python"],
        "lead": "Most coding agent turns do not need a frontier reasoning model. Routing routine classification, test scaffolding, and AST compaction through local GPUs slashes monthly token invoices while keeping frontier quality where it counts.",
        "body": f"""
      <h2>The 80/20 Economics of Coding Agent Traffic</h2>
      <p>In production coding sessions, roughly 80% of tool calls involve file discovery, grep parsing, boilerplate edits, and repetitive test retries. Paying top-tier cloud per-token pricing on every routine turn destroys unit economics.</p>
      <p>Combining <strong><a href="https://github.com/Benni-OS/claude-code-router" target="_blank" rel="noopener">claude-code-router</a></strong> with <strong><a href="https://github.com/Benni-OS/claude-code-finops" target="_blank" rel="noopener">claude-code-finops</a></strong> gives teams both proactive cost routing and hard reactive spend caps.</p>

      <h2>The 3-Layer Cost Control Stack</h2>
      <ol>
        <li><strong>AST Context Compaction:</strong> Strip irrelevant boilerplate before payloads cross the wire.</li>
        <li><strong>Local-First MoE Offloading:</strong> Route routine turns to local Ollama endpoints on 8 to 16 GB consumer GPUs.</li>
        <li><strong>Hard PreToolUse USD Cap:</strong> Enforce per-session dollar ceilings and identical-call loop breakers in under 1 ms.</li>
      </ol>

      <div class="callout-box">
        <strong>Immediate ROI:</strong> Want us to configure hybrid routing, USD circuit breakers, and PreToolUse security for your engineering team in 48 hours? Book a $149 Audit at <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a> or grab the <a href="{GUMROAD_URL}" target="_blank" rel="noopener">$49 Pro Pack on Gumroad</a>.
      </div>
""",
        "faqs": [
            ("Do we lose coding quality when routing routine turns locally?", "No. Complex architectural synthesis and final reasoning stay on frontier cloud models while deterministic routing handles routine discovery and boilerplate."),
            ("How fast can we see token savings?", "Teams running claude-code-router plus claude-code-finops see immediate per-session spend reductions on their very first sprint."),
        ],
    },
    {
        "filename": "hardware-robotics-defense-teams-benni-master-os-v10-domain-packs.html",
        "title": "Why Hardware, Robotics, and Aerospace Teams Cannot Ship With Raw LLMs (Inside Benni Master OS v10 Domain Packs)",
        "description": "See how high-consequence engineering teams enforce thermal Tj limits, von Mises safety factors, and LEO orbital perigee via Benni Master OS v10 Reality Lock.",
        "keywords": "benni master os v10, hardware ai verification, robotics engineering ai, aerospace orbital mechanics, b2b ai pilot",
        "category": "HIGH-TICKET B2B & INDUSTRIAL",
        "read_time": "11 min read",
        "date_display": "Dec 3, 2026",
        "date_iso": "2026-12-03T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_kernel-manifesto.jpg",
        "tags": ["ai", "hardware", "robotics", "architecture"],
        "lead": "A hallucinated web button is a minor bug. A hallucinated thermal ceiling, factor of safety, or orbital perigee is a catastrophic hardware failure. Here is why deep-tech teams license Benni Master OS v10 Domain Packs.",
        "body": f"""
      <h2>Where Probabilistic Code Generation Hits a Brick Wall</h2>
      <p>Standard LLM coding assistants have zero native understanding of SI unit consistency, silicon setup/hold timing closure, or structural safety margins. Without deterministic verification gates, engineers spend more time auditing AI output than writing specs.</p>
      <p><strong>Benni Master OS v10</strong> wraps 38 canonical skills and 8 deterministic verification packs inside Reality Lock, achieving <strong>100.0% deterministic defect interception across 16 critical scenarios</strong> backed by 494 passing tests.</p>

      <h2>Live Interactive Verification in Your Browser</h2>
      <p>Test real domain defects and SHA-256 cryptographic receipts right now inside the live Sandbox at <a href="{SANDBOX_URL}" target="_blank" rel="noopener">{SANDBOX_URL}</a>.</p>

      <h2>B2B Pilot &amp; Custom Domain Pack Licensing</h2>
      <p>We partner directly with CTOs, VP Engineering leaders, and deep-tech startups to integrate custom deterministic Domain Packs into CI/CD pipelines. Review deployed architectures at <a href="{PORTFOLIO_URL}" target="_blank" rel="noopener">{PORTFOLIO_URL}</a> or email <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a> to schedule a paid B2B pilot.</p>
""",
        "faqs": [
            ("Can Benni Master OS v10 integrate with our existing internal engineering solvers?", "Yes. Custom Domain Packs wrap your proprietary Python, C++, or Verilator solvers behind the standardized Reality Lock admission gate and SHA-256 receipt pipeline."),
            ("How do we start a B2B pilot?", "Test the live Sandbox at https://benni-master-os.bennialencar.workers.dev/ and send your target domain and CI/CD requirements to bennialencar@benni-os.net."),
        ],
    },
]


def main() -> int:
    template = base.TEMPLATE_PATH.read_text(encoding="utf-8")
    for art in WAVE3_ARTICLES:
        out_path = BLOG_EN_DIR / art["filename"]
        out_path.write_text(base.build_html(template, art), encoding="utf-8")
        print(f"Wrote {out_path}")

    api_key = os.getenv("DEV_TO_API_KEY", "").strip()
    if not api_key:
        print("ERROR: DEV_TO_API_KEY not set.", file=sys.stderr)
        return 1

    canon_urls, titles, _ = syndicator.fetch_existing_articles(api_key)
    published_now = 0
    for idx, art in enumerate(WAVE3_ARTICLES, 1):
        payload = syndicator.extract_article_payload(art["filename"], art["tags"])
        a = payload["article"]
        canon = a["canonical_url"].rstrip("/")
        if canon in canon_urls or a["title"].lower() in titles:
            print(f"[{idx}/3] SKIP (already live): {a['title']}")
            continue

        if published_now > 0:
            print("Sleeping 32s to respect DEV.to rate limit...")
            time.sleep(32)

        res = syndicator.publish_with_retry(api_key, payload)
        published_now += 1
        print(f"[{idx}/3] PUBLISHED: {res.get('title')} -> {res.get('url')}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
