#!/usr/bin/env python3
"""Generate 6 clickable Tactical HUD / Character Select SVG module cards (dark & light)."""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

# 500x230 renders ~1:1 in a 2-column GitHub table (~440px per card) for max legibility.
W, H = 500, 230

THEMES = {
    "dark": {
        "bg": "#090b10",
        "panel": "#0f131c",
        "well": "#0b0e15",
        "border": "#2a3448",
        "ink": "#f4f7fc",
        "ink2": "#acb8cc",
        "ink3": "#728098",
        "cyan": "#38c4ff",
        "green": "#28e68e",
        "gold": "#f8ba30",
        "pink": "#f46098",
        "purple": "#ac88ff",
        "cyan_bg": "#102638",
        "green_bg": "#0e2c22",
        "gold_bg": "#2e230e",
        "pink_bg": "#2e1222",
        "purple_bg": "#201836",
    },
    "light": {
        "bg": "#f6f7fa",
        "panel": "#ffffff",
        "well": "#f2f4f9",
        "border": "#c4ccda",
        "ink": "#0e121a",
        "ink2": "#3c4656",
        "ink3": "#606c7e",
        "cyan": "#0276c4",
        "green": "#0c8e54",
        "gold": "#b86e06",
        "pink": "#c42a66",
        "purple": "#723cd6",
        "cyan_bg": "#def0fc",
        "green_bg": "#daf5e8",
        "gold_bg": "#fceec8",
        "pink_bg": "#fce2ec",
        "purple_bg": "#ede7fc",
    },
}


def chamfer_points(x0: int, y0: int, x1: int, y1: int, ch: int = 10) -> str:
    pts = [
        (x0 + ch, y0), (x1 - ch, y0),
        (x1, y0 + ch), (x1, y1 - ch),
        (x1 - ch, y1), (x0 + ch, y1),
        (x0, y1 - ch), (x0, y0 + ch),
    ]
    return " ".join(f"{x},{y}" for x, y in pts)


def seg_bar(x0: int, y0: int, ratio: float, color: str, empty: str, n: int = 24) -> str:
    filled = int(round(n * ratio))
    rects = []
    for i in range(n):
        c = color if i < filled else empty
        rects.append(f'<rect x="{x0 + i * 11}" y="{y0}" width="8" height="7" rx="1" fill="{c}"/>')
    return "\n  ".join(rects)


CARDS = [
    {
        "file": "card-01-medanonymize",
        "slot": "MODULE 01 // CLINICAL NLP",
        "repo": "medanonymize",
        "lang": "PYTHON · OCR",
        "accent": "green",
        "ratio": 0.98,
        "metric": "98.5% recall · 63.6 ms CPU",
        "sub": "AP-HP eds-pseudo held-out (vs Presidio 70.4%)",
        "build": "100% offline · 20 entities · clinical context guards",
        "limit": "Limit: handwriting / >45 deg skew; synthetic tagger",
        "badge": "0 SOCKETS",
    },
    {
        "file": "card-02-slacheck",
        "slot": "MODULE 02 // FORMAL VERIFICATION",
        "repo": "slacheck",
        "lang": "RUST · PYTHON",
        "accent": "cyan",
        "ratio": 0.95,
        "metric": "108/108 infeasible caught · 0 FP",
        "sub": "ISSRE 2026 industry session · 141 ms / 200 svcs",
        "build": "Exact BDD availability bounds + min-cost repair",
        "limit": "Limit: correlated failures need shared-node graph",
        "badge": "EXACT BDD",
    },
    {
        "file": "card-03-sklearn2c",
        "slot": "MODULE 03 // EMBEDDED COMPILER",
        "repo": "sklearn2c",
        "lang": "C99 · PYTHON",
        "accent": "cyan",
        "ratio": 0.98,
        "metric": "0 / 283,523 mismatches vs predict()",
        "sub": "3.3 KB Flash · 32 B RAM · zero malloc / zero FPU",
        "build": "Bit-exact IEEE-754 int32 compares · Cortex-M0+",
        "limit": "Limit: float64 splits cast to float32 on 1-ULP ties",
        "badge": "0 MISMATCH",
    },
    {
        "file": "card-04-matrix_simple",
        "slot": "MODULE 04 // SYSTEMS & HPC",
        "repo": "matrix_simple",
        "lang": "C99 · AVX2",
        "accent": "pink",
        "ratio": 0.88,
        "metric": "3.47 ms 512x512 GEMM (77.4 GFLOP/s)",
        "sub": "125x over naive C · 11.4x over -O3 · ~70% OpenBLAS",
        "build": "4x4 AVX2 FMA micro-kernel · L1/L2/L3 cache tiling",
        "limit": "Limit: single-threaded CPU; no GPU or batch GEMM",
        "badge": "125x SPEED",
    },
    {
        "file": "card-05-marktrace",
        "slot": "MODULE 05 // AI SECURITY",
        "repo": "marktrace",
        "lang": "PYTORCH · HPC",
        "accent": "gold",
        "ratio": 0.99,
        "metric": "1st / 44 · 0.8328 hidden test",
        "sub": "European AI Championship 2026 (watermark seg.)",
        "build": "3-model multi-scale ensemble · 16 GPUs (JURECA)",
        "limit": "Limit: trained on SynthID-style masks only",
        "badge": "1ST / 44",
    },
    {
        "file": "card-06-condorium",
        "slot": "MODULE 06 // LLM EVALUATION",
        "repo": "condorium",
        "lang": "PYTHON · SQLITE",
        "accent": "purple",
        "ratio": 0.91,
        "metric": "79% vs 63% ChatEval · 0% order flip",
        "sub": "2,703 tokens / decision · 42% lower cost vs ChatEval",
        "build": "R1 blind -> cap(median+3) -> R2 disagreements only",
        "limit": "Limit: tested on 4-judge panels; requires quotes",
        "badge": "0% FLIP",
    },
]


