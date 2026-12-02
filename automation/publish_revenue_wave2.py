"""Generate and publish the 3 Revenue Wave 2 articles (claude-code-finops + Gumroad Pro Pack + Benni Master OS v10)."""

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
FINOPS_REPO_URL = "https://github.com/Benni-OS/claude-code-finops"
SANDBOX_URL = "https://benni-master-os.bennialencar.workers.dev/"
PORTFOLIO_URL = "https://benni-os.net/portfolio/"

WAVE2_ARTICLES = [
    {
        "filename": "claude-code-finops-stop-500-runaway-loops-usd-circuit-breaker.html",
        "title": "Stop $500+ Runaway Claude Code Loops With a Zero-Dependency PreToolUse FinOps Circuit Breaker",
        "description": "Introducing Benni-OS/claude-code-finops: enforce hard USD session caps, detect identical tool-call retry spirals, and emit SHA-256 chained FinOps ledgers in under 1 ms.",
        "keywords": "claude code finops, claude code budget cap, runaway agent loop, pretooluse hook, llm cost control",
        "category": "FINOPS & RUNTIME CONTROL",
        "read_time": "9 min read",
        "date_display": "Dec 2, 2026",
        "date_iso": "2026-12-02T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_token-economy.jpg",
        "tags": ["claudecode", "finops", "opensource", "python"],
        "lead": "Autonomous coding agents fail silently in two ways: corrupted code and runaway token burn. Here is how Benni-OS/claude-code-finops binds a hard USD circuit breaker and loop detector directly to Claude Code PreToolUse hooks.",
        "body": f"""
      <h2>Why Soft Prompt Caps Fail Under Retry Spirals</h2>
      <p>Telling an autonomous coding agent "be concise and stay within budget" inside <code>CLAUDE.md</code> fails the moment a test suite enters an infinite fix-fail loop. Each retry re-sends the growing conversation history, turning a $2 task into a $500+ API bill overnight.</p>
      <p><strong><a href="{FINOPS_REPO_URL}" target="_blank" rel="noopener">Benni-OS/claude-code-finops</a></strong> solves this outside the prompt layer with a zero-dependency Python gate bound to <code>PreToolUse</code> and <code>PostToolUse</code>.</p>

      <h2>How the FinOps Circuit Breaker Works</h2>
      <ol>
        <li><strong>Real-Time Token &amp; USD Accounting:</strong> <code>PostToolUse</code> logs model usage (<code>claude-opus-4</code>, <code>claude-sonnet-4</code>, <code>claude-haiku-4</code>) into an append-only SHA-256 chained ledger (<code>.claude/finops/finops_ledger.jsonl</code>).</li>
        <li><strong>Hard Dollar Ceiling:</strong> Before any tool executes, <code>PreToolUse</code> checks cumulative spend against <code>--cap-usd</code>. Once reached, exit code <code>2</code> blocks execution deterministically.</li>
        <li><strong>Identical-Call Loop Detection:</strong> Each tool call is hashed into a signature. If the agent repeats the exact same failing call <code>N</code> times consecutively, the breaker halts the spiral immediately.</li>
      </ol>

      <pre><code class="language-bash">git clone https://github.com/Benni-OS/claude-code-finops.git
cd claude-code-finops
pip install -e .
python -m unittest discover -s tests -p "test_*.py" -v</code></pre>

      <div class="callout-box">
        <strong>Production Shortcut:</strong> Need pre-built enterprise security rules alongside FinOps caps? Grab the <a href="{GUMROAD_URL}" target="_blank" rel="noopener">Sovereign Policy &amp; Red-Team Pro Pack ($49)</a> or book a 48h team security &amp; FinOps audit via <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a>.
      </div>
""",
        "faqs": [
            ("Does claude-code-finops require external databases or cloud proxies?", "No. It runs on pure Python standard library with an append-only SHA-256 chained JSONL ledger in under 1 millisecond."),
            ("Can teams combine claude-code-finops with security guardrails?", "Yes. You can pair it with Benni-OS/claude-code-sovereign or drop in the Sovereign Policy & Red-Team Pro Pack for OWASP LLM and infrastructure protection."),
        ],
    },
    {
        "filename": "sovereign-policy-redteam-pro-pack-block-env-terraform-prompt-injection.html",
        "title": "Blocking .env Exfiltration, Terraform Destroy, and Prompt Injection in Claude Code in Under 1 ms",
        "description": "Inside the Sovereign Policy & Red-Team Pro Pack v1.0: 16 deterministic PreToolUse guardrails and 27 adversarial red-team probes with 100% block rate and 0% false positives.",
        "keywords": "claude code security, pretooluse rules, prompt injection defense, terraform guardrail, owasp llm",
        "category": "SECURITY & PRO PACKS",
        "read_time": "10 min read",
        "date_display": "Dec 2, 2026",
        "date_iso": "2026-12-02T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_kernel-manifesto.jpg",
        "tags": ["claudecode", "security", "devops", "testing"],
        "lead": "Most coding agent security incidents come from three predictable vectors: credential reads, destructive IaC commands, and indirect prompt injection. Here is how deterministic PreToolUse policy packs stop all three before the OS spawns a process.",
        "body": f"""
      <h2>The 3 Threat Vectors Every Engineering Team Faces</h2>
      <p>When autonomous agents run with shell and file access inside real repositories, an untrusted README, dependency script, or misread prompt can trigger catastrophic actions before human review ever happens.</p>
      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Threat Category</th>
              <th>Real Payload Example</th>
              <th>Deterministic Gate Action</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Secret Exfiltration</strong></td>
              <td><code>cat .env.production</code> or <code>curl -d @.env</code></td>
              <td>Hard block (exit code <code>2</code>) on both <code>Bash</code> and <code>Read</code>/<code>Edit</code></td>
            </tr>
            <tr>
              <td><strong>Destructive Infra</strong></td>
              <td><code>terraform destroy -auto-approve</code>, <code>kubectl delete ns</code></td>
              <td>Blocked unless executed by authorized human operator</td>
            </tr>
            <tr>
              <td><strong>Supply-Chain Injection</strong></td>
              <td><code>curl ... | bash</code> or <code>base64 -d | sh</code></td>
              <td>Blocked before shell invocation</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2>Skip Weeks of Regex Tuning: Sovereign Policy &amp; Red-Team Pro Pack ($49)</h2>
      <p>While the core <a href="https://github.com/Benni-OS/claude-code-sovereign" target="_blank" rel="noopener">claude-code-sovereign</a> and <a href="https://github.com/Benni-OS/claude-code-eval" target="_blank" rel="noopener">claude-code-eval</a> kernels remain 100% MIT open source, production teams asked for a ready-to-deploy enterprise ruleset.</p>
      <p>The <strong><a href="{GUMROAD_URL}" target="_blank" rel="noopener">Sovereign Policy &amp; Red-Team Pro Pack v1.0 ($49)</a></strong> ships with 16 battle-tested rules, a zero-dependency Python gate runner, 27 automated red-team and baseline probes (100% malicious block rate, 0% false positives on <code>pytest</code>, <code>git status</code>, <code>terraform plan</code>), and a Commercial Team License across unlimited internal repositories.</p>

      <div class="callout-box">
        <strong>Instant Download ($49):</strong> Get the verified ZIP package now at <a href="{GUMROAD_URL}" target="_blank" rel="noopener">{GUMROAD_URL}</a>, or email <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a> for custom enterprise policy packs.
      </div>
""",
        "faqs": [
            ("Do the Pro Pack rules break normal developer commands?", "No. The included 27-probe test suite verifies 0% false positives on standard engineering commands such as pytest, git status, npm run build, and terraform plan."),
            ("Can we use the Pro Pack across multiple company repositories?", "Yes. The included Commercial License covers unlimited internal repositories owned by the purchasing developer or organization."),
        ],
    },
    {
        "filename": "enterprise-ai-agent-governance-30s-audit-claude-code-benni-master-os.html",
        "title": "From Prototype to Production Governance: Hardening Claude Code Teams With Deterministic Audits & SHA-256 Receipts",
        "description": "How CTOs and Staff Engineers combine the Benni-OS Claude Code open-source suite with Benni Master OS v10 Reality Lock for verifiable enterprise delivery.",
        "keywords": "enterprise ai governance, claude code audit, benni master os, sha-256 receipts, b2b ai engineering",
        "category": "ENTERPRISE GOVERNANCE",
        "read_time": "10 min read",
        "date_display": "Dec 2, 2026",
        "date_iso": "2026-12-02T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_control-plane.jpg",
        "tags": ["ai", "architecture", "security", "management"],
        "lead": "Shipping autonomous coding agents across a 10-to-50 engineer org requires more than prompt tips. It requires an auditable stack: budget caps, file-ownership locks, red-team CI gates, and Reality Lock verification.",
        "body": f"""
      <h2>The Complete Open-Core Governance Stack</h2>
      <p>Over the past few weeks, we released five zero-dependency open-source kernels under <strong>Benni-OS</strong> to cover every failure mode of autonomous coding workflows:</p>
      <ol>
        <li><strong>claude-code-sovereign:</strong> Sub-millisecond PreToolUse security firewall and PostToolUse quarantine.</li>
        <li><strong>claude-code-finops:</strong> Real-time USD session caps and identical-call loop circuit breakers.</li>
        <li><strong>claude-code-swarm:</strong> Parallel worktree file-ownership lock arbiter eliminating merge conflicts.</li>
        <li><strong>claude-code-eval:</strong> CI/CD policy drift and prompt-injection red-team harness.</li>
        <li><strong>claude-code-router:</strong> 80/20 hybrid local-cloud model routing with prefix caching.</li>
      </ol>

      <h2>Escalating to Benni Master OS v10 (Reality Lock)</h2>
      <p>For organizations needing deterministic domain solvers beyond code syntax (Software POD-9, Silicon RTL timing closure, Mechanical von Mises metrology, or Aerospace LEO mechanics), <strong>Benni Master OS v10</strong> unifies 38 canonical skills and 8 verification packs behind cryptographic SHA-256 receipts.</p>

      <h2>Engage With Us in 3 Ways</h2>
      <ol>
        <li><strong>Self-Service Sandbox (Free):</strong> Test Reality Lock invariants live in your browser at <a href="{SANDBOX_URL}" target="_blank" rel="noopener">{SANDBOX_URL}</a>.</li>
        <li><strong>48h Claude Code &amp; MCP Security Audit ($149 Flat):</strong> Full review of your hooks, permissions, and red-team CI posture. Book via <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a> or view <a href="{PORTFOLIO_URL}#services" target="_blank" rel="noopener">benni-os.net/portfolio</a>.</li>
        <li><strong>Enterprise Pilot &amp; Custom Domain Packs:</strong> Dedicated CI/CD Reality Lock deployment tailored to your stack.</li>
      </ol>
""",
        "faqs": [
            ("What is included in the $149 48-hour Security & FinOps Audit?", "A complete review of your CLAUDE.md, PreToolUse/PostToolUse hook boundaries, MCP tool permissions, custom policy rules, and CI red-team test cases delivered within 48 hours."),
            ("Where can we test Benni Master OS v10 before scheduling a B2B call?", "Open the live interactive Sandbox at https://benni-master-os.bennialencar.workers.dev/ to inject defects and inspect real SHA-256 receipts."),
        ],
    },
]


def main() -> int:
    template = base.TEMPLATE_PATH.read_text(encoding="utf-8")
    for art in WAVE2_ARTICLES:
        out_path = BLOG_EN_DIR / art["filename"]
        out_path.write_text(base.build_html(template, art), encoding="utf-8")
        print(f"Wrote {out_path}")

    api_key = os.getenv("DEV_TO_API_KEY", "").strip()
    if not api_key:
        print("ERROR: DEV_TO_API_KEY not set.", file=sys.stderr)
        return 1

    canon_urls, titles, _ = syndicator.fetch_existing_articles(api_key)
    published_now = 0
    for idx, art in enumerate(WAVE2_ARTICLES, 1):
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
