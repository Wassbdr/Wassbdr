#!/usr/bin/env python3
"""Generate trace-light.svg and trace-dark.svg: Career Splits rendered as an OTel trace in Tactical HUD style."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent
MONO = "'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

THEMES = {
    "light": dict(
        surface="#ffffff", bg="#f6f7fa", stroke="#c4ccda",
        ink="#0e121a", ink2="#3c4656", ink3="#606c7e",
        base="#c4ccda", cyan="#0276c4",
        series=["#0276c4", "#0c8e54", "#c42a66", "#b86e06"],
    ),
    "dark": dict(
        surface="#0f131c", bg="#090b10", stroke="#2a3448",
        ink="#f4f7fc", ink2="#acb8cc", ink3="#728098",
        base="#344056", cyan="#38c4ff",
        series=["#38c4ff", "#28e68e", "#f46098", "#f8ba30"],
    ),
}

SPANS = [
    ("EPITA · Ingénieur AI & ML",       "",               2021.667, 2026.500, None),
    ("McKay Brothers · Rust, HFT",      "6 mo · 50x sim", 2024.667, 2025.167, 0),
    ("Ministère des Armées · RAG",      "11 mo · QLoRA",  2025.083, 2026.000, 1),
    ("Devoteam Research · K8s AIOps",   "6 mo · RKE2",    2026.083, 2026.583, 2),
    ("Hospices Civils de Lyon · AI",    "since Jul 2026", 2026.500, 2026.917, 3),
]

# 960x316 renders ~1:1 on GitHub (~896px) for large, effortless reading.
W, H = 960, 316
X0, X1 = 310, 800
T0, T1 = 2021.67, 2026.95
ROW0, ROWH, BARH = 82, 32, 15


def x(t: float) -> float:
    return X0 + (t - T0) / (T1 - T0) * (X1 - X0)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def chamfer_points(x0: int, y0: int, x1: int, y1: int, ch: int = 12) -> str:
    pts = [
        (x0 + ch, y0), (x1 - ch, y0),
        (x1, y0 + ch), (x1, y1 - ch),
        (x1 - ch, y1), (x0 + ch, y1),
        (x0, y1 - ch), (x0, y0 + ch),
    ]
    return " ".join(f"{px},{py}" for px, py in pts)


def build(mode: str) -> str:
    t = THEMES[mode]
    n_rows = len(SPANS)
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" font-family="{MONO}" role="img" '
        f'aria-label="Career splits of Wassim Badraoui rendered as an OpenTelemetry trace: '
        f'EPITA 2021 to 2026, McKay Brothers 6 months, Ministere des Armees 11 months, '
        f'Devoteam Research 6 months, Hospices Civils de Lyon since July 2026.">',
        f'<polygon points="{chamfer_points(2, 2, W - 2, H - 2, 14)}" fill="{t["surface"]}" stroke="{t["stroke"]}" stroke-width="1.5"/>',
        f'<polyline points="18,2 2,18 2,32" fill="none" stroke="{t["cyan"]}" stroke-width="2"/>',
        f'<polyline points="{W - 18},{H - 2} {W - 2},{H - 18} {W - 2},{H - 32}" fill="none" stroke="{t["cyan"]}" stroke-width="2"/>',
        f'<rect x="24" y="15" width="7" height="16" fill="{t["cyan"]}"/>',
        f'<text x="38" y="28" font-size="13" font-weight="700" fill="{t["cyan"]}">CAREER SPLITS // OPENTELEMETRY TRACE</text>',
        f'<text x="{W - 24}" y="28" font-size="12" fill="{t["ink3"]}" text-anchor="end">$ otel trace --service wassim-badraoui 2021..2026</text>',
        f'<line x1="20" y1="42" x2="{W - 20}" y2="42" stroke="{t["stroke"]}" stroke-width="1"/>',
    ]

    for year in (2022, 2023, 2024, 2025, 2026):
        gx = x(year)
        o.append(
            f'<line x1="{gx:.1f}" y1="56" x2="{gx:.1f}" y2="{ROW0 + n_rows * ROWH - 12}" '
            f'stroke="{t["stroke"]}" stroke-width="1" stroke-dasharray="3 3"/>'
        )
        o.append(
            f'<text x="{gx:.1f}" y="{ROW0 + n_rows * ROWH + 6}" font-size="12" '
            f'fill="{t["ink3"]}" text-anchor="middle">{year}</text>'
        )

    for i, (label, dur, a, b, ci) in enumerate(SPANS):
        y = ROW0 + i * ROWH
        fill = t["base"] if ci is None else t["series"][ci]
        bx, bw = x(a), max(10, x(b) - x(a))
        o.append(f'<text x="24" y="{y + 5}" font-size="13.5" fill="{t["ink"]}">{esc(label)}</text>')
        o.append(f'<rect x="{bx:.1f}" y="{y - BARH + 5:.1f}" width="{bw:.1f}" height="{BARH}" rx="2" fill="{fill}"/>')
        if dur:
            o.append(f'<text x="{bx + bw + 12:.1f}" y="{y + 5}" font-size="12.5" font-weight="600" fill="{t["ink2"]}">{esc(dur)}</text>')

    fy = H - 38
    o.append(f'<line x1="20" y1="{fy - 18}" x2="{W - 20}" y2="{fy - 18}" stroke="{t["stroke"]}" stroke-width="1"/>')
    o.append(
        f'<text x="24" y="{fy}" font-size="12.5" font-weight="700" fill="{t["ink"]}">'
        f'NOV 2026 STREAK <tspan fill="{t["ink3"]}" font-weight="400">·</tspan> '
        f'<tspan font-weight="400">1st/44 EU AI Champ</tspan> <tspan fill="{t["ink3"]}" font-weight="400">·</tspan> '
        f'<tspan font-weight="400">1st public LB Deezer x Unaite</tspan> <tspan fill="{t["ink3"]}" font-weight="400">·</tspan> '
        f'<tspan font-weight="400">2nd H Company</tspan></text>'
    )
    o.append(
        f'<text x="24" y="{fy + 20}" font-size="11.5" fill="{t["ink3"]}">'
        f'paris · available immediately for a full-time ai / ml engineering role</text>'
    )
    o.append("</svg>\n")
    return "\n".join(o)


if __name__ == "__main__":
    for mode in ("light", "dark"):
        p = ROOT / f"trace-{mode}.svg"
        p.write_text(build(mode), encoding="utf-8")
        print(f"wrote {p} ({p.stat().st_size / 1024:.1f} KB)")