def render_card(card: dict, mode: str) -> str:
    t = THEMES[mode]
    acc = t[card["accent"]]
    acc_bg = t[card["accent"] + "_bg"]
    bars = seg_bar(24, 174, card["ratio"], acc, t["border"], n=26)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(card['repo'])}: {escape(card['metric'])}">
  <style>
    .slot  {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 11px; font-weight: 700; letter-spacing: 0.04em; }}
    .repo  {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 22px; font-weight: 700; }}
    .met   {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 14.5px; font-weight: 700; }}
    .sub   {{ font-family: 'IBM Plex Sans', -apple-system, sans-serif; font-size: 13px; }}
    .build {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 12px; }}
    .lim   {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 11px; }}
    .badge {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 11px; font-weight: 700; }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.65; }} }}
    .pulse {{ animation: pulse 3.2s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{ .pulse {{ animation: none; }} }}
  </style>

  <!-- Chamfered HUD frame -->
  <polygon points="{chamfer_points(2, 2, W - 2, H - 2, 12)}" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.5"/>
  <rect x="2" y="16" width="5" height="{H - 32}" fill="{acc}"/>

  <!-- Corner neon accents -->
  <polyline points="14,2 2,14 2,26" fill="none" stroke="{acc}" stroke-width="2"/>
  <polyline points="{W - 14},{H - 2} {W - 2},{H - 14} {W - 2},{H - 26}" fill="none" stroke="{acc}" stroke-width="2"/>

  <!-- Header strip -->
  <text x="24" y="26" class="slot" fill="{t['ink3']}">{escape(card['slot'])}</text>
  <text x="{W - 24}" y="26" class="slot" fill="{t['ink3']}" text-anchor="end">{escape(card['lang'])}</text>
  <line x1="20" y1="36" x2="{W - 20}" y2="36" stroke="{t['border']}"/>

  <!-- Repo title + status badge -->
  <text x="24" y="68" class="repo" fill="{t['ink']}">{escape(card['repo'])}</text>
  <polygon points="{chamfer_points(W - 122, 47, W - 22, 73, 5)}" fill="{acc_bg}" stroke="{acc}" stroke-width="1.2" class="pulse"/>
  <text x="{W - 72}" y="64" class="badge" fill="{acc}" text-anchor="middle">{escape(card['badge'])}</text>

  <!-- Primary verified metric -->
  <text x="24" y="96" class="met" fill="{acc}">{escape(card['metric'])}</text>
  <text x="24" y="116" class="sub" fill="{t['ink2']}">{escape(card['sub'])}</text>

  <line x1="24" y1="128" x2="{W - 24}" y2="128" stroke="{t['border']}" stroke-dasharray="4 4"/>

  <!-- Mechanism + Honest Limit -->
  <text x="24" y="147" class="build" fill="{t['ink']}">{escape(card['build'])}</text>
  <text x="24" y="165" class="lim" fill="{t['ink3']}">{escape(card['limit'])}</text>

  <!-- RPG segmented stat bar -->
  {bars}

  <!-- Bottom action cue -->
  <line x1="20" y1="{H - 34}" x2="{W - 20}" y2="{H - 34}" stroke="{t['border']}"/>
  <text x="24" y="{H - 13}" class="slot" fill="{t['ink2']}">&gt; OPEN REPO // github.com/Wassbdr/{escape(card['repo'])}</text>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for card in CARDS:
        for mode in ("dark", "light"):
            out = ASSETS / f"{card['file']}-{mode}.svg"
            out.write_text(render_card(card, mode), encoding="utf-8")
    print(f"wrote {len(CARDS) * 2} Tactical HUD SVG cards to {ASSETS}")


if __name__ == "__main__":
    main()
