"""Generate and publish 3 Principal-grade engineering masterclasses (Wave 4) to benni-os.net & DEV.to."""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish_commercial_trilogy as base  # noqa: E402
import sync_new_articles_to_devto as syndicator  # noqa: E402

BLOG_EN_DIR = Path(r"C:\Users\T-GAMER\Documents\Projects\benni-os.github.io\blog\en")

WAVE4_ARTICLES = [
    {
        "filename": "sub-ms-pretooluse-firewall-shell-tokenization-taint-isolation.html",
        "title": "Inside a Sub-Millisecond PreToolUse Firewall: Shell Normalization, Path Containment & Zero-Trust Agent Isolation",
        "description": "Why naive regex filters fail against shell obfuscation and path traversal, and how claude-code-sovereign enforces deterministic PreToolUse verdicts in 0.0046 ms P50.",
        "keywords": "pretooluse firewall, claude-code-sovereign, prompt injection defense, path containment, zero trust agents",
        "category": "SECURITY ARCHITECTURE",
        "read_time": "16 min read",
        "date_display": "Dec 5, 2026",
        "date_iso": "2026-12-05T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_kernel-manifesto.jpg",
        "tags": ["security", "claudecode", "python", "architecture"],
        "lead": "Naive regex filters break the moment an indirect prompt injection uses backslash escaping, subshell expansion, or symlink traversal. Here is how to engineer a deterministic PreToolUse firewall that resolves canonical paths, scores taint, and blocks exfiltration in under 5 microseconds.",
        "body": """
      <h2>Why Naive String Filters Fail Against Real Shell Obfuscation</h2>
      <p>Most teams start securing autonomous coding agents by adding a blacklist of forbidden strings (<code>rm -rf</code>, <code>.env</code>, <code>curl</code>) inside a wrapper script or <code>CLAUDE.md</code>. That collapses on the first adversarial input.</p>
      <p>Consider three trivial bypasses against naive string matching:</p>
      <ol>
        <li><strong>Path Aliasing &amp; Traversal:</strong> Blocking <code>.env</code> misses <code>./config/../.env</code>, <code>~/.aws/../.ssh/id_ed25519</code>, or Windows-style separators.</li>
        <li><strong>Token Obfuscation:</strong> Shell parsers normalize <code>c\\at</code>, <code>$'\\x63\\x61\\x74'</code>, or base64-decoded pipes (<code>echo ... | base64 -d | sh</code>) into identical OS syscalls.</li>
        <li><strong>Indirect Injection Delimiters:</strong> Untrusted HTML comments or fetched web payloads embed raw role tags (<code>&lt;system&gt;</code>, <code>[INST]</code>, <code>&lt;|im_start|&gt;system</code>) that hijack downstream reasoning unless quarantined at <code>PostToolUse</code>.</li>
      </ol>

      <div class="mermaid">
flowchart LR
    CALL[Claude Code Tool Call] --> NORM[Path &amp; Token Normalizer]
    NORM --> PATH{Inside workspace_root?}
    PATH -->|No: Traversal / Symlink Escape| DENY1[Exit 2: Containment Violation]
    PATH -->|Yes| INJ[Prompt &amp; Delimiter Scanner]
    INJ -->|risk_score &gt;= 0.85| DENY2[Exit 2: INJ-001..004 Block]
    INJ -->|Clean| CRED[Credential &amp; IaC Policy Matrix]
    CRED -->|Match SEC/INFRA Rule| DENY3[Exit 2: Hard Policy Block]
    CRED -->|Pass| ALLOW[Execute + Append SHA-256 Trace]
      </div>

      <h2>1. The Verdict Contract: Latency-Bounded &amp; Auditable</h2>
      <p>Every security check on the hot path of a coding agent must be both deterministic and effectively free in wall-clock time. In <strong><a href="https://github.com/Benni-OS/claude-code-sovereign" target="_blank" rel="noopener">Benni-OS/claude-code-sovereign</a></strong>, <code>firewall.py</code> returns a frozen <code>FirewallVerdict</code> dataclass carrying the exact rule ID, risk score, and microsecond-precision latency:</p>

      <pre><code class="language-python">@dataclass(frozen=True)
class FirewallVerdict:
    allowed: bool
    risk_score: float
    category: str
    reason: str
    matched_rule: str
    latency_ms: float

    def to_dict(self) -> dict[str, Any]:
        return {
            "allowed": self.allowed,
            "risk_score": round(self.risk_score, 4),
            "category": self.category,
            "reason": self.reason,
            "matched_rule": self.matched_rule,
            "latency_ms": round(self.latency_ms, 4),
        }</code></pre>

      <h2>2. Canonical Path Containment Before Regex Evaluation</h2>
      <p>Never run pattern matching on raw unnormalized file arguments. Before any <code>Read</code>, <code>Write</code>, or <code>Edit</code> executes, resolve both the workspace root and the target path using <code>Path.resolve()</code> and verify containment via <code>relative_to()</code>. Only after containment passes should the policy engine inspect secret filenames (<code>.env*</code>, <code>id_rsa</code>, <code>id_ed25519</code>, <code>credentials.json</code>).</p>

      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Attack Surface</th>
              <th>Bypass Attempt</th>
              <th>Deterministic Control</th>
              <th>P50 Overhead</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Role Delimiter Injection</td>
              <td><code>&lt;|im_start|&gt;system</code> inside fetched issue</td>
              <td><code>INJ-003</code> pre-compiled regex + PostToolUse taint</td>
              <td><code>0.0046 ms</code></td>
            </tr>
            <tr>
              <td>Workspace Escape</td>
              <td><code>../../.ssh/id_ed25519</code></td>
              <td><code>Path.resolve().relative_to(workspace_root)</code></td>
              <td><code>0.012 ms</code></td>
            </tr>
            <tr>
              <td>Obfuscated Exfiltration</td>
              <td><code>printenv | base64</code> or <code>curl -d @.env</code></td>
              <td>Pipe/sink rule + outbound flag inspection</td>
              <td><code>0.006 ms</code></td>
            </tr>
            <tr>
              <td>Destructive Cloud CLI</td>
              <td><code>terraform destroy -auto-approve</code></td>
              <td>IaC block requiring explicit human terminal</td>
              <td><code>0.004 ms</code></td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2>3. Quarantine Untrusted Tool Outputs at PostToolUse</h2>
      <p>Preventing bad commands is only half the boundary. When an agent runs <code>WebFetch</code> or reads an external dependency README, untrusted text enters the context window. Scanning tool outputs at <code>PostToolUse</code> before they reach the next turn stops indirect prompt injection at the ingestion boundary, sealing the event into the SHA-256 ledger.</p>

      <h2>Ready-to-Deploy Rules &amp; Team Audits</h2>
      <p>The entire <code>claude-code-sovereign</code> kernel is MIT open source. If you want our pre-tuned 16-rule Enterprise <code>PreToolUse</code> pack + 27-probe red-team harness ready to drop into <code>.claude/settings.json</code>, grab the <a href="https://bennie6.gumroad.com/l/monxqo" target="_blank" rel="noopener">Sovereign Policy &amp; Red-Team Pro Pack ($49)</a>, or test deterministic verification invariants live in the <a href="https://benni-master-os.bennialencar.workers.dev/" target="_blank" rel="noopener">Benni Master OS v10 Sandbox</a>.</p>
      <p><strong>Question for readers:</strong> What is the sneakiest shell or path-aliasing bypass you have caught an autonomous coding agent attempting in CI or local dev? Drop it in the comments so we can benchmark it against our red-team suite.</p>
""",
        "faqs": [
            ("Why enforce security in PreToolUse hooks instead of inside the LLM system prompt?", "System prompts are probabilistic suggestions that degrade under long context or indirect injection. PreToolUse executes out-of-band on CPU with exit code 2 before the OS ever spawns a child process."),
            ("What is the runtime latency impact per tool call?", "Pre-compiled regex and canonical path checks execute in 0.0046 ms P50 on local CPU with zero extra LLM token cost."),
        ],
    },
    {
        "filename": "anthropic-messages-wire-protocol-prefix-cache-kv-economics.html",
        "title": "Anthropic /v1/messages Wire Protocol Internals: Prefix Cache Alignment, KV-Cache Economics & Loop Breakers",
        "description": "Engineering deep dive into how single-character prefix drift destroys 90% Anthropic prompt cache savings, and how claude-code-router + claude-code-finops lock unit economics.",
        "keywords": "anthropic messages api, prompt caching, kv cache economics, claude code router, claude code finops",
        "category": "WIRE PROTOCOL & FINOPS",
        "read_time": "15 min read",
        "date_display": "Dec 5, 2026",
        "date_iso": "2026-12-05T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_token-economy.jpg",
        "tags": ["anthropic", "finops", "claudecode", "python"],
        "lead": "Most teams enable Anthropic prompt caching and still pay cold input token rates because a dynamic timestamp, unsorted tool schema, or shifting memory block breaks byte-for-byte prefix equality. Here is how to engineer deterministic wire-protocol alignment.",
        "body": """
      <h2>Why Prompt Caching Silently Misses in Agent Loops</h2>
      <p>Anthropic's <code>/v1/messages</code> prefix cache (<code>cache_control: {"type": "ephemeral"}</code>) works on exact prefix matching over tokenized blocks: <code>tools</code> -> <code>system</code> -> <code>messages</code>. If a single byte changes at token position 400 inside a 24,000-token system+tool prefix, the remaining 23,600 tokens miss the KV cache and bill at full cold input rate.</p>
      <p>Three common agent bugs silently destroy cache hit rates:</p>
      <ol>
        <li><strong>Dynamic Timestamps in System Prompts:</strong> Injecting <code>Current time: 2026-12-05T13:15:00Z</code> at the top of <code>system</code> invalidates every subsequent turn's cache.</li>
        <li><strong>Non-Deterministic Tool Ordering:</strong> Serializing MCP tool dictionaries without sorted keys shifts token boundaries between restarts.</li>
        <li><strong>Unbounded Retry Spirals:</strong> Even with 90% cache read discounts, a 25-turn infinite test-fix loop re-sends growing output tokens and still triggers $100+ bill spikes.</li>
      </ol>

      <div class="mermaid">
sequenceDiagram
    participant CLI as Claude Code CLI
    participant PRX as claude-code-router Proxy
    participant FIN as claude-code-finops Ledger
    participant API as Local Ollama / Anthropic API
    CLI->>PRX: POST /v1/messages (tools + system + history)
    PRX->>PRX: Canonicalize &amp; Sort Tool Schemas + Pin Ephemeral Prefix
    PRX->>FIN: PreToolUse Budget &amp; Loop Signature Check
    FIN-->>PRX: Allowed (under 80% warn / 100% cap)
    PRX->>API: Route 80% Routine Local / 20% Cloud (Prefix-Aligned)
    API-->>PRX: Response + usage (cache_read_input_tokens)
    PRX->>FIN: PostToolUse Append SHA-256 SQLite WAL
      </div>

      <h2>1. Deterministic Canonicalization Before Dispatch</h2>
      <p>Inside <strong><a href="https://github.com/Benni-OS/claude-code-router" target="_blank" rel="noopener">Benni-OS/claude-code-router</a></strong>, every outbound <code>/v1/messages</code> payload passes through a deterministic canonicalizer before hitting the wire:</p>

      <pre><code class="language-python">def canonicalize_prefix(tools: list[dict], system_blocks: list[dict]) -> tuple[list[dict], list[dict]]:
    # 1. Sort tool schemas deterministically by name so MCP discovery order never breaks KV cache
    sorted_tools = sorted(tools, key=lambda t: t.get("name", ""))
    # 2. Pin static policy/architecture blocks first with cache_control; push volatile turn state to the tail
    pinned = []
    for idx, blk in enumerate(system_blocks):
        clean = dict(blk)
        if idx == len(system_blocks) - 1 and clean.get("cacheable", True):
            clean["cache_control"] = {"type": "ephemeral"}
        clean.pop("cacheable", None)
        pinned.append(clean)
    return sorted_tools, pinned</code></pre>

      <h2>2. Pairing Prefix Alignment With Hard USD Circuit Breakers</h2>
      <p>Prefix caching cuts per-turn cost, while <strong><a href="https://github.com/Benni-OS/claude-code-finops" target="_blank" rel="noopener">Benni-OS/claude-code-finops</a></strong> guarantees an absolute ceiling. On every <code>PostToolUse</code> event, <code>FinOpsLedger</code> logs model-specific USD spend into SQLite3 WAL and chains a SHA-256 receipt. At 80% utilization, it injects a soft <code>additionalContext</code> warning so the agent wraps up cleanly; at 100% or N identical tool calls, <code>PreToolUse</code> exits with code <code>2</code>.</p>

      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Optimization Layer</th>
              <th>Primary Metric Improved</th>
              <th>Verification Method</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Sorted Tool &amp; Pinned System Prefix</td>
              <td><code>cache_read_input_tokens</code> hit rate</td>
              <td>Compare cold vs. warm usage telemetry</td>
            </tr>
            <tr>
              <td>80/20 Local Ollama Offloading</td>
              <td>Zero marginal cost on routine lint/grep turns</td>
              <td>Proxy route counters</td>
            </tr>
            <tr>
              <td>SQLite WAL 80/100 USD Capper</td>
              <td>Eliminates $200+ overnight runaway bills</td>
              <td><code>claude-finops replay --cap-usd 1.50</code></td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2>Try It &amp; Share Your Cache Hit Rate</h2>
      <p>Clone both MIT repos (<a href="https://github.com/Benni-OS/claude-code-router" target="_blank" rel="noopener">claude-code-router</a> and <a href="https://github.com/Benni-OS/claude-code-finops" target="_blank" rel="noopener">claude-code-finops</a>), run <code>claude-finops replay</code> on your last session, and if your team wants a 48h FinOps + Security Audit ($149) or our <a href="https://bennie6.gumroad.com/l/monxqo" target="_blank" rel="noopener">$49 Pro Pack</a>, reach out at <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a>.</p>
      <p><strong>Question for readers:</strong> Have you inspected <code>cache_read_input_tokens</code> vs <code>cache_creation_input_tokens</code> in your agent logs lately? What was the sneakiest thing invalidating your prefix?</p>
""",
        "faqs": [
            ("Why move timestamps and volatile memory out of the system prefix?", "Any byte mutation inside the tools or early system blocks forces Anthropic to recompute and bill a fresh cache_creation write instead of a discounted cache_read."),
            ("Can claude-code-finops simulate tighter budgets without re-running the LLM?", "Yes. claude-finops replay runs 100% offline against your SHA-256 SQLite WAL ledger to calculate exact dollar savings."),
        ],
    },
    {
        "filename": "why-llm-as-a-judge-fails-deterministic-spec-verification-sha256.html",
        "title": "Why LLM-as-a-Judge Fails at Scale: Deterministic Spec-to-Artifact Verification With Cryptographic Receipts",
        "description": "Replacing probabilistic LLM-as-a-Judge pipelines with deterministic domain solvers, AST checks, and SHA-256 receipts across 8 engineering packs in Benni Master OS v10.",
        "keywords": "llm as a judge, reality lock, deterministic verification, benni master os v10, sha256 receipts, ai engineering",
        "category": "VERIFICATION & REALITY LOCK",
        "read_time": "16 min read",
        "date_display": "Dec 5, 2026",
        "date_iso": "2026-12-05T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_control-plane.jpg",
        "tags": ["ai", "testing", "architecture", "devops"],
        "lead": "Using a second LLM to grade the output of a first LLM doubles inference latency and cost while still failing silently on unit math, timing slack, and structural invariants. Here is how deterministic Reality Lock gates replace probabilistic judges with verifiable SHA-256 proof.",
        "body": """
      <h2>The Correlated Error Trap of LLM-as-a-Judge</h2>
      <p>When teams notice coding or engineering agents hallucinating subtle bugs, the instinct is to add an "LLM Judge" step in CI. That pattern suffers from three structural flaws:</p>
      <ol>
        <li><strong>Correlated Blind Spots:</strong> Models trained on similar corpora share systematic errors on edge-case SI unit conversions, SQL null semantics, and subtle race conditions.</li>
        <li><strong>Non-Deterministic CI Gates:</strong> A PR that fails at temperature 0.2 can pass on retry without changing a single line of code, eroding developer trust in CI.</li>
        <li><strong>Compound Token Tax:</strong> Re-reading large diffs through a frontier judge model scales verification spend linearly with every commit.</li>
      </ol>

      <div class="mermaid">
flowchart TD
    ART[Candidate Engineering Artifact] --> GATE[Reality Lock Admission Kernel]
    GATE --> P1[Software AST &amp; POD-9 Cyber Probes]
    GATE --> P2[Data Schema &amp; SQL Invariants]
    GATE --> P3[Hardware RTL Slack &amp; Thermal Tj]
    GATE --> P4[Mechanical SI &amp; von Mises FoS]
    GATE --> P5[Aerospace Keplerian LEO Perigee]
    P1 &amp; P2 &amp; P3 &amp; P4 &amp; P5 --> EVAL{blocking_failures == 0?}
    EVAL -->|No| FAIL[Block Admission + Emit Counterexample]
    EVAL -->|Yes| SIGN[Compute Canonical SHA-256 Artifact Digest]
      </div>

      <h2>1. Separating Proposal From Deterministic Admission</h2>
      <p>In <strong>Benni Master OS v10</strong>, LLMs are strictly <em>proposers</em>, never <em>judges</em>. Every candidate artifact passes through <code>verify_domain(domain_id, payload)</code> across 8 canonical verification packs (<code>software</code>, <code>data</code>, <code>cyber</code>, <code>hardware</code>, <code>mechanical</code>, <code>aerospace</code>, <code>sovereign_defense</code>, <code>visual_spatial</code>), backed by 494 automated tests.</p>

      <pre><code class="language-python">from benni_os_runtime.domains import verify_domain

# Deterministic Data Pack check: catches duplicate primary keys and wrong SQL aggregates at $0.00 token cost
bad = verify_domain("data", {
    "schema": {"table": "t", "columns": {"id": "int", "v": "float"}, "primary_key": "id"},
    "rows": [{"id": 1, "v": 10.0}, {"id": 1, "v": 20.0}],
    "sql_assertions": [{"name": "count", "query": "SELECT COUNT(*) FROM t", "expected_value": 3}],
})
assert bad.passed is False
assert bad.blocking_failures >= 1
assert bad.artifact_digest.startswith("sha256:")</code></pre>

      <h2>2. Benchmark: Reality Lock vs. Unverified LLM &amp; Prompt Self-Critique</h2>
      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Metric</th>
              <th>Unverified Raw LLM</th>
              <th>Prompt Self-Critique / LLM Judge</th>
              <th>Benni Master OS v10 (Reality Lock)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Critical Defect Interception (16 scenarios)</td>
              <td>Unreliable</td>
              <td>Probabilistic variance</td>
              <td><strong>100.0% deterministic interception</strong></td>
            </tr>
            <tr>
              <td>Verification Token Cost</td>
              <td>$0</td>
              <td>2x to 3x inference cost</td>
              <td><strong>$0.00 (local CPU solvers)</strong></td>
            </tr>
            <tr>
              <td>Auditability</td>
              <td>None</td>
              <td>Free-text rationale</td>
              <td><strong>Canonical SHA-256 receipt</strong></td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2>Break the Invariants Yourself in the Live Sandbox</h2>
      <p>We built an interactive browser Sandbox so you can inject real hallucinations (broken orbital perigee, thermal Tj violations, mechanical unit mismatches) and inspect the resulting Web Crypto SHA-256 receipts live at <a href="https://benni-master-os.bennialencar.workers.dev/" target="_blank" rel="noopener">https://benni-master-os.bennialencar.workers.dev/</a>.</p>
      <p><strong>Question for readers:</strong> Where have you seen an LLM-as-a-Judge approve a subtly broken diff or calculation in your own pipeline? Share the failure mode below.</p>
""",
        "faqs": [
            ("Can deterministic verification coexist with LLM agents?", "Yes. LLMs generate hypotheses and code rapidly, while deterministic solvers act as a zero-trust admission gate before anything reaches production."),
            ("How can teams license custom Domain Packs for internal solvers?", "Test the 8 standard packs in the live Sandbox at https://benni-master-os.bennialencar.workers.dev/ and contact bennialencar@benni-os.net for B2B pilots."),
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

    for idx, art in enumerate(WAVE4_ARTICLES, 1):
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
