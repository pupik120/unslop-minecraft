#!/usr/bin/env python3
"""
unslop-minecraft — Automated Minecraft UI Slop Auditor (Zero Dependencies)

Scans HTML, CSS, JS, JSX, TSX, Vue, Svelte, or Bedrock JSON UI files for
documented LLM "AI Slop" flaws (SLOP-01 through SLOP-24) and computes a
Minecraft Craft Score (0-100).

Usage:
    python scripts/audit_mc_ui.py path/to/file.html [more_files...]
    python scripts/audit_mc_ui.py --json path/to/file.html
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List


@dataclass
class Finding:
    file: str
    line: int
    rule: str
    severity: str  # "ERROR" or "WARN"
    message: str
    snippet: str
    fix: str


EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F6FF"
    "\U0001F900-\U0001FAFF"
    "\U00002600-\U000027BF"
    "]"
)

ZERO_LENGTH_RE = re.compile(r"^(?:0+(?:\.0+)?(?:px|em|rem|%|vh|vw)?)$", re.IGNORECASE)
LENGTH_TOKEN_RE = re.compile(r"^-?(?:\d+(?:\.\d+)?|\.\d+)(?:px|em|rem|%|vh|vw)?$", re.IGNORECASE)


def split_top_level_commas(value: str) -> List[str]:
    parts: List[str] = []
    depth = 0
    buf: List[str] = []
    for ch in value:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        if ch == "," and depth == 0:
            parts.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if buf:
        parts.append("".join(buf).strip())
    return [p for p in parts if p]


def extract_shadow_blur_nonzero(shadow_val: str) -> bool:
    """Return True if any comma-separated CSS shadow layer has a non-zero blur radius."""
    cleaned = shadow_val.strip().rstrip(";")
    if cleaned.lower() in ("none", "inherit", "initial", "unset"):
        return False
    for layer in split_top_level_commas(cleaned):
        # Strip functional expressions like calc(...) or rgba(...) into placeholder tokens
        masked = re.sub(r"calc\([^)]*\)", "0px", layer, flags=re.IGNORECASE)
        masked = re.sub(r"(?:rgba?|hsla?)\([^)]*\)", "", masked, flags=re.IGNORECASE)
        masked = re.sub(r"var\([^)]*\)", "2px", masked, flags=re.IGNORECASE)
        tokens = masked.split()
        lengths: List[str] = []
        for tok in tokens:
            if tok.lower() in ("inset", "!important"):
                continue
            if tok.startswith("#"):
                continue
            if LENGTH_TOKEN_RE.match(tok):
                lengths.append(tok)
        # In CSS box-shadow & text-shadow: [offset-x, offset-y, blur-radius, spread?]
        if len(lengths) >= 3:
            blur_tok = lengths[2]
            if not ZERO_LENGTH_RE.match(blur_tok):
                return True
    return False


def line_number_at(content: str, index: int) -> int:
    return content.count("\n", 0, index) + 1


def line_snippet(lines: List[str], lineno: int) -> str:
    if 1 <= lineno <= len(lines):
        return lines[lineno - 1].strip()[:120]
    return ""


def strip_css_comments(text: str) -> str:
    # Preserve line numbers by replacing comment chars (except newlines) with spaces
    def repl(m: re.Match[str]) -> str:
        return "".join("\n" if c == "\n" else " " for c in m.group(0))
    return re.sub(r"/\*[\s\S]*?\*/", repl, text)


def audit_file(path: Path) -> List[Finding]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    lines = raw.splitlines()
    findings: List[Finding] = []
    rel = str(path)

    # Keep line alignment while masking comments for certain checks
    no_css_comments = strip_css_comments(raw)

    def add(lineno: int, rule: str, severity: str, message: str, fix: str) -> None:
        findings.append(
            Finding(
                file=rel,
                line=lineno,
                rule=rule,
                severity=severity,
                message=message,
                snippet=line_snippet(lines, lineno),
                fix=fix,
            )
        )

    # SLOP-01: Glassmorphism / backdrop-filter blur
    for m in re.finditer(r"backdrop-filter\s*:\s*[^;]*blur\(|backdrop-blur", no_css_comments, re.IGNORECASE):
        add(
            line_number_at(raw, m.start()),
            "SLOP-01",
            "ERROR",
            "Glassmorphism / backdrop-filter blur detected.",
            "Remove backdrop-filter; use solid Ore UI panels (#313233) or crisp unblurred rgba(0,0,0,0.5) HUD strips.",
        )

    # SLOP-02: Smooth rounded corners / pill shapes
    for m in re.finditer(r"border-radius\s*:\s*([^;}\n]+)", no_css_comments, re.IGNORECASE):
        val = m.group(1).strip()
        tokens = [t for t in val.split() if t != "!important"]
        if any(not ZERO_LENGTH_RE.match(t) for t in tokens):
            add(
                line_number_at(raw, m.start()),
                "SLOP-02",
                "ERROR",
                f"Non-zero border-radius ('{val}') breaks Minecraft pixel geometry.",
                "Set border-radius: 0 or use stepped pixel-notched corners via clip-path.",
            )
    for m in re.finditer(r"\brounded-(?:sm|md|lg|xl|2xl|3xl|full)\b", raw):
        add(
            line_number_at(raw, m.start()),
            "SLOP-02",
            "ERROR",
            f"Tailwind rounded utility '{m.group(0)}' detected.",
            "Replace with rounded-none and hard pixel bevel borders.",
        )

    # SLOP-03: Blurry Gaussian box-shadow / neon glow
    for m in re.finditer(r"box-shadow\s*:\s*([^;}\n]+)", no_css_comments, re.IGNORECASE):
        val = m.group(1).strip()
        if extract_shadow_blur_nonzero(val):
            add(
                line_number_at(raw, m.start()),
                "SLOP-03",
                "ERROR",
                "Blurred Gaussian box-shadow detected (blur radius > 0).",
                "Use 0-blur hard pixel bevels/extrusions only (e.g., inset 0 -4px 0 #1D4D13).",
            )
    for m in re.finditer(r"drop-shadow\([^)]*\)", no_css_comments, re.IGNORECASE):
        inner = m.group(0)[len("drop-shadow("):-1]
        if extract_shadow_blur_nonzero(inner):
            add(
                line_number_at(raw, m.start()),
                "SLOP-03",
                "ERROR",
                "Blurred CSS drop-shadow() filter detected.",
                "Use 0-blur pixel offset shadow or hard SVG pixel outlines.",
            )

    # SLOP-04: SaaS Tailwind dark-slate & gradient-clipped rainbow text
    for m in re.finditer(r"(?:#0f172a|#1e293b|#0b0f19|\bbg-slate-(?:800|900|950)\b)", no_css_comments, re.IGNORECASE):
        add(
            line_number_at(raw, m.start()),
            "SLOP-04",
            "ERROR",
            f"Generic SaaS dark-slate color '{m.group(0)}' detected.",
            "Use authentic Mojang Ore UI neutral stone/deepslate (#1E1E1F, #262627, #313233, #48494A).",
        )
    for m in re.finditer(r"(?:-webkit-)?background-clip\s*:\s*text|\bbg-clip-text\b", no_css_comments, re.IGNORECASE):
        add(
            line_number_at(raw, m.start()),
            "SLOP-04",
            "ERROR",
            "Gradient-clipped text (background-clip: text) detected.",
            "Use solid Mojang text colors (#FFFFFF, #FFFF55, #404040) with hard quarter-brightness pixel shadows.",
        )

    # SLOP-05: Smooth CSS gradients on blocks/buttons/cards
    for m in re.finditer(r"\b(?:linear|radial|conic)-gradient\s*\(", no_css_comments, re.IGNORECASE):
        lineno = line_number_at(raw, m.start())
        ctx_start = max(0, lineno - 2)
        ctx_end = min(len(lines), lineno + 2)
        context_block = "\n".join(lines[ctx_start:ctx_end])
        # Allow explicitly annotated vanilla tooltip border or modal scrim
        if (
            "mc-allow: tooltip-border" in context_block
            or "mc-allow: modal-scrim" in context_block
            or "mc-allow: pixel-stripe" in context_block
            or ("80, 0, 255" in context_block and "40, 0, 127" in context_block)
        ):
            continue
        add(
            line_number_at(raw, m.start()),
            "SLOP-05",
            "ERROR",
            "Smooth CSS gradient detected on UI surface.",
            "Replace with flat Mojang pixel fills + hard bevels, or a crisp pixel-art texture.",
        )

    # SLOP-07: Missing master pixel unit & curved SVG shapes in pixel icons
    is_markup_or_style = path.suffix.lower() in (".html", ".htm", ".css", ".jsx", ".tsx", ".vue", ".svelte")
    if is_markup_or_style and ("<style" in raw.lower() or path.suffix.lower() == ".css"):
        if not re.search(r"--(?:mc-)?px\s*:", no_css_comments):
            add(
                1,
                "SLOP-07",
                "WARN",
                "No Master Pixel Unit (--px) custom property defined.",
                "Declare :root { --px: 2px; } and derive borders, bevels, and sprite sizes as integer multiples of --px.",
            )

    for m in re.finditer(r"<svg\b[^>]*>", raw, re.IGNORECASE):
        tag = m.group(0)
        if "crispEdges" not in tag:
            add(
                line_number_at(raw, m.start()),
                "SLOP-07",
                "WARN",
                "<svg> missing shape-rendering=\"crispEdges\" (risk of anti-aliased pixel blur).",
                "Add shape-rendering=\"crispEdges\" to all pixel-art SVGs.",
            )
    for m in re.finditer(r"<(?:circle|ellipse)\b", raw, re.IGNORECASE):
        add(
            line_number_at(raw, m.start()),
            "SLOP-10",
            "ERROR",
            f"Smooth circular SVG primitive '{m.group(0)}' detected.",
            "Replace with integer-grid <rect> pixel clusters inside a crispEdges SVG.",
        )
    for m in re.finditer(r"<path\b[^>]*\bd\s*=\s*[\"'][^\"']*[CcQqSsTtAa][^\"']*[\"']", raw):
        add(
            line_number_at(raw, m.start()),
            "SLOP-10",
            "ERROR",
            "Curved vector SVG <path> detected inside Minecraft UI.",
            "Craft icons and items using pure integer <rect> pixel matrices.",
        )

    # SLOP-09: Unicode Emoji Spam
    # Strip <script> blocks? No — JS strings that render emojis into DOM are ALSO slop!
    for idx, line in enumerate(lines, start=1):
        # Skip HTML/JS pure comment lines
        stripped = line.strip()
        if stripped.startswith("//") or stripped.startswith("<!--"):
            continue
        em = EMOJI_RE.search(line)
        if em:
            add(
                idx,
                "SLOP-09",
                "ERROR",
                f"Unicode emoji '{em.group(0)}' found in UI chrome/data.",
                "Remove all Unicode emojis; replace with crisp 16x16 or 9x9 pixel-art SVGs.",
            )

    # SLOP-10: Smooth vector icon libraries
    for m in re.finditer(r"\b(?:lucide-react|lucide|heroicons|font-awesome|fontawesome|feather-icons)\b", raw, re.IGNORECASE):
        add(
            line_number_at(raw, m.start()),
            "SLOP-10",
            "ERROR",
            f"Smooth vector icon library reference '{m.group(0)}' detected.",
            "Use custom integer-grid pixel SVGs instead of thin anti-aliased vector icon packs.",
        )

    # SLOP-13: Press Start 2P abuse
    for m in re.finditer(r"Press\s+Start\s+2P|Press\+Start\+2P", raw, re.IGNORECASE):
        add(
            line_number_at(raw, m.start()),
            "SLOP-13",
            "ERROR",
            "'Press Start 2P' 80s arcade font detected.",
            "Use Minecraft-proportioned pixel fonts (Pixelify Sans, Silkscreen, Minecraftia, Monocraft) + Noto Sans/JetBrains Mono.",
        )

    # SLOP-14: Blurred text-shadow
    for m in re.finditer(r"text-shadow\s*:\s*([^;}\n]+)", no_css_comments, re.IGNORECASE):
        val = m.group(1).strip()
        if extract_shadow_blur_nonzero(val):
            add(
                line_number_at(raw, m.start()),
                "SLOP-14",
                "ERROR",
                f"Blurred text-shadow ('{val}') detected.",
                "Use hard 0-blur pixel offset shadow: text-shadow: var(--px) var(--px) 0 <quarter-brightness-hex>.",
            )

    # SLOP-15: AI Marketing / Gamer Cringe Copy & Fake SaaS Trends
    hype_patterns = [
        r"\bnext-gen\b",
        r"\belevate your\b",
        r"\bunleash\b",
        r"\bblazing[- ]fast\b",
        r"\bcraftverse\b",
        r"\bblockforge\b",
        r"\bquantum redstone\b",
        r"\bvoxel hub\b",
        r"\b99\.99%\s*uptime\b",
        r"\bfrom last week\b",
        r"\bfrom yesterday\b",
        r"\+\d+(?:\.\d+)?%\s*(?:↑|up|vs|from)",
    ]
    for pat in hype_patterns:
        for m in re.finditer(pat, raw, re.IGNORECASE):
            add(
                line_number_at(raw, m.start()),
                "SLOP-15",
                "ERROR",
                f"AI marketing / SaaS cliché copy '{m.group(0)}' detected.",
                "Use terse, grounded Mojang terminology (TPS, mspt, Survival, Hard, Chunks, Seed, Save World).",
            )

    # SLOP-20: Hover-lift, hover-scale, and syrupy transitions
    for m in re.finditer(r"translateY\s*\(\s*-\d", no_css_comments, re.IGNORECASE):
        lineno = line_number_at(raw, m.start())
        ctx = "\n".join(lines[max(0, lineno - 2):min(len(lines), lineno + 1)])
        if "mc-allow: layout-offset" in ctx or "translateY(-50%)" in ctx:
            continue
        add(
            lineno,
            "SLOP-20",
            "ERROR",
            "Upward hover-lift translateY(-...) detected.",
            "Minecraft buttons NEVER float upward; Ore UI buttons depress DOWNWARD on :active.",
        )
    for m in re.finditer(r"\bscale\s*\(\s*1\.0\d|\bhover:scale-10\d|\bhover:-translate-y-", no_css_comments, re.IGNORECASE):
        add(
            line_number_at(raw, m.start()),
            "SLOP-20",
            "ERROR",
            f"SaaS hover zoom/lift '{m.group(0)}' detected.",
            "Remove elastic zoom/float; use crisp instant hover borders or push-down press states.",
        )
    for m in re.finditer(r"transition\s*:\s*[^;}\n]*(?:0\.[2-9]\d*s|[2-9]\d\dms|[1-9]s)\b", no_css_comments, re.IGNORECASE):
        add(
            line_number_at(raw, m.start()),
            "SLOP-20",
            "WARN",
            "Slow syrupy CSS transition (>150ms) detected.",
            "Keep Minecraft UI interactions instantaneous (none) or crisp <= 60ms stepped.",
        )

    return findings


def compute_score(findings: List[Finding]) -> int:
    score = 100
    for f in findings:
        score -= 8 if f.severity == "ERROR" else 3
    return max(0, score)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit Minecraft UI files for AI-slop design flaws (SLOP-01..SLOP-24)."
    )
    parser.add_argument("files", nargs="+", help="Files to audit")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args()

    all_findings: List[Finding] = []
    for raw_path in args.files:
        p = Path(raw_path)
        if not p.exists():
            print(f"Error: file not found: {p}", file=sys.stderr)
            return 2
        all_findings.extend(audit_file(p))

    errors = [f for f in all_findings if f.severity == "ERROR"]
    warns = [f for f in all_findings if f.severity == "WARN"]
    score = compute_score(all_findings)

    if args.json:
        payload = {
            "score": score,
            "errors": len(errors),
            "warnings": len(warns),
            "passed": len(errors) == 0,
            "findings": [asdict(f) for f in all_findings],
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print("=" * 72)
        print("  UNSLOP-MINECRAFT AUDIT REPORT")
        print("=" * 72)
        for f in all_findings:
            tag = "[ERROR]" if f.severity == "ERROR" else "[WARN] "
            print(f"  {tag} {f.rule}  {f.file}:{f.line}")
            print(f"          {f.message}")
            if f.snippet:
                print(f"          > {f.snippet}")
            print(f"          Fix: {f.fix}")
            print()
        print("-" * 72)
        status = "PASS (Authentic Minecraft Craft)" if len(errors) == 0 else "FAIL (AI Slop Detected)"
        print(f"  Result: {status}")
        print(f"  Score : {score}/100  |  Errors: {len(errors)}  |  Warnings: {len(warns)}")
        print("=" * 72)

    return 0 if len(errors) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
