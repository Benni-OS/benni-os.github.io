"""Generate and publish 3 Wave 5 Principal-grade engineering masterclasses to benni-os.net & DEV.to."""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish_commercial_trilogy as base  # noqa: E402
import sync_new_articles_to_devto as syndicator  # noqa: E402

BLOG_EN_DIR = Path(r"C:\Users\T-GAMER\Documents\Projects\benni-os.github.io\blog\en")

WAVE5_ARTICLES = [
    {
        "filename": "bitemporal-memory-graphs-surviving-claude-code-compact.html",
        "title": "Why Coding Agents Forget Architecture After /compact: Engineering Bi-Temporal Memory Graphs in SQLite",
        "description": "Inside Benni-OS BiTemporalMemory: separating valid_from/valid_until from recorded_at so architectural invariants survive /compact and /clear without silent context rot.",
        "keywords": "bitemporal memory, claude code compact, knowledge graphs sqlite, context rot, ai agent memory",
        "category": "MEMORY & STATE ARCHITECTURE",
        "read_time": "15 min read",
        "date_display": "Dec 7, 2026",
        "date_iso": "2026-12-07T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_control-plane.jpg",
        "tags": ["claudecode", "architecture", "sqlite", "python"],
        "lead": "Vector RAG retrieves semantically similar stale facts. Compaction summarizes away edge-case constraints. Here is how bi-temporal knowledge graphs separate valid time from transaction time so coding agents remember exact architectural invariants across /compact and /clear.",
        "body": """
      <h2>Why Summarization and Vector RAG Corrupt Long-Horizon Engineering</h2>
      <p>Two failure modes break autonomous coding sessions past turn 30:</p>
      <ol>
        <li><strong>Lossy Compaction Drift:</strong> When <code>/compact</code> compresses conversation history into a 1,500-token summary, subtle negative constraints ("never mutate table X without a WAL lock") are the first sentences dropped.</li>
        <li><strong>Flat Vector Memory Rot:</strong> If an architectural decision changed on Tuesday (<code>auth_mode = JWT</code> replaced <code>auth_mode = session_cookie</code>), cosine-similarity retrieval happily returns both facts with near-identical scores, causing the agent to mix incompatible implementations.</li>
      </ol>

      <div class="mermaid">
flowchart LR
    UP[UserPromptSubmit Hook] --> Q[Query BiTemporalMemory: valid_until IS NULL]
    Q --> INJ[Inject Active Invariants Into Context]
    INJ --> TURN[Agent Reasoning &amp; Edits]
    TURN --> SUP{Decision Superseded?}
    SUP -->|Yes| CLOSE[Set valid_until = now on Old Fact]
    CLOSE --> INS[Insert New Fact with valid_from = now]
    SUP -->|No| SEAL[Preserve Immutable Audit Trail]
      </div>

      <h2>1. Valid Time vs. Transaction Time in <code>MemoryFact</code></h2>
      <p>Instead of overwriting or deleting rows in SQLite, <strong><a href="https://github.com/Benni-OS/claude-code-sovereign" target="_blank" rel="noopener">Benni-OS/claude-code-sovereign</a></strong> and <strong><a href="https://github.com/Benni-OS/claude-code-memory" target="_blank" rel="noopener">claude-code-memory</a></strong> model every architectural constraint as an immutable bi-temporal fact:</p>

      <pre><code class="language-python">@dataclass(frozen=True)
class MemoryFact:
    \"\"\"Bi-temporal architectural fact with valid-time and transaction-time bounds.\"\"\"

    fact_id: str
    subject: str
    predicate: str
    obj: str
    valid_from: str
    valid_until: str | None
    recorded_at: str
    session_id: str
    confidence: float = 1.0
    tags: list[str] = field(default_factory=list)</code></pre>

      <p>Notice the structural power of pairing <code>valid_from</code> / <code>valid_until</code> with <code>recorded_at</code>:</p>
      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Query Pattern</th>
              <th>SQL Predicate</th>
              <th>Engineering Use Case</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Current Truth</td>
              <td><code>valid_until IS NULL</code></td>
              <td>Re-inject active invariants automatically on <code>UserPromptSubmit</code> after <code>/compact</code></td>
            </tr>
            <tr>
              <td>Point-in-Time Audit</td>
              <td><code>valid_from &lt;= T AND (valid_until IS NULL OR valid_until &gt; T)</code></td>
              <td>Reproduce why an agent made a specific decision during Tuesday's deploy</td>
            </tr>
            <tr>
              <td>Supersession History</td>
              <td><code>ORDER BY recorded_at ASC</code></td>
              <td>Audit every architectural pivot without losing deleted decisions</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2>2. Deterministic Re-Injection Across <code>/clear</code></h2>
      <p>Because <code>BiTemporalMemory</code> persists in SQLite WAL outside the LLM context window, running <code>/clear</code> resets token bloat back to zero while <code>UserPromptSubmit</code> deterministically re-injects only active (<code>valid_until IS NULL</code>) high-confidence architectural facts.</p>

      <h2>Explore the Kernel &amp; Share Your Compaction Failure Stories</h2>
      <p>Test deterministic state &amp; Reality Lock invariants live at <a href="https://kernel.benni-os.net/" target="_blank" rel="noopener">https://kernel.benni-os.net/</a>, grab our <a href="https://bennie6.gumroad.com/l/monxqo" target="_blank" rel="noopener">Sovereign Pro Pack ($49)</a> for instant <code>PreToolUse</code> protection, or reach out at <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a> for team hardening.</p>
      <p><strong>Question for readers:</strong> What is the most critical invariant you have lost right after a context compaction, and how are you persisting architectural state across long coding sessions?</p>
""",
        "faqs": [
            ("Why not just append rules to CLAUDE.md?", "Static CLAUDE.md files grow stale and mix superseded rules with active ones. Bi-temporal facts track exact valid_from/valid_until windows and re-inject only currently valid constraints."),
            ("Does bi-temporal memory require an external vector database?", "No. Structured subject-predicate-object triples in SQLite3 WAL execute in sub-millisecond time with zero embedding API cost."),
        ],
    },
    {
        "filename": "zero-drift-stop-hooks-ast-verification-reject-stubs.html",
        "title": "Zero-Drift Stop Hooks: Using Python AST & Conflict-Marker Gates to Reject Broken Edits Before Completion",
        "description": "How claude-code-sovereign DriftLock hooks into Claude Code Stop and SubagentStop events using Python ast.parse(), conflict-marker scanning, and .claude/spec.json contracts.",
        "keywords": "claude code stop hook, ast verification, reality lock, drift lock, autonomous coding agents",
        "category": "STOP HOOKS & REALITY LOCK",
        "read_time": "14 min read",
        "date_display": "Dec 7, 2026",
        "date_iso": "2026-12-07T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_kernel-manifesto.jpg",
        "tags": ["claudecode", "testing", "python", "architecture"],
        "lead": "Autonomous coding agents love declaring victory right after leaving an unclosed parenthesis, a merge conflict marker, or a TODO stub behind. Here is how to wire deterministic AST and spec verification directly into Stop and SubagentStop hooks.",
        "body": """
      <h2>Why PreToolUse Alone Cannot Guarantee Working Code</h2>
      <p>A security firewall at <code>PreToolUse</code> stops dangerous commands, but it does not stop an agent from wrapping up a multi-file refactor with a broken import, a half-written <code>Write</code> call, or unresolved Git markers (<code>&lt;&lt;&lt;&lt;&lt;&lt;&lt;</code>). If the agent emits its final summary and exits, your human engineer discovers the broken build ten minutes later.</p>

      <div class="mermaid">
sequenceDiagram
    participant AG as Claude Code Agent
    participant ST as Stop / SubagentStop Hook
    participant DL as DriftLock Engine
    AG->>ST: Attempt Turn Completion
    ST->>DL: Scan Modified Workspace Files
    DL->>DL: ast.parse() + Delimiter Balance + Conflict Markers
    alt Syntax Error or Spec Violation
        DL-->>ST: DriftCheckResult(passed=False)
        ST-->>AG: Block Stop (exit 2) + Exact Line Error
        AG->>AG: Self-Repair Broken File
    else Zero Defects
        DL-->>ST: DriftCheckResult(passed=True)
        ST-->>AG: Allow Completion
    end
      </div>

      <h2>1. Deterministic Verification in <code>DriftLock</code></h2>
      <p>Inside <strong><a href="https://github.com/Benni-OS/claude-code-sovereign" target="_blank" rel="noopener">Benni-OS/claude-code-sovereign</a></strong>, <code>drift_lock.py</code> runs deterministic syntax and spec checks before allowing turn completion:</p>

      <pre><code class="language-python">_CONFLICT_MARKER_RE = re.compile(r"^(&lt;{7}|={7}|&gt;{7})\\b", re.MULTILINE)

@dataclass(frozen=True)
class DriftCheckResult:
    passed: bool
    checked_files: list[str] = field(default_factory=list)
    syntax_errors: list[dict[str, Any]] = field(default_factory=list)
    spec_violations: list[str] = field(default_factory=list)
    summary: str = ""

class DriftLock:
    @staticmethod
    def verify_python_ast(file_path: Path) -> tuple[bool, str | None]:
        try:
            source = file_path.read_text(encoding="utf-8")
            ast.parse(source, filename=str(file_path))
            return True, None
        except SyntaxError as exc:
            return False, f"Line {exc.lineno}: {exc.msg}"</code></pre>

      <h2>2. Turning Exact Compiler Feedback Into Self-Repair</h2>
      <p>Notice why returning <code>f"Line {exc.lineno}: {exc.msg}"</code> matters: instead of a vague "fix your code" prompt, the <code>Stop</code> hook feeds the exact failing filename and AST line number back into the agent while its working memory is still warm. The agent fixes the concrete defect in one turn instead of leaving broken artifacts for human review.</p>

      <h2>Hardening Your CI/CD &amp; Agent Runtime</h2>
      <p>Pair <code>claude-code-sovereign</code> with our <a href="https://bennie6.gumroad.com/l/monxqo" target="_blank" rel="noopener">Sovereign Policy &amp; Red-Team Pro Pack ($49)</a>, test full multi-domain Reality Lock verification at <a href="https://kernel.benni-os.net/" target="_blank" rel="noopener">https://kernel.benni-os.net/</a>, or book a 48h team security audit ($149) via <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a>.</p>
      <p><strong>Question for readers:</strong> What checks do you currently run on <code>Stop</code> vs waiting for GitHub Actions CI after the agent finishes?</p>
""",
        "faqs": [
            ("How fast does DriftLock run on Stop?", "Python ast.parse(), regex conflict scanning, and delimiter balancing run in single-digit milliseconds locally on CPU."),
            ("Does it catch JavaScript/TypeScript errors too?", "Yes. DriftLock pairs Python AST verification with JS/TS delimiter balancing and merge-conflict marker scanning."),
        ],
    },
    {
        "filename": "deterministic-silicon-rtl-aerospace-solvers-benni-master-os.html",
        "title": "Inside Deterministic Silicon & Orbital Solvers: Verifying Verilog Non-Blocking Assignments, PCB ERC & LEO Perigee",
        "description": "Concrete implementation patterns from Benni Master OS v10 hardware and aerospace verification packs: catching VCC-GND shorts, blocking RTL race conditions, and sub-orbital decay.",
        "keywords": "silicon rtl verification, verilog blocking assignment, pcb erc check, leo orbital mechanics, benni master os",
        "category": "SILICON & ORBITAL SOLVERS",
        "read_time": "16 min read",
        "date_display": "Dec 7, 2026",
        "date_iso": "2026-12-07T00:00:00Z",
        "hero_img": "/blog/assets/flow_hero_control-plane.jpg",
        "tags": ["hardware", "aerospace", "ai", "architecture"],
        "lead": "An LLM generating Verilog will happily write a blocking assignment inside a clocked always block, creating deterministic simulation-to-synthesis race conditions. Here is how Benni Master OS v10 catches RTL, PCB, and orbital physics defects before anything ships.",
        "body": """
      <h2>Three Silent Defects That Standard Code Linters Never Catch</h2>
      <p>Standard software linters do not parse hardware timing semantics or orbital mechanics:</p>
      <ol>
        <li><strong>RTL Race Conditions (<code>HW-RTL-2</code>):</strong> Using blocking assignment (<code>q = d;</code>) instead of non-blocking assignment (<code>q &lt;= d;</code>) inside <code>always @(posedge clk)</code> introduces order-dependent race conditions in synthesized flip-flops.</li>
        <li><strong>PCB Electrical Rule Violations (<code>HW-ERC-1</code>):</strong> A generated netlist connecting <code>VCC</code> directly to <code>GND</code> or exceeding trace thermal current capacity destroys physical prototypes.</li>
        <li><strong>Sub-Orbital Decay &amp; Link Margin Shortfalls:</strong> Under-sizing semi-major axis vs. eccentricity drops orbital perigee below <code>160 km</code>, guaranteeing rapid atmospheric burn-up.</li>
      </ol>

      <div class="mermaid">
flowchart LR
    GEN[LLM Hardware / Mission Output] --> VER[Benni Master OS v10 verify_domain]
    VER --> HW[Hardware Pack: ERC + Thermal PCB + RTL]
    VER --> AE[Aerospace Pack: Keplerian Perigee + Tsiolkovsky Delta-V + RF Link]
    HW &amp; AE --> RES{All Invariants Passed?}
    RES -->|No| ERR[Emit Blocking Failures: HW-ERC-1 / HW-RTL-2]
    RES -->|Yes| HASH[Sealed sha256: Receipt]
      </div>

      <h2>Real Code: Hardware &amp; Aerospace Verification Gates</h2>
      <p>From <code>tests/test_domain_packs.py</code> in <strong>Benni Master OS v10</strong> (<a href="https://kernel.benni-os.net/" target="_blank" rel="noopener">kernel.benni-os.net</a>), here is how both packs reject invalid hardware and orbital specs deterministically:</p>

      <pre><code class="language-python">from benni_os_runtime.domains import verify_domain

# 1. Hardware Pack: catches PCB current overload, VCC-GND short (HW-ERC-1), and blocking RTL assignment (HW-RTL-2)
bad_hw = verify_domain("hardware", {
    "pcb": {"current_a": 10.0, "trace_width_mm": 0.1, "copper_oz": 1.0, "temp_rise_c": 10.0},
    "netlist": {"connections": [{"net_a": "VCC", "net_b": "GND"}]},
    "rtl_source": "module m(input clk, input d, output reg q); always @(posedge clk) begin q = d; end endmodule",
})
assert bad_hw.passed is False
assert any(c.id == "HW-ERC-1" and not c.passed for c in bad_hw.checks)
assert any(c.id == "HW-RTL-2" and not c.passed for c in bad_hw.checks)

# 2. Aerospace Pack: verifies Keplerian perigee &gt; 160 km, Tsiolkovsky propulsion &amp; RF link margin
good_leo = verify_domain("aerospace", {
    "orbit": {"semi_major_axis_km": 6878.0, "eccentricity": 0.001, "min_perigee_km": 160.0},
    "propulsion": {"isp_s": 310.0, "wet_mass_kg": 1500.0, "dry_mass_kg": 750.0, "required_dv_ms": 1800.0, "margin_fraction": 0.05},
    "rf_link": {"distance_km": 600.0, "freq_ghz": 2.2, "tx_power_dbm": 33.0, "tx_gain_dbi": 12.0, "rx_gain_dbi": 12.0, "losses_db": 2.0, "rx_sensitivity_dbm": -105.0, "min_margin_db": 3.0},
})
assert good_leo.passed is True</code></pre>

      <h2>Test Live Solvers in Your Browser</h2>
      <p>Try breaking the Silicon RTL, Mechanical Metrology, and Orbital packs yourself inside our interactive Sandbox at <a href="https://kernel.benni-os.net/" target="_blank" rel="noopener">https://kernel.benni-os.net/</a>, or contact <a href="mailto:bennialencar@benni-os.net">bennialencar@benni-os.net</a> to license custom private Domain Packs for your engineering organization.</p>
      <p><strong>Question for readers:</strong> If you use AI tools around Verilog, Spice, CAD, or physics simulations, what deterministic checks sit between the LLM and your hardware tape-out or build?</p>
""",
        "faqs": [
            ("Can Benni Master OS v10 wrap external tools like Verilator or custom C++ solvers?", "Yes. Custom Domain Packs connect external deterministic tools behind the same verify_domain() interface and SHA-256 receipt pipeline."),
            ("Where can we run these checks interactively?", "Open the live Sandbox at https://kernel.benni-os.net/ to test all 8 domain packs directly in your browser."),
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

    for idx, art in enumerate(WAVE5_ARTICLES, 1):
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
