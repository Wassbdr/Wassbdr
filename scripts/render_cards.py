#!/usr/bin/env python3
"""Generate 6 individual clickable Swiss-technical SVG cutaway cards (dark & light)."""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

W, H = 540, 210

THEMES = {
    "dark": {
        "bg": "#0c0d0f",
        "panel": "#121418",
        "well": "#0e0f13",
        "border": "#282c34",
        "tick": "#383e4a",
        "ink": "#f4f5f7",
        "ink2": "#a2aab8",
        "ink3": "#6c7484",
        "blue": "#4d9cff",
        "green": "#2dd48c",
        "amber": "#f5b234",
        "pink": "#f06c9b",
        "purple": "#a78bfa",
        "blue_bg": "#14243b",
        "green_bg": "#112b20",
        "amber_bg": "#2e220d",
        "pink_bg": "#2e1622",
        "purple_bg": "#201a36",
    },
    "light": {
        "bg": "#faf9f5",
        "panel": "#f3f2ec",
        "well": "#fffffd",
        "border": "#d6d4cc",
        "tick": "#bab8ae",
        "ink": "#101113",
        "ink2": "#464a52",
        "ink3": "#686c76",
        "blue": "#1e66d6",
        "green": "#0e925a",
        "amber": "#c6780a",
        "pink": "#c8346e",
        "purple": "#7842e0",
        "blue_bg": "#e0ecfc",
        "green_bg": "#dcf4e9",
        "amber_bg": "#fbeed8",
        "pink_bg": "#fce4ee",
        "purple_bg": "#ede7fc",
    },
}


def schematic_medanonymize(t: dict[str, str]) -> str:
    return f"""
  <g transform="translate(362, 46)">
    <rect x="0" y="0" width="154" height="114" rx="6" fill="{t['well']}" stroke="{t['border']}"/>
    <text x="10" y="16" class="mxs" fill="{t['ink3']}">CLINICAL NOTE // 0 SOCKETS</text>
    <rect x="10" y="25" width="76" height="16" rx="3" fill="{t['blue_bg']}" stroke="{t['blue']}"/>
    <text x="16" y="36" class="mxs" fill="{t['blue']}">&lt;PRENOM_1&gt;</text>
    <rect x="92" y="25" width="52" height="16" rx="3" fill="{t['blue_bg']}" stroke="{t['blue']}"/>
    <text x="98" y="36" class="mxs" fill="{t['blue']}">&lt;IPP&gt;</text>
    <rect x="10" y="49" width="134" height="18" rx="3" fill="{t['green_bg']}" stroke="{t['green']}"/>
    <text x="16" y="61" class="mxs" fill="{t['green']}">Crohn [GUARD SAFE]</text>
    <line x1="10" y1="80" x2="144" y2="80" stroke="{t['border']}" stroke-dasharray="3 3"/>
    <text x="10" y="95" class="mxs" fill="{t['ink2']}">rules+tagger: 98.5%</text>
    <text x="10" y="107" class="mxs" fill="{t['ink3']}">Presidio:     70.4%</text>
    <line x1="10" y1="22" x2="144" y2="22" stroke="{t['green']}" stroke-width="1.2" opacity="0.6" class="scan"/>
  </g>"""


def schematic_slacheck(t: dict[str, str]) -> str:
    return f"""
  <g transform="translate(362, 46)">
    <rect x="0" y="0" width="154" height="114" rx="6" fill="{t['well']}" stroke="{t['border']}"/>
    <text x="10" y="16" class="mxs" fill="{t['ink3']}">EXACT BDD DAG</text>
    <rect x="10" y="28" width="42" height="22" rx="4" fill="{t['panel']}" stroke="{t['border']}"/>
    <text x="17" y="42" class="mxs" fill="{t['ink']}">web</text>
    <line x1="52" y1="39" x2="64" y2="39" stroke="{t['ink3']}"/>
    <rect x="64" y="28" width="42" height="22" rx="4" fill="{t['panel']}" stroke="{t['border']}"/>
    <text x="72" y="42" class="mxs" fill="{t['ink']}">api</text>
    <line x1="106" y1="39" x2="116" y2="39" stroke="{t['ink3']}"/>
    <rect x="116" y="28" width="28" height="22" rx="4" fill="{t['green_bg']}" stroke="{t['green']}" stroke-width="1.5"/>
    <text x="122" y="42" class="mxs" fill="{t['green']}">db</text>
    <rect x="10" y="60" width="134" height="22" rx="4" fill="{t['green_bg']}" stroke="{t['green']}" class="pulse"/>
    <text x="18" y="74" class="mxs" fill="{t['green']}">FEASIBLE  99.940%</text>
    <text x="10" y="96" class="mxs" fill="{t['ink2']}">141 ms / 200 svcs</text>
    <text x="10" y="107" class="mxs" fill="{t['ink3']}">Sloth · Pyrra · OpenSLO</text>
  </g>"""


