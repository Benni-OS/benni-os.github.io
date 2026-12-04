"""Upgrade the 3 Wave 3 articles to full Staff/Principal Engineer depth on benni-os.net and DEV.to."""

from __future__ import annotations

import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish_commercial_trilogy as base  # noqa: E402
import sync_new_articles_to_devto as syndicator  # noqa: E402

BLOG_EN_DIR = Path(r"C:\Users\T-GAMER\Documents\Projects\benni-os.github.io\blog\en")
GUMROAD_URL = "https://bennie6.gumroad.com/l/monxqo"
SANDBOX_URL = "https://benni-master-os.bennialencar.workers.dev/"
PORTFOLIO_URL = "https://benni-os.net/portfolio/"

UPGRADES = [
    {
        "devto_id": 5179249,
        "filename": "parallel-coding-agents-git-worktrees-sqlite-locks-roi.html",
        "title": "Why Parallel Coding Agents Corrupt Git Worktrees (And How Deterministic File Leases Eliminate Merge Chaos)",
        "description": "Deep architectural breakdown of hierarchical POSIX path leases, SQLite3 WAL lock arbiters, TTL crash recovery, and merge-gate verification in Benni-OS/claude-code-swarm.",
        "keywords": "claude code swarm, git worktrees, sqlite wal locks, parallel coding agents, lease arbiter, pretooluse",
        "category": "PARALLEL SWARMS & SYSTEMS",
        "read_time": "14 min read",
        "date_display": "Dec 3, 2026",
        "date_iso": "2026-12-03T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_control-plane.jpg",
        "tags": ["claudecode", "ai", "git", "architecture"],
        "lead": "Git worktrees isolate filesystem checkouts, not semantic ownership. Without a deterministic lease arbiter at PreToolUse, four parallel agents will happily refactor incompatible halves of the same module and burn double the tokens resolving self-inflicted merge conflicts.",
        "body": """
      <h2>The Worktree Illusion: Disk Isolation Is Not Semantic Isolation</h2>
      <p>Every team scaling autonomous coding agents hits the same wall in week two. You spin up four parallel Claude Code instances using <code>git worktree add</code> so each worker has its own directory and branch. On paper, nothing can collide.</p>
      <p>In practice, Worker A edits <code>src/core/auth.py</code> to change a token dataclass while Worker B modifies <code>src/core/</code> tests or callers assuming the old signature. Both workers pass their local checks in isolation. When you merge, Git either throws a conflict on shared files or worse: merges cleanly at the line level while silently breaking runtime contracts.</p>
      <p>You just paid 4x inference tokens to generate broken integration work.</p>

      <div class="mermaid">
flowchart LR
    W1[Worker A Worktree] -->|PreToolUse: Write src/core/auth.py| LA[SQLite3 WAL Lease Arbiter]
    W2[Worker B Worktree] -->|PreToolUse: Edit src/core/| LA
    LA -->|Check paths_overlap + TTL| DB[(swarm.db WAL)]
    LA -->|Owner Match: Allow| W1
    LA -->|Conflict: Exit 2 Backoff| W2
    W1 -->|Stop Hook| MG[Deterministic Merge Gate]
    MG -->|AST + Test Verify| MAIN[Clean Fast-Forward Merge]
      </div>

      <h2>1. Hierarchical POSIX Path Normalization &amp; Overlap Detection</h2>
      <p>Naïve file locks compare exact string equality (<code>path_a == path_b</code>). That fails immediately in real repositories: one agent acquires an exclusive lease on <code>src/core/</code> while another attempts to write <code>./src/core/auth.py</code> or an absolute Windows/POSIX path resolving to the same file.</p>
      <p>In <strong><a href="https://github.com/Benni-OS/claude-code-swarm" target="_blank" rel="noopener">Benni-OS/claude-code-swarm</a></strong>, <code>lease_arbiter.py</code> normalizes every incoming <code>Read</code>, <code>Write</code>, and <code>Edit</code> path against <code>repo_root</code> into canonical POSIX keys and enforces prefix-tree overlap checks:</p>

      <pre><code class="language-python">def normalize_lease_path(raw_path: str, repo_root: Path | None = None) -> str:
    text = raw_path.strip().replace("\\\\", "/")
    if repo_root is not None:
        try:
            candidate = Path(raw_path)
            if candidate.is_absolute():
                rel = candidate.resolve().relative_to(repo_root.resolve())
                text = rel.as_posix()
        except ValueError:
            pass
    is_dir_hint = text.endswith("/")
    cleaned = str(PurePosixPath(text))
    if cleaned in ("", "."):
        return "."
    if cleaned.startswith("./"):
        cleaned = cleaned[2:]
    if is_dir_hint and not cleaned.endswith("/"):
        cleaned += "/"
    return cleaned

def paths_overlap(path_a: str, path_b: str) -> bool:
    a = path_a.rstrip("/")
    b = path_b.rstrip("/")
    if a == "." or b == ".":
        return True
    if a == b:
        return True
    return b.startswith(a + "/") or a.startswith(b + "/")</code></pre>

      <h2>2. Exclusive vs. Shared Leases Under SQLite3 WAL</h2>
      <p>Blocking all concurrent reads kills swarm throughput. Instead, <code>LeaseRecord(path, worker_id, mode, acquired_at, expires_at)</code> distinguishes <code>shared</code> read leases from <code>exclusive</code> write leases inside a single SQLite3 Write-Ahead Logging (WAL) database:</p>

      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Requested Operation</th>
              <th>Existing Active Lease</th>
              <th>Arbiter Decision</th>
              <th>Rationale</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><code>Read</code> (<code>shared</code>)</td>
              <td><code>shared</code> by Worker B</td>
              <td><strong>Allow (exit 0)</strong></td>
              <td>Concurrent readers never corrupt shared state</td>
            </tr>
            <tr>
              <td><code>Write</code> / <code>Edit</code> (<code>exclusive</code>)</td>
              <td><code>shared</code> by Worker B</td>
              <td><strong>Deny (exit 2)</strong></td>
              <td>Prevents dirty reads while another worker inspects contracts</td>
            </tr>
            <tr>
              <td><code>Write</code> (<code>exclusive</code>)</td>
              <td><code>exclusive</code> on parent dir</td>
              <td><strong>Deny (exit 2)</strong></td>
              <td><code>paths_overlap()</code> catches directory-level contention</td>
            </tr>
            <tr>
              <td>Any expired lease</td>
              <td><code>now &gt; expires_at</code></td>
              <td><strong>Evict &amp; Grant</strong></td>
              <td>Automatic TTL recovery when a worker process crashes</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2>3. The Hidden Failure Mode: Deadlock &amp; Crashed Workers</h2>
      <p>What happens if Worker A acquires an exclusive lock on <code>src/api/routes.py</code> and hits an OOM kill or network timeout before releasing it? Without Time-To-Live (TTL) leases, the entire swarm stalls permanently waiting on a dead PID.</p>
      <p>Every <code>LeaseRecord</code> carries an explicit <code>expires_at</code> epoch timestamp refreshed via heartbeat on <code>PostToolUse</code>. Before evaluating any lock conflict, the SQLite transaction purges expired rows atomically inside <code>BEGIN IMMEDIATE</code>, guaranteeing lock-free crash recovery without human intervention.</p>

      <h2>4. Production Hardening: Protecting Swarms From Budget &amp; Security Drift</h2>
      <p>Once 4 parallel workers can edit safely without colliding, two operational risks remain: 4x faster token burn if one worker loops, and 4x larger attack surface if an untrusted repo triggers prompt injection.</p>
      <ol>
        <li><strong>Per-Worker Cost Caps:</strong> Pair <code>claude-code-swarm</code> with <a href="https://github.com/Benni-OS/claude-code-finops" target="_blank" rel="noopener">claude-code-finops</a> so each <code>agent_id</code> enforces independent USD ceilings and identical-call loop detection.</li>
        <li><strong>Zero-Trust PreToolUse Rules:</strong> Drop in our <a href="https://bennie6.gumroad.com/l/monxqo" target="_blank" rel="noopener">Sovereign Policy &amp; Red-Team Pro Pack ($49)</a> across <code>.claude/settings.json</code> to block <code>.env</code> reads, <code>terraform destroy</code>, and pipe-to-shell payloads across every spawned worktree.</li>
        <li><strong>Hands-On Team Hardening:</strong> Running multi-agent pipelines in production? Book a 48h Architecture &amp; Security Audit ($149) at <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a> or test live invariants in the <a href="https://benni-master-os.bennialencar.workers.dev/" target="_blank" rel="noopener">Benni Master OS v10 Sandbox</a>.</li>
      </ol>
""",
        "faqs": [
            ("Why use SQLite3 WAL instead of OS advisory file locks (flock)?", "OS advisory locks are bound to local file descriptors and do not propagate cleanly across isolated git worktrees, hierarchical directory prefixes, or TTL crash recovery."),
            ("What happens when a worker receives exit code 2 on a lease conflict?", "Claude Code intercepts exit code 2 on PreToolUse, surfaces the current lease holder and TTL to the worker, and forces it to work on non-overlapping files or wait instead of corrupting state."),
            ("Can we deploy this across CI/CD and local teams together?", "Yes. Both claude-code-swarm and claude-code-finops run on pure Python 3.10+ stdlib with zero external services."),
        ],
    },
    {
        "devto_id": 5179257,
        "filename": "cut-claude-code-token-bills-80-percent-hybrid-ollama-routing.html",
        "title": "Cutting Claude Code Token Bills by 80% With Hybrid Local Ollama Routing and USD Circuit Breakers",
        "description": "Systems architecture for pairing AST context compaction and 80/20 Ollama-Cloud model routing with SQLite WAL USD circuit breakers and $0.00 counterfactual trace replay.",
        "keywords": "claude code router, claude code finops, ollama hybrid routing, ast compaction, llm cost engineering",
        "category": "FINOPS & INFERENCE ENGINEERING",
        "read_time": "13 min read",
        "date_display": "Dec 3, 2026",
        "date_iso": "2026-12-03T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_token-economy.jpg",
        "tags": ["claudecode", "finops", "ollama", "python"],
        "lead": "Sending every grep summary, test failure, and boilerplate edit to a frontier reasoning model destroys unit economics. Here is the exact two-stage architecture combining AST compaction, 80/20 local-cloud routing, and sub-millisecond USD circuit breakers.",
        "body": """
      <h2>Why Token Bills Explode in Real Coding Sessions</h2>
      <p>Look at the token distribution of a typical 40-turn autonomous coding session. Roughly 80% of turns are mechanical: parsing test tracebacks, renaming symbols, scaffolding unit tests, or summarizing directory layouts. Only 20% require frontier architectural reasoning.</p>
      <p>Because Claude Code maintains a growing message array, every unnecessary cloud turn re-pays input token costs on the entire prior conversation. Worse, a single stuck retry loop at <code>$15 / $75 per 1M tokens</code> (Opus tier) can burn <strong>$200 to $500 overnight</strong> before anyone wakes up.</p>

      <div class="mermaid">
flowchart TD
    REQ[Claude Code /v1/messages] --> COMP[AST Context Compactor]
    COMP --> CLS{Turn Complexity Classifier}
    CLS -->|80% Routine: Lint / Test / Grep| LOC[Local Ollama 8-16 GB GPU]
    CLS -->|20% Frontier: Spec / Multi-File Arch| CLD[Frontier Cloud + Prefix Cache]
    LOC --> POST[PostToolUse FinOps Hook]
    CLD --> POST
    POST --> DB[(SQLite3 WAL + SHA-256 Chain)]
    DB -->|80% Budget| WARN[Soft additionalContext Warning]
    DB -->|100% Budget or Loop| BLK[PreToolUse Exit Code 2 Hard Block]
      </div>

      <h2>1. Proactive Savings: AST Compaction &amp; 80/20 Hybrid Routing</h2>
      <p>In <strong><a href="https://github.com/Benni-OS/claude-code-router" target="_blank" rel="noopener">Benni-OS/claude-code-router</a></strong>, an Anthropic <code>/v1/messages</code>-compatible local proxy sits between the CLI and upstream providers:</p>
      <ol>
        <li><strong>AST Context Compaction:</strong> Instead of forwarding 1,500 lines of raw file context when only two function bodies changed, Python's <code>ast</code> module extracts signatures, docstrings, and target spans, shrinking prompt payloads cleanly without losing symbol resolution.</li>
        <li><strong>Prefix Cache Alignment:</strong> Static system prompts and tool schemas are pinned identically at the prefix boundary so cloud turns hit cached input pricing instead of cold token rates.</li>
        <li><strong>Local GPU Offload:</strong> Routine turns route to local quantized MoE or coding models on 8 to 16 GB consumer GPUs at <code>$0.00</code> marginal token cost.</li>
      </ol>

      <h2>2. Reactive Protection: SQLite3 WAL USD Caps &amp; Loop Detection</h2>
      <p>Routing lowers average cost, but it does not stop an infinite retry loop. That is why we built <strong><a href="https://github.com/Benni-OS/claude-code-finops" target="_blank" rel="noopener">Benni-OS/claude-code-finops</a></strong> as a hard runtime circuit breaker at <code>PreToolUse</code> and <code>PostToolUse</code>:</p>

      <pre><code class="language-python">def check_pretooluse(self, session_id: str, tool_name: str, tool_input: dict[str, Any], agent_id: str = "main") -> GateResult:
    events = self._read_events(session_id)
    spent = sum(float(e["cost_usd"]) for e in events)
    if spent >= self.budget_cap_usd:
        return GateResult(
            allowed=False, warning=None,
            reason=f"Budget cap reached (${spent:.4f} >= ${self.budget_cap_usd:.2f}).",
            spent_usd=spent, cap_usd=self.budget_cap_usd, consecutive_repeats=0,
        )
    sig = hashlib.sha256(json.dumps({"t": tool_name, "i": tool_input}, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    repeats = 0
    for ev in reversed(events):
        if ev["agent_id"] == agent_id and ev["call_sig"] == sig:
            repeats += 1
        else:
            break
    if repeats >= self.max_repeats:
        return GateResult(allowed=False, warning=None, reason=f"Runaway loop detected ({repeats} repeats).", ...)</code></pre>

      <h2>3. $0.00 Counterfactual Replay for CFO &amp; Staff Audits</h2>
      <p>Every recorded tool call is SHA-256 hash-chained (<code>GENESIS</code> -> <code>receipt_sha256</code>) inside <code>.claude/finops/finops.db</code>. Teams can run <code>claude-finops replay --cap-usd 1.50</code> completely offline to measure exact dollar savings under tighter thresholds, or export CFO-ready spreadsheets via <code>claude-finops export --out report.csv</code>.</p>

      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Control Mechanism</th>
              <th>Failure Mode Stopped</th>
              <th>Runtime Overhead</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><code>80/20 Hybrid Router</code></td>
              <td>Paying frontier rates for routine grep/test turns</td>
              <td>Local proxy (&lt; 2 ms routing decision)</td>
            </tr>
            <tr>
              <td><code>80% Soft Warn (additionalContext)</code></td>
              <td>Agent unaware it is approaching budget ceiling</td>
              <td>&lt; 0.5 ms SQLite WAL read</td>
            </tr>
            <tr>
              <td><code>100% Hard Block (exit 2)</code></td>
              <td>Overnight $500+ API bill spikes</td>
              <td>Zero LLM tokens</td>
            </tr>
            <tr>
              <td><code>Per-Agent Loop Breaker</code></td>
              <td>Infinite identical fix-fail retry spirals</td>
              <td>SHA-256 signature compare</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2>Deploy This Stack in Production</h2>
      <p>Both <code>claude-code-router</code> and <code>claude-code-finops</code> are 100% MIT open source. If you want pre-built enterprise security rules alongside FinOps caps, grab the <a href="https://bennie6.gumroad.com/l/monxqo" target="_blank" rel="noopener">Sovereign Policy &amp; Red-Team Pro Pack ($49)</a>, book a 48h Security &amp; FinOps Audit ($149) at <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a>, or test live invariants in the <a href="https://benni-master-os.bennialencar.workers.dev/" target="_blank" rel="noopener">Benni Master OS v10 Sandbox</a>.</p>
""",
        "faqs": [
            ("Why separate soft warnings at 80% from hard blocks at 100%?", "At 80%, injecting additionalContext lets the agent wrap up its current edit cleanly and summarize state instead of crashing mid-refactor. At 100%, exit code 2 guarantees hard spend protection."),
            ("Does claude-code-finops track subagents separately?", "Yes. Loop detection is isolated per agent_id while cumulative USD spend rolls up cleanly to the session ledger."),
        ],
    },
    {
        "devto_id": 5179262,
        "filename": "hardware-robotics-defense-teams-benni-master-os-v10-domain-packs.html",
        "title": "Why Hardware, Robotics, and Aerospace Teams Cannot Ship With Raw LLMs (Inside Benni Master OS v10 Domain Packs)",
        "description": "Engineering architecture of Benni Master OS v10 Reality Lock: 8 deterministic verification packs across Software, Silicon RTL, Mechanical Metrology, and LEO Orbital Mechanics with SHA-256 receipts.",
        "keywords": "benni master os v10, reality lock, silicon rtl verification, mechanical metrology, orbital mechanics, deterministic ai",
        "category": "REALITY LOCK & DOMAIN KERNELS",
        "read_time": "15 min read",
        "date_display": "Dec 3, 2026",
        "date_iso": "2026-12-03T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_kernel-manifesto.jpg",
        "tags": ["ai", "hardware", "robotics", "architecture"],
        "lead": "Probabilistic language models optimize next-token likelihood, not silicon timing closure, von Mises yield margins, or orbital perigee clearance. Inside the deterministic solver architecture behind Benni Master OS v10.",
        "body": """
      <h2>The Fundamental Mismatch Between Token Likelihood and Physical Reality</h2>
      <p>In consumer web apps, a hallucinated CSS property fails visibly and cheaply. In semiconductor design, mechanical robotics, or aerospace mission planning, a confident model that mixes <code>mm</code> with <code>m</code>, ignores setup/hold timing slack, or under-calculates orbital delta-v produces silent defects that invalidate weeks of physical fabrication.</p>
      <p>Prompting an LLM to "double-check your physics" does not fix this. A second probabilistic pass still lacks a deterministic solver. <strong>Benni Master OS v10</strong> enforces a strict architectural boundary called <strong>Reality Lock</strong>: probabilistic models propose artifacts; deterministic domain packs admit or reject them with cryptographic SHA-256 receipts.</p>

      <div class="mermaid">
flowchart LR
    LLM[LLM / Agent Proposal] --> RL[Reality Lock Admission Gate]
    RL --> SW[Software &amp; POD-9 Cyber]
    RL --> SI[Silicon &amp; RTL Timing]
    RL --> ME[Mechanical Metrology]
    RL --> AE[Aerospace LEO Mechanics]
    SW &amp; SI &amp; ME &amp; AE --> PASS{blocking_failures == 0?}
    PASS -->|No| REJ[Reject + Structured Counterexample]
    PASS -->|Yes| REC[Emit sha256: Artifact Digest]
      </div>

      <h2>Inside the 8 Canonical Verification Packs</h2>
      <p>The runtime registry (<code>list_domain_packs()</code>, verified across <strong>494 automated tests</strong> and <strong>38 canonical skills</strong>) exposes eight isolated verification packs: <code>software</code>, <code>data</code>, <code>cyber</code>, <code>hardware</code>, <code>mechanical</code>, <code>aerospace</code>, <code>sovereign_defense</code>, and <code>visual_spatial</code>.</p>

      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Domain Pack</th>
              <th>Deterministic Invariants Verified</th>
              <th>Silent Failure Prevented</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><code>hardware</code> (Silicon &amp; RTL)</td>
              <td>Thermal <code>Tj</code> ceilings, setup/hold timing slack, Verilator lint</td>
              <td>Timing closure violations and thermal runaway</td>
            </tr>
            <tr>
              <td><code>mechanical</code> (Metrology)</td>
              <td>SI dimensional consistency, axial stress vs. <code>yield_strength</code>, <code>min_fos</code></td>
              <td>Unit conversion bugs (kN/mm2 vs. MPa) and under-design</td>
            </tr>
            <tr>
              <td><code>aerospace</code> (LEO Mechanics)</td>
              <td>Keplerian perigee clearance (&gt; 160 km), Tsiolkovsky delta-v budgets</td>
              <td>Sub-orbital decay trajectories and propellant shortfalls</td>
            </tr>
            <tr>
              <td><code>data</code> &amp; <code>cyber</code> (POD-9)</td>
              <td>Primary-key uniqueness, SQL assertions, 9-layer security probes (SG-0 to SG-C)</td>
              <td>Duplicate keys, schema drift, and secret exfiltration</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2>Real Code: How Reality Lock Rejects Unit &amp; Structural Hallucinations</h2>
      <p>Below is an exact test pattern from <code>tests/test_domain_packs.py</code> demonstrating how <code>verify_domain("mechanical", ...)</code> catches incompatible dimensional checks (<code>mm</code> vs. <code>kg</code>) and structural safety factor violations before an artifact is admitted:</p>

      <pre><code class="language-python">from benni_os_runtime.domains import verify_domain

# Rejected deterministically: incompatible units (mm vs kg) and insufficient Factor of Safety
bad = verify_domain("mechanical", {{
    "dimensional_checks": [{{"name": "bad_dim", "unit_a": "mm", "unit_b": "kg"}}],
    "structural": {{
        "axial_force": 100.0, "force_unit": "kN",
        "area": 100.0, "area_unit": "mm2",
        "yield_strength": 250.0, "strength_unit": "MPa",
        "min_fos": 1.5,
    }},
}})
assert bad.passed is False
assert bad.blocking_failures >= 1
assert bad.artifact_digest.startswith("sha256:")</code></pre>

      <p>Across 16 curated critical failure-injection benchmarks (comparing Benni Master OS v10 against unverified raw LLMs and prompt-only self-critique), Reality Lock achieves <strong>100.0% deterministic defect interception</strong> with zero LLM-as-a-Judge token overhead.</p>

      <h2>Test Live Invariants &amp; Engage for B2B Pilots</h2>
      <p>You can inspect all 8 domains, inject live hallucinations, and verify real Web Crypto SHA-256 receipts directly in your browser at <a href="https://benni-master-os.bennialencar.workers.dev/" target="_blank" rel="noopener">https://benni-master-os.bennialencar.workers.dev/</a>.</p>
      <p>For engineering teams needing custom private Domain Packs (wrapping internal C++, Python, Spice, or Verilator solvers) or CI/CD Reality Lock deployment, explore our architecture portfolio at <a href="https://benni-os.net/portfolio/" target="_blank" rel="noopener">https://benni-os.net/portfolio/</a> or email <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a>.</p>
""",
        "faqs": [
            ("Does Reality Lock replace physical hardware testing?", "No. Passing analytical and solver invariants prevents obvious mathematical, unit, and boundary defects before fabrication, but never substitutes for physical bench testing or mandatory human sign-off."),
            ("How are custom Domain Packs licensed for enterprise teams?", "Teams can test the 8 standard packs in the live Sandbox at https://benni-master-os.bennialencar.workers.dev/ and engage via bennialencar@benni-os.net for B2B pilots wrapping proprietary internal solvers."),
        ],
    },
]


