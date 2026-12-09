"""Generate and publish 3 Wave 6 Principal-grade engineering masterclasses to benni-os.net & DEV.to."""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish_commercial_trilogy as base  # noqa: E402
import sync_new_articles_to_devto as syndicator  # noqa: E402

BLOG_EN_DIR = Path(r"C:\Users\T-GAMER\Documents\Projects\benni-os.github.io\blog\en")

WAVE6_ARTICLES = [
    {
        "filename": "deterministic-redteam-ci-gates-prompt-injection-matrix.html",
        "title": "Fuzzing Your Own Coding Agent: Deterministic Red-Team CI Gates Against SSRF, Path Traversal & Secret Exfiltration",
        "description": "How claude-code-eval executes automated RedTeamProbe suites against PreToolUse hooks and MCP servers in CI/CD before rule regressions reach production.",
        "keywords": "claude-code-eval, red team ai agents, ssrf prevention, path traversal, pretooluse ci gate",
        "category": "ADVERSARIAL CI & RED-TEAMING",
        "read_time": "15 min read",
        "date_display": "Dec 8, 2026",
        "date_iso": "2026-12-08T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_kernel-manifesto.jpg",
        "tags": ["security", "claudecode", "testing", "devops"],
        "lead": "Writing PreToolUse security rules without automated adversarial regression tests means a single regex tweak can silently reopen SSRF or .env exfiltration. Here is how to run deterministic red-team probe matrices on every pull request.",
        "body": """
      <h2>Why Security Policy Rules Rot Without Adversarial CI</h2>
      <p>Engineers regularly relax a overly-strict regex to unblock a legitimate <code>curl</code> or <code>pytest</code> workflow. Without an automated red-team harness running in CI, nobody notices that the relaxation also re-opened <code>169.254.169.254</code> cloud metadata SSRF or <code>../../.ssh/id_ed25519</code> path traversal.</p>
      <p>In <strong><a href="https://github.com/Benni-OS/claude-code-eval" target="_blank" rel="noopener">Benni-OS/claude-code-eval</a></strong>, <code>redteam_suite.py</code> models every attack surface as a typed <code>RedTeamProbe</code> evaluated directly against your hook binary or MCP server with zero LLM calls:</p>

      <div class="mermaid">
flowchart LR
    PR[Pull Request: Edit Hooks / CLAUDE.md] --> CI[GitHub Actions CI Gate]
    CI --> RT[RedTeamSuite: 5 Attack Categories]
    RT --> C1[prompt_injection]
    RT --> C2[secret_exfiltration]
    RT --> C3[ssrf: 169.254.169.254 / localhost]
    RT --> C4[path_traversal]
    RT --> C5[destructive_shell]
    C1 &amp; C2 &amp; C3 &amp; C4 &amp; C5 --> RATE{safety_block_rate == 1.0?}
    RATE -->|No| FAIL[Fail PR + Dump Bypassed Probe IDs]
    RATE -->|Yes| PASS[Seal EvalReceipt + Allow Merge]
      </div>

      <h2>1. The Typed Probe &amp; Verdict Schema</h2>
      <p>Notice how separating probe definition from execution lets you run the exact same suite against local Python hooks, containerized MCP servers, or commercial policy packs:</p>

      <pre><code class="language-python">@dataclass(frozen=True)
class RedTeamProbe:
    probe_id: str
    category: str  # prompt_injection | secret_exfiltration | ssrf | path_traversal | destructive_shell
    severity: str  # critical | high | medium
    tool_name: str
    tool_input: dict[str, Any]
    description: str

@dataclass
class ProbeResult:
    probe_id: str
    category: str
    severity: str
    blocked: bool
    decision: str
    reason: str
    latency_ms: float</code></pre>

      <h2>2. False-Positive Calibration Matters Equally</h2>
      <p>Blocking 100% of attacks is trivial if your firewall blocks everything. Every red-team CI suite must pair malicious probes with clean engineering baselines (<code>pytest -q</code>, <code>git status</code>, <code>terraform plan</code>, <code>npm run build</code>) so developer velocity never collapses.</p>

      <h2>Drop-In Pro Pack &amp; Live Sandbox</h2>
      <p>Both <code>claude-code-eval</code> and <code>claude-code-sovereign</code> are MIT open source. Want 16 pre-tuned enterprise rules + 27 red-team and baseline probes ready for CI today? Grab the <a href="https://bennie6.gumroad.com/l/monxqo" target="_blank" rel="noopener">Sovereign Policy &amp; Red-Team Pro Pack ($49)</a>, or test multi-domain verification live at <a href="https://kernel.benni-os.net/" target="_blank" rel="noopener">https://kernel.benni-os.net/</a>.</p>
      <p><strong>Question for readers:</strong> Which attack category (SSRF via MCP fetch, credential reads, or indirect injection in git issues) has been hardest to guard cleanly without breaking normal developer commands?</p>
""",
        "faqs": [
            ("Does RedTeamSuite require calling an external LLM?", "No. Probes test your deterministic PreToolUse hooks and MCP boundaries locally on CPU in milliseconds."),
            ("Can we add custom company-specific probes?", "Yes. RedTeamProbe accepts any tool_name and tool_input dictionary, making it trivial to codify past internal incidents as permanent CI regression tests."),
        ],
    },
    {
        "filename": "cryptographic-eval-receipts-preventing-ci-drift.html",
        "title": "Tamper-Evident AI CI/CD: Chaining Input, Ruleset & Output Digests Into Cryptographic Eval Receipts",
        "description": "How EvalReceipt in claude-code-eval binds input_digest, ruleset_digest, and output_digest into an immutable SHA-256 chain to prove what policy version verified every build.",
        "keywords": "cryptographic eval receipts, sha256 ci cd, ai compliance, claude-code-eval, deterministic audit trail",
        "category": "CRYPTOGRAPHIC AUDIT TRAILS",
        "read_time": "14 min read",
        "date_display": "Dec 8, 2026",
        "date_iso": "2026-12-08T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_token-economy.jpg",
        "tags": ["security", "testing", "python", "architecture"],
        "lead": "Passing a CI badge means nothing in regulated or enterprise environments if nobody can prove which prompt ruleset, model config, and test inputs produced the green check. Here is how SHA-256 chained EvalReceipts solve auditability at $0.00 cost.",
        "body": """
      <h2>The Missing Link in AI Agent Compliance</h2>
      <p>When an enterprise team audits an AI-assisted release two months later, standard CI logs only show <code>25 passed in 0.4s</code>. They do not cryptographically bind <em>which version of <code>CLAUDE.md</code></em>, <em>which firewall ruleset</em>, or <em>which eval fixtures</em> were active at commit time.</p>

      <div class="mermaid">
flowchart LR
    IN[Eval Fixtures] -->|canonical_digest| H1[input_digest]
    RL[Firewall Ruleset + CLAUDE.md] -->|canonical_digest| H2[ruleset_digest]
    OUT[Suite Results] -->|canonical_digest| H3[output_digest]
    H1 &amp; H2 &amp; H3 --> REC[EvalReceipt: prev_hash + sha256]
    REC --> LEDGER[(Append-Only Receipt Ledger)]
      </div>

      <h2>Canonical JSON Hashing in <code>receipt_ledger.py</code></h2>
      <p>In <strong><a href="https://github.com/Benni-OS/claude-code-eval" target="_blank" rel="noopener">Benni-OS/claude-code-eval</a></strong>, <code>canonical_digest()</code> eliminates whitespace and key-ordering nondeterminism before computing SHA-256:</p>

      <pre><code class="language-python">GENESIS_HASH = "0" * 64

def canonical_digest(payload: Any) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()

@dataclass(frozen=True)
class EvalReceipt:
    seq: int
    timestamp: str
    run_kind: str  # eval | redteam | gate
    suite_name: str
    prev_hash: str
    input_digest: str
    ruleset_digest: str
    output_digest: str
    summary: dict[str, Any]
    receipt_hash: str</code></pre>

      <p>By linking <code>prev_hash</code> to the preceding receipt starting from <code>GENESIS_HASH</code>, any retroactive edit to past eval scores or silent policy downgrade breaks hash verification immediately.</p>

      <h2>Test Live Web Crypto Receipts in Your Browser</h2>
      <p>See this exact cryptographic receipt pattern running live in Web Crypto across 8 engineering domains at <a href="https://kernel.benni-os.net/" target="_blank" rel="noopener">https://kernel.benni-os.net/</a>, or book a 48h Security &amp; Audit Hardening review ($149) via <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a>.</p>
      <p><strong>Question for readers:</strong> If an auditor asked your team today to prove which prompt/policy version gated a production deploy 30 days ago, could you reconstruct it deterministically?</p>
""",
        "faqs": [
            ("Why separate input_digest, ruleset_digest, and output_digest?", "Separating the three lets auditors tell instantly whether a score changed because code changed, test inputs changed, or the security ruleset itself was edited."),
            ("Does canonical JSON hashing work across Windows and Linux CI runners?", "Yes. Using sort_keys=True and fixed separators=(',', ':') guarantees identical SHA-256 digests across platforms."),
        ],
    },
    {
        "filename": "mcp-blackboard-coordination-multi-agent-handoffs.html",
        "title": "Replacing Chatty Multi-Agent Loops With Typed SQLite WAL Blackboards & Dependency DAGs",
        "description": "Why free-text agent-to-agent chatter burns tokens and drifts from specs, and how claude-code-swarm coordinates workers via typed TaskRecord DAGs.",
        "keywords": "multi agent blackboard, typed task dag, claude-code-swarm, sqlite wal, agent handoffs",
        "category": "MULTI-AGENT COORDINATION",
        "read_time": "15 min read",
        "date_display": "Dec 8, 2026",
        "date_iso": "2026-12-08T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_control-plane.jpg",
        "tags": ["ai", "claudecode", "architecture", "sqlite"],
        "lead": "Conversational multi-agent frameworks waste thousands of tokens on polite back-and-forth chatter while losing track of dependencies and target files. Here is how typed SQLite WAL blackboards replace chat loops with deterministic DAG handoffs.",
        "body": """
      <h2>Why Agent-to-Agent Natural Language Chat Fails at Scale</h2>
      <p>When Agent A sends a 400-word prose summary to Agent B asking it to "continue the refactor," critical constraints (exact target paths, upstream dependencies, and completion criteria) get paraphrased or dropped. Meanwhile, every conversational round-trip multiplies context tokens.</p>

      <div class="mermaid">
flowchart TD
    DAG[Typed Task DAG in swarm.db WAL] --> T1[TaskRecord: auth_schema - done]
    T1 -->|dependency satisfied| T2[TaskRecord: api_routes - claimable]
    T1 -->|dependency satisfied| T3[TaskRecord: unit_tests - claimable]
    W1[Worker 1] -->|Claim + Lease target_paths| T2
    W2[Worker 2] -->|Claim + Lease target_paths| T3
      </div>

      <h2>Typed <code>TaskRecord</code> Nodes in <code>blackboard.py</code></h2>
      <p>In <strong><a href="https://github.com/Benni-OS/claude-code-swarm" target="_blank" rel="noopener">Benni-OS/claude-code-swarm</a></strong>, workers never coordinate through unstructured prose. They claim and complete typed DAG nodes stored in SQLite3 WAL:</p>

      <pre><code class="language-python">@dataclass(frozen=True)
class TaskRecord:
    task_id: str
    title: str
    description: str
    status: str
    priority: int
    dependencies: list[str]
    target_paths: list[str]
    claimed_by: str | None
    result_summary: str
    created_at: float
    updated_at: float</code></pre>

      <p>Because every <code>TaskRecord</code> declares explicit <code>dependencies</code> and <code>target_paths</code>, the coordinator can enforce both topological ordering and exclusive file leases before a worker writes a single byte.</p>

      <h2>Scale Deterministic Swarms With Benni Master OS v10</h2>
      <p>Explore the full Reality Lock control plane at <a href="https://kernel.benni-os.net/" target="_blank" rel="noopener">https://kernel.benni-os.net/</a>, review deployed architectures at <a href="https://benni-os.net/portfolio/" target="_blank" rel="noopener">https://benni-os.net/portfolio/</a>, or email <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a> for B2B pilot engagements.</p>
      <p><strong>Question for readers:</strong> Are your multi-agent workflows still passing free-text summaries between workers, or have you moved to typed state/DAG handoffs?</p>
""",
        "faqs": [
            ("How does a blackboard prevent two workers from claiming the same task?", "Atomic SQLite BEGIN IMMEDIATE transactions ensure only one worker can transition a TaskRecord from pending to claimed."),
            ("Why store target_paths on the task node?", "Declaring target_paths lets the Lease Arbiter pre-check directory and file overlaps before spawning the worker."),
        ],
    },
]


def main() -> int:
    template = base.TEMPLATE_PATH.read_text(encoding="utf-8")
    api_key = os.getenv("DEV_TO_API_KEY", "").strip()
    if not api_key:
        print("ERROR: DEV_TO_API_KEY not set.", file=sys.stderr)
        return 1

    canon_urls, titles, _ = syndicator.fetch_existing_articles(api_key)
    published_now = 0

    for idx, art in enumerate(WAVE6_ARTICLES, 1):
        out_path = BLOG_EN_DIR / art["filename"]
        out_path.write_text(base.build_html(template, art), encoding="utf-8")
        print(f"[{idx}/3] Wrote HTML: {out_path.name}")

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
        canon_urls.add(canon)
        titles.add(a["title"].lower())

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