def schematic_sklearn2c(t: dict[str, str]) -> str:
    return f"""
  <g transform="translate(362, 46)">
    <rect x="0" y="0" width="154" height="114" rx="6" fill="{t['well']}" stroke="{t['border']}"/>
    <text x="10" y="16" class="mxs" fill="{t['ink3']}">IEEE-754 INT32 CMP</text>
    <rect x="10" y="26" width="16" height="20" rx="3" fill="{t['pink_bg']}" stroke="{t['pink']}"/>
    <text x="15" y="39" class="mxs" fill="{t['pink']}">S</text>
    <rect x="30" y="26" width="42" height="20" rx="3" fill="{t['amber_bg']}" stroke="{t['amber']}"/>
    <text x="36" y="39" class="mxs" fill="{t['amber']}">EXP 8</text>
    <rect x="76" y="26" width="68" height="20" rx="3" fill="{t['blue_bg']}" stroke="{t['blue']}"/>
    <text x="84" y="39" class="mxs" fill="{t['blue']}">MANT 23</text>
    <rect x="10" y="56" width="134" height="22" rx="4" fill="{t['panel']}" stroke="{t['blue']}" class="pulse"/>
    <text x="17" y="70" class="mxs" fill="{t['ink']}">ARM Cortex-M0+ (0 FPU)</text>
    <text x="10" y="95" class="mxs" fill="{t['green']}">3.3 KB Flash · 32 B RAM</text>
    <text x="10" y="107" class="mxs" fill="{t['ink3']}">--selftest PASS 5/5</text>
  </g>"""


def schematic_matrix(t: dict[str, str]) -> str:
    return f"""
  <g transform="translate(362, 46)">
    <rect x="0" y="0" width="154" height="114" rx="6" fill="{t['well']}" stroke="{t['border']}"/>
    <text x="10" y="16" class="mxs" fill="{t['ink3']}">CACHE BLOCKING + AVX2</text>
    <rect x="10" y="24" width="134" height="58" rx="4" fill="{t['panel']}" stroke="{t['border']}"/>
    <text x="16" y="36" class="mxs" fill="{t['ink3']}">L3</text>
    <rect x="34" y="30" width="102" height="46" rx="3" fill="{t['well']}" stroke="{t['blue']}"/>
    <text x="40" y="42" class="mxs" fill="{t['blue']}">L2</text>
    <rect x="58" y="37" width="70" height="32" rx="3" fill="{t['blue_bg']}" stroke="{t['blue']}"/>
    <text x="64" y="49" class="mxs" fill="{t['blue']}">L1</text>
    <rect x="86" y="43" width="36" height="20" rx="2" fill="{t['pink_bg']}" stroke="{t['pink']}" class="pulse"/>
    <text x="93" y="56" class="mxs" fill="{t['pink']}">4x4</text>
    <text x="10" y="96" class="mxs" fill="{t['ink2']}">77.4 GFLOP/s (512x512)</text>
    <text x="10" y="107" class="mxs" fill="{t['ink3']}">~70% of OpenBLAS</text>
  </g>"""


def schematic_murmell(t: dict[str, str]) -> str:
    cells = []
    for gx in range(5):
        for gy in range(5):
            active = (1 <= gx <= 3 and 1 <= gy <= 3) or (gx == 4 and gy == 2)
            fill = t["amber"] if active else t["panel"]
            op = ' class="pulse"' if active else ""
            cells.append(
                f'<rect x="{12 + gx * 14}" y="{25 + gy * 11}" width="11" height="8" rx="1.5" fill="{fill}" stroke="{t["border"]}"{op}/>'
            )
    grid = "\n    ".join(cells)
    return f"""
  <g transform="translate(362, 46)">
    <rect x="0" y="0" width="154" height="114" rx="6" fill="{t['well']}" stroke="{t['border']}"/>
    <text x="10" y="16" class="mxs" fill="{t['ink3']}">WATERMARK MASK (T1)</text>
    {grid}
    <text x="88" y="40" class="mxs" fill="{t['amber']}">0.8328</text>
    <text x="88" y="53" class="mxs" fill="{t['ink2']}">hidden</text>
    <text x="88" y="66" class="mxs" fill="{t['ink3']}">16 GPUs</text>
    <text x="10" y="95" class="mxs" fill="{t['ink2']}">1st / 44 teams · EU AI</text>
    <text x="10" y="107" class="mxs" fill="{t['ink3']}">JURECA + L40S cluster</text>
  </g>"""