def _ctx() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


def main() -> int:
    template = base.TEMPLATE_PATH.read_text(encoding="utf-8")
    api_key = os.getenv("DEV_TO_API_KEY", "").strip()
    if not api_key:
        print("DEV_TO_API_KEY missing", file=sys.stderr)
        return 1

    for idx, art in enumerate(UPGRADES, 1):
        out_path = BLOG_EN_DIR / art["filename"]
        out_path.write_text(base.build_html(template, art), encoding="utf-8")
        print(f"[{idx}/3] Wrote upgraded HTML: {out_path.name}")

        payload = syndicator.extract_article_payload(art["filename"], art["tags"])
        body_json = json.dumps({"article": payload["article"]}).encode("utf-8")
        req = urllib.request.Request(
            f"https://dev.to/api/articles/{art['devto_id']}",
            data=body_json,
            headers={
                "api-key": api_key,
                "Content-Type": "application/json",
                "User-Agent": "BenniOS-Upgrade/1.0",
            },
            method="PUT",
        )
        with urllib.request.urlopen(req, context=_ctx(), timeout=30) as resp:
            res = json.loads(resp.read().decode("utf-8"))
            print(f"[{idx}/3] UPDATED DEV.to id={art['devto_id']} -> {res.get('url')}")
        if idx < len(UPGRADES):
            time.sleep(2)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