def schematic_condorium(t: dict[str, str]) -> str:
    return f"""
  <g transform="translate(362, 46)">
    <rect x="0" y="0" width="154" height="114" rx="6" fill="{t['well']}" stroke="{t['border']}"/>
    <text x="10" y="16" class="mxs" fill="{t['ink3']}">BLIND PANEL + CAP</text>
    <circle cx="24" cy="36" r="7" fill="{t['purple_bg']}" stroke="{t['purple']}"/>
    <circle cx="24" cy="54" r="7" fill="{t['purple_bg']}" stroke="{t['purple']}"/>
    <circle cx="24" cy="72" r="7" fill="{t['purple_bg']}" stroke="{t['purple']}"/>
    <text x="21" y="39" class="mxs" fill="{t['purple']}">1</text>
    <text x="21" y="57" class="mxs" fill="{t['purple']}">2</text>
    <text x="21" y="75" class="mxs" fill="{t['purple']}">3</text>
    <line x1="31" y1="36" x2="54" y2="54" stroke="{t['ink3']}"/>
    <line x1="31" y1="54" x2="54" y2="54" stroke="{t['ink3']}"/>
    <line x1="31" y1="72" x2="54" y2="54" stroke="{t['ink3']}"/>
    <rect x="54" y="42" width="44" height="24" rx="4" fill="{t['panel']}" stroke="{t['purple']}"/>
    <text x="61" y="57" class="mxs" fill="{t['ink']}">med+3</text>
    <line x1="98" y1="54" x2="112" y2="54" stroke="{t['purple']}"/>
    <rect x="112" y="42" width="32" height="24" rx="4" fill="{t['purple_bg']}" stroke="{t['purple']}" class="pulse"/>
    <text x="118" y="57" class="mxs" fill="{t['purple']}">79%</text>
    <text x="10" y="95" class="mxs" fill="{t['ink2']}">0% pos. flip · 2,703 tok</text>
    <text x="10" y="107" class="mxs" fill="{t['ink3']}">verified quotes · SQLite</text>
  </g>"""


CARDS = [
    {
        "file": "card-01-medanonymize",
        "fig": "FIG. 01 // CLINICAL NLP",
        "repo": "medanonymize",
        "lang": "PYTHON · OCR",
        "accent": "green",
        "metric": "98.5% recall · 63.6 ms CPU",
        "sub": "AP-HP eds-pseudo held-out (vs Presidio 70.4%)",
        "mech": "100% offline · 20 entity types · clinical context guards",
        "limit": "Limit: handwriting / >45 deg skew; synthetic tagger only",
        "schematic": schematic_medanonymize,
    },
    {
        "file": "card-02-slacheck",
        "fig": "FIG. 02 // FORMAL VERIFICATION",
        "repo": "slacheck",
        "lang": "RUST · PYTHON",
        "accent": "green",
        "metric": "108 / 108 infeasible caught · 0 FP",
        "sub": "ISSRE 2026 industry session · 141 ms on 200 services",
        "mech": "Exact BDD availability bounds + min-cost SLA repair",
        "limit": "Limit: correlated failures assume shared-component graph",
        "schematic": schematic_slacheck,
    },
    {
        "file": "card-03-sklearn2c",
        "fig": "FIG. 03 // EMBEDDED COMPILER",
        "repo": "sklearn2c",
        "lang": "C99 · PYTHON",
        "accent": "blue",
        "metric": "0 / 283,523 mismatches vs predict()",
        "sub": "3.3 KB Flash · 32 B RAM · zero malloc / zero FPU",
        "mech": "Bit-exact IEEE-754 int32 compares · ARM M0+ compiled",
        "limit": "Limit: float64 splits cast to float32 on 1-ULP ties",
        "schematic": schematic_sklearn2c,
    },
    {
        "file": "card-04-matrix_simple",
        "fig": "FIG. 04 // SYSTEMS & HPC",
        "repo": "matrix_simple",
        "lang": "C99 · AVX2",
        "accent": "pink",
        "metric": "3.47 ms on 512x512 GEMM (77.4 GFLOP/s)",
        "sub": "125x over naive C · 11.4x over -O3 · ~70% OpenBLAS",
        "mech": "4x4 AVX2 FMA micro-kernel · L1/L2/L3 cache blocking",
        "limit": "Limit: single-threaded CPU; no GPU or batch GEMM",
        "schematic": schematic_matrix,
    },
    {
        "file": "card-05-murmell",
        "fig": "FIG. 05 // AI SECURITY",
        "repo": "murmell",
        "lang": "PYTORCH · HPC",
        "accent": "amber",
        "metric": "1st / 44 · 0.8328 hidden test",
        "sub": "European AI Championship 2026 (Task 1, watermark seg.)",
        "mech": "3-model multi-scale ensemble · 16 GPUs (JURECA + L40S)",
        "limit": "Limit: trained on SynthID-style masks, not general watermarks",
        "schematic": schematic_murmell,
    },
    {
        "file": "card-06-condorium",
        "fig": "FIG. 06 // LLM EVALUATION",
        "repo": "condorium",
        "lang": "PYTHON · SQLITE",
        "accent": "purple",
        "metric": "79% vs 63% ChatEval · 0% flip",
        "sub": "2,703 tokens / decision · 42% lower cost vs ChatEval",
        "mech": "R1 blind -> cap(median + 3) -> R2 disagreements only",
        "limit": "Limit: benchmarked on 4-judge panels; needs verbatim quotes",
        "schematic": schematic_condorium,
    },
]


def render_card(card: dict, mode: str) -> str:
    t = THEMES[mode]
    acc = t[card["accent"]]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(card['repo'])}: {escape(card['metric'])}">
  <style>
    .mono {{ font-family: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .sans {{ font-family: 'IBM Plex Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; }}
    .fig  {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 9.5px; font-weight: 600; letter-spacing: 0.06em; }}
    .repo {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 18px; font-weight: 700; }}
    .met  {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 12.5px; font-weight: 700; }}
    .sub  {{ font-family: 'IBM Plex Sans', -apple-system, sans-serif; font-size: 11px; }}
    .mech {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 10px; }}
    .lim  {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 9.5px; }}
    .mxs  {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 9px; font-weight: 600; }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.62; }} }}
    @keyframes scan {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(48px); }} }}
    .pulse {{ animation: pulse 3.2s ease-in-out infinite; }}
    .scan  {{ animation: scan 4.0s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .pulse, .scan {{ animation: none; }}
    }}
  </style>

  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="{t['bg']}" stroke="{t['border']}"/>
  <rect x="1" y="1" width="4" height="{H - 2}" rx="2" fill="{acc}"/>

  <!-- Corner crosshairs -->
  <g stroke="{t['tick']}" stroke-width="1">
    <line x1="12" y1="12" x2="18" y2="12"/><line x1="15" y1="9" x2="15" y2="15"/>
    <line x1="{W - 18}" y1="12" x2="{W - 12}" y2="12"/><line x1="{W - 15}" y1="9" x2="{W - 15}" y2="15"/>
    <line x1="12" y1="{H - 12}" x2="18" y2="{H - 12}"/><line x1="15" y1="{H - 15}" x2="15" y2="{H - 9}"/>
    <line x1="{W - 18}" y1="{H - 12}" x2="{W - 12}" y2="{H - 12}"/><line x1="{W - 15}" y1="{H - 15}" x2="{W - 15}" y2="{H - 9}"/>
  </g>

  <!-- Header strip -->
  <text x="26" y="25" class="fig" fill="{t['ink3']}">{escape(card['fig'])}</text>
  <text x="{W - 26}" y="25" class="fig" fill="{t['ink3']}" text-anchor="end">{escape(card['lang'])}</text>
  <line x1="20" y1="34" x2="{W - 20}" y2="34" stroke="{t['border']}"/>

  <!-- Left technical column -->
  <text x="26" y="64" class="repo" fill="{t['ink']}">{escape(card['repo'])}</text>
  <text x="26" y="88" class="met" fill="{acc}">{escape(card['metric'])}</text>
  <text x="26" y="106" class="sub" fill="{t['ink2']}">{escape(card['sub'])}</text>

  <line x1="26" y1="120" x2="346" y2="120" stroke="{t['border']}" stroke-dasharray="3 3"/>
  <text x="26" y="138" class="mech" fill="{t['ink']}">{escape(card['mech'])}</text>
  <text x="26" y="156" class="lim" fill="{t['ink3']}">{escape(card['limit'])}</text>

  <!-- Bottom link cue -->
  <line x1="20" y1="{H - 30}" x2="{W - 20}" y2="{H - 30}" stroke="{t['border']}"/>
  <text x="26" y="{H - 12}" class="fig" fill="{t['ink2']}">OPEN REPOSITORY -&gt; github.com/Wassbdr/{escape(card['repo'])}</text>

  <!-- Right miniature schematic -->
  {card['schematic'](t)}
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for card in CARDS:
        for mode in ("dark", "light"):
            out = ASSETS / f"{card['file']}-{mode}.svg"
            out.write_text(render_card(card, mode), encoding="utf-8")
    print(f"wrote {len(CARDS) * 2} SVG cards to {ASSETS}")


if __name__ == "__main__":
    main()
