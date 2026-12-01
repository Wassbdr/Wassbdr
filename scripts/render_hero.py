#!/usr/bin/env python3
"""Render a Swiss-technical animated Hero GIF (dark & light) for Wassbdr/Wassbdr.

Features:
- Real-time 3D rotating layered manifold projected into an ASCII density shader (left)
- Live scrolling EWAT MMD² / anomaly oscilloscope waveform (top right)
- 3 animated cutaway specimen plates:
    1) IEEE-754 int32 bit-compare (sklearn2c) + BDD repair (slacheck)
    2) Skewed French clinical scan straightening + clinical guard shield (medanonymize)
    3) 128x128 watermark mask + 8.3M->50 funnel + anti-sycophancy cap (murmell/deezcovery/condorium)
"""

from __future__ import annotations

import math
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONT_DIR = Path("/home/wass/maturation-v2/slcmca/showcase/video/fonts")

W, H = 1200, 440
FPS = 15
SCENE_SEC = 3.5
N_SCENES = 3
TOTAL_FRAMES = int(FPS * SCENE_SEC * N_SCENES)

THEMES = {
    "dark": {
        "bg": (12, 13, 15),
        "panel": (18, 20, 24),
        "well": (14, 15, 19),
        "border": (40, 44, 52),
        "tick": (56, 62, 74),
        "ink": (244, 245, 247),
        "ink2": (162, 170, 184),
        "ink3": (100, 108, 122),
        "blue": (77, 156, 255),
        "green": (45, 212, 140),
        "amber": (245, 178, 52),
        "pink": (240, 108, 155),
        "red": (244, 92, 104),
        "purple": (167, 139, 250),
        "tag_bg": (22, 38, 62),
        "guard_bg": (18, 44, 34),
    },
    "light": {
        "bg": (250, 249, 245),
        "panel": (243, 242, 236),
        "well": (255, 255, 253),
        "border": (214, 212, 204),
        "tick": (186, 184, 174),
        "ink": (16, 17, 19),
        "ink2": (70, 74, 82),
        "ink3": (104, 108, 118),
        "blue": (30, 102, 214),
        "green": (14, 146, 90),
        "amber": (198, 120, 10),
        "pink": (200, 52, 110),
        "red": (210, 48, 62),
        "purple": (120, 66, 224),
        "tag_bg": (224, 236, 252),
        "guard_bg": (220, 244, 233),
    },
}


def load_fonts() -> dict[str, ImageFont.FreeTypeFont]:
    return {
        "disp": ImageFont.truetype(str(FONT_DIR / "IBMPlexSans-SemiBold.ttf"), 30),
        "sans_b_15": ImageFont.truetype(str(FONT_DIR / "IBMPlexSans-SemiBold.ttf"), 15),
        "sans_m_13": ImageFont.truetype(str(FONT_DIR / "IBMPlexSans-Medium.ttf"), 13),
        "sans_r_12": ImageFont.truetype(str(FONT_DIR / "IBMPlexSans-Regular.ttf"), 12),
        "mono_b_13": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-SemiBold.ttf"), 13),
        "mono_b_12": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-SemiBold.ttf"), 12),
        "mono_r_12": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-Regular.ttf"), 12),
        "mono_b_11": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-SemiBold.ttf"), 11),
        "mono_r_11": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-Regular.ttf"), 11),
        "mono_b_10": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-SemiBold.ttf"), 10),
        "mono_r_10": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-Regular.ttf"), 10),
        "ascii": ImageFont.truetype(str(FONT_DIR / "IBMPlexMono-SemiBold.ttf"), 11),
    }


def lerp_c(c1: tuple[int, int, int], c2: tuple[int, int, int], a: float) -> tuple[int, int, int]:
    a = max(0.0, min(1.0, a))
    return (
        int(c1[0] + (c2[0] - c1[0]) * a),
        int(c1[1] + (c2[1] - c1[1]) * a),
        int(c1[2] + (c2[2] - c1[2]) * a),
    )


def draw_registration_frame(d: ImageDraw.ImageDraw, th: dict, fonts: dict, global_t: float) -> None:
    d.rounded_rectangle([1, 1, W - 2, H - 2], radius=10, fill=th["bg"], outline=th["border"], width=1)

    # Drafting millimeter ticks along top and bottom margins
    for tx in range(36, W - 36, 20):
        long_t = (tx - 36) % 100 == 0
        h_t = 6 if long_t else 3
        d.line([(tx, 1), (tx, 1 + h_t)], fill=th["tick"], width=1)
        d.line([(tx, H - 2), (tx, H - 2 - h_t)], fill=th["tick"], width=1)

    # Corner crosshairs
    for cx, cy in ((14, 14), (W - 15, 14), (14, H - 15), (W - 15, H - 15)):
        d.line([(cx - 4, cy), (cx + 4, cy)], fill=th["ink3"], width=1)
        d.line([(cx, cy - 4), (cx, cy + 4)], fill=th["ink3"], width=1)

    # Top specimen strip
    d.line([(20, 34), (W - 20, 34)], fill=th["border"], width=1)
    d.text((28, 12), "PLATE 00 // WASSIM BADRAOUI", font=fonts["mono_b_11"], fill=th["ink2"])
    d.text((255, 12), "AI & ML ENGINEER · EPITA 2026 · PARIS", font=fonts["mono_r_11"], fill=th["ink3"])

    pulse = 0.5 + 0.5 * math.sin(global_t * 3.8)
    dot = lerp_c(th["green"], th["ink"], 0.3 * pulse)
    d.ellipse([W - 226, 15, W - 218, 23], fill=dot)
    d.text((W - 211, 12), "OPEN TO CDI · AVAILABLE NOW", font=fonts["mono_b_11"], fill=th["green"])

    # Vertical technical rule
    d.line([(472, 34), (472, H - 36)], fill=th["border"], width=1)

    # Bottom engineering spec footer
    d.line([(20, H - 36), (W - 20, H - 36)], fill=th["border"], width=1)
    specs = [
        ("HCL", "Clinical AI", th["amber"], 28),
        ("DEVOTEAM", "RKE2 AIOps", th["pink"], 178),
        ("MINARM", "Multimodal RAG", th["green"], 354),
        ("MCKAY", "Rust 50x sim", th["blue"], 534),
        ("NOV '26", "1st/44 EU AI Champ · 1st public LB Deezer · 2nd H Company", th["ink2"], 700),
    ]
    for tag, val, col, sx in specs:
        d.rectangle([sx, H - 24, sx + 3, H - 12], fill=col)
        d.text((sx + 9, H - 24), tag, font=fonts["mono_b_10"], fill=th["ink"])
        tw = d.textlength(tag, font=fonts["mono_b_10"])
        d.text((sx + 15 + tw, H - 24), val, font=fonts["mono_r_10"], fill=th["ink3"])


def draw_3d_ascii_manifold(d: ImageDraw.ImageDraw, th: dict, fonts: dict, global_t: float, scene_idx: int) -> None:
    """Project a real 3D rotating layered cube + inner core into crisp ASCII characters."""
    # Title block
    d.text((28, 48), "WASSIM BADRAOUI", font=fonts["disp"], fill=th["ink"])
    d.text((28, 86), "Open the black box. Measure what holds. Ship it.", font=fonts["sans_m_13"], fill=th["ink2"])

    # 3D ASCII Viewport
    vx0, vy0, vw, vh = 28, 114, 422, 276
    d.rounded_rectangle([vx0, vy0, vx0 + vw, vy0 + vh], radius=8, fill=th["well"], outline=th["border"])

    cols, rows = 48, 21
    cw, ch = 8.4, 12.2
    ox, oy = vx0 + 10, vy0 + 12

    # Z-buffer of (depth, char, color_key)
    buf: dict[tuple[int, int], tuple[float, str, str]] = {}

    ay = global_t * 0.75
    ax = 0.48 + 0.14 * math.sin(global_t * 0.5)
    cos_y, sin_y = math.cos(ay), math.sin(ay)
    cos_x, sin_x = math.cos(ax), math.sin(ax)

    def proj(x: float, y: float, z: float) -> tuple[int, int, float]:
        # Rotate Y then X
        rx = x * cos_y + z * sin_y
        rz = -x * sin_y + z * cos_y
        ry = y * cos_x - rz * sin_x
        rz2 = y * sin_x + rz * cos_x
        dist = 3.8
        scale = dist / (dist - rz2)
        sx = int(cols * 0.35 + rx * scale * 9.6)
        sy = int(rows * 0.49 + ry * scale * 5.4)
        return sx, sy, rz2

    def plot(x: float, y: float, z: float, ch_sym: str, ckey: str) -> None:
        sx, sy, depth = proj(x, y, z)
        if 0 <= sx < cols and 0 <= sy < rows:
            prev = buf.get((sx, sy))
            if prev is None or depth > prev[0]:
                buf[(sx, sy)] = (depth, ch_sym, ckey)

    # Outer wireframe cube edges
    verts = [(sx, sy, sz) for sx in (-1.0, 1.0) for sy in (-0.95, 0.95) for sz in (-1.0, 1.0)]
    edges = [
        (0, 1), (2, 3), (4, 5), (6, 7),
        (0, 2), (1, 3), (4, 6), (5, 7),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]
    for a, b in edges:
        x1, y1, z1 = verts[a]
        x2, y2, z2 = verts[b]
        for s in range(19):
            u = s / 18.0
            px = x1 + (x2 - x1) * u
            py = y1 + (y2 - y1) * u
            pz = z1 + (z2 - z1) * u
            ch_sym = "+" if s in (0, 18) else ("·" if s % 2 == 0 else ":")
            plot(px, py, pz, ch_sym, "ink3")

    # 3 internal cutaway horizontal planes (the "écorché" layers)
    layer_specs = [
        (-0.55, "blue", 0),
        (0.00, "green", 1),
        (0.55, "amber", 2),
    ]
    for ly, lcol, lid in layer_specs:
        active = lid == scene_idx
        step = 0.25 if active else 0.36
        u = -0.82
        while u <= 0.83:
            v = -0.82
            while v <= 0.83:
                if active:
                    edge_pt = abs(u) > 0.65 or abs(v) > 0.65
                    sym = "#" if edge_pt else "*"
                    plot(u, ly, v, sym, lcol)
                else:
                    if abs(u) > 0.6 or abs(v) > 0.6:
                        plot(u, ly, v, ":", "ink3")
                v += step
            u += step

    # Render ASCII buffer
    for (sx, sy), (depth, sym, ckey) in buf.items():
        base_col = th[ckey]
        if ckey == "ink3":
            col = lerp_c(th["border"], th["ink2"], (depth + 1.5) / 3.0)
        else:
            col = lerp_c(th["ink3"], base_col, 0.45 + 0.55 * max(0.0, min(1.0, (depth + 1.2) / 2.4)))
        d.text((ox + sx * cw, oy + sy * ch), sym, font=fonts["ascii"], fill=col)

    # Crisp layer legend on right side inside ASCII viewport
    labels = [
        ("L1", "SILICON · BDD", th["blue"], 0),
        ("L2", "CLINICAL · OCR", th["green"], 1),
        ("L3", "VISION · EVAL", th["amber"], 2),
    ]
    for i, (code, txt, col, lid) in enumerate(labels):
        ly = vy0 + 18 + i * 24
        act = lid == scene_idx
        d.text((vx0 + 292, ly), f"{code}", font=fonts["mono_b_11"], fill=col if act else th["ink3"])
        d.text((vx0 + 314, ly), txt, font=fonts["mono_b_10"] if (act and "mono_b_10" in fonts) else fonts["mono_r_10"], fill=th["ink"] if act else th["ink3"])

    d.text((vx0 + 12, vy0 + vh - 20), "cutaway.manifold(rot_y={:.2f} rad)".format(ay % (2 * math.pi)), font=fonts["mono_r_10"], fill=th["ink3"])


def draw_oscilloscope(d: ImageDraw.ImageDraw, th: dict, fonts: dict, global_t: float) -> None:
    """Top-right live scrolling EWAT MMD² / anomaly telemetry oscilloscope."""
    x0, y0, x1, y1 = 492, 48, W - 24, 134
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=th["panel"], outline=th["border"])
    d.text((x0 + 12, y0 + 8), "TELEMETRY // EWAT MMD² DRIFT GATE + STA RANKER", font=fonts["mono_b_11"], fill=th["ink2"])
    d.text((x1 - 12, y0 + 8), "1.4% FA · 0.80 Avg@1 (RKE2 9-node)", font=fonts["mono_r_10"], fill=th["green"], anchor="ra")

    # Threshold dashed line
    ty = y0 + 44
    for dx in range(x0 + 12, x1 - 12, 10):
        d.line([(dx, ty), (dx + 5, ty)], fill=th["border"], width=1)
    d.text((x0 + 14, ty - 13), "eps_99.5", font=fonts["mono_r_10"], fill=th["ink3"])

    # Continuous scrolling waveform: calm baseline + benign deploy hump + sharp fault spike
    pts = []
    phase = global_t * 1.4
    n_pts = 110
    for i in range(n_pts):
        u = i / (n_pts - 1)
        px = x0 + 14 + u * (x1 - x0 - 28)
        s = (u * 3.0 + phase) % 3.0
        # Baseline noise
        val = 0.08 * math.sin(s * 17.0) + 0.05 * math.cos(s * 29.0)
        # Benign deploy drift hump around s=1.0 (below threshold or absorbed)
        val += 0.34 * math.exp(-((s - 1.0) / 0.22) ** 2)
        # Real fault spike around s=2.25
        val += 0.82 * math.exp(-((s - 2.25) / 0.08) ** 2)
        py = y1 - 14 - val * 44
        pts.append((px, py, val))

    for i in range(len(pts) - 1):
        p1, p2 = pts[i], pts[i + 1]
        v = max(p1[2], p2[2])
        col = th["red"] if v > 0.62 else (th["amber"] if v > 0.30 else th["blue"])
        d.line([(p1[0], p1[1]), (p2[0], p2[1])], fill=col, width=2)


def draw_specimen_silicon_bdd(d: ImageDraw.ImageDraw, th: dict, fonts: dict, t: float) -> None:
    """Scene 1: sklearn2c IEEE-754 integer bit-compare + slacheck exact BDD repair."""
    x0, y0, x1, y1 = 492, 148, W - 24, 390
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=th["panel"], outline=th["border"])
    d.text((x0 + 14, y0 + 10), "SPECIMEN 01 // DETERMINISTIC COMPILERS & EXACT VERIFICATION", font=fonts["mono_b_11"], fill=th["blue"])

    # Top half: sklearn2c IEEE-754 bit field
    by = y0 + 36
    d.rounded_rectangle([x0 + 14, by, x1 - 14, by + 90], radius=6, fill=th["well"], outline=th["border"])
    d.text((x0 + 26, by + 8), "sklearn2c  ·  x <= threshold_f64  -->  int32_t IEEE-754 bit compare (0 FPU)", font=fonts["mono_b_11"], fill=th["ink"])

    bits = "0 10000001 00100110011001100110011"
    scan_col = int((t / SCENE_SEC) * 34)
    bx = x0 + 26
    for i, ch_b in enumerate(bits):
        if ch_b == " ":
            bx += 8
            continue
        if i == 0:
            c = th["pink"]
        elif i < 10:
            c = th["amber"]
        else:
            c = th["blue"] if i <= scan_col else th["ink3"]
        d.rounded_rectangle([bx, by + 32, bx + 16, by + 54], radius=3, fill=th["panel"], outline=c)
        d.text((bx + 4, by + 36), ch_b, font=fonts["mono_b_11"], fill=c)
        bx += 18

    d.text((x0 + 26, by + 64), "0 / 283,523 mismatches vs predict()  ·  3.3 KB Flash / 32 B RAM (RF M0+)  ·  --selftest PASS 5/5", font=fonts["mono_b_11"], fill=th["green"])

    # Bottom half: slacheck exact BDD repair
    sy = by + 102
    repaired = t >= 1.7
    d.rounded_rectangle([x0 + 14, sy, x1 - 14, y1 - 14], radius=6, fill=th["well"], outline=th["green"] if repaired else th["border"])
    d.text((x0 + 26, sy + 10), "slacheck   ·  exact BDD availability verifier (ISSRE 2026 industry session)", font=fonts["mono_b_11"], fill=th["ink"])

    # Compact inline DAG -> Verdict
    nodes = [("frontend", x0 + 30), ("checkout", x0 + 146), ("payment", x0 + 262)]
    for i, (nm, nx) in enumerate(nodes):
        is_p = nm == "payment"
        c = (th["green"] if repaired else th["red"]) if is_p else th["border"]
        d.rounded_rectangle([nx, sy + 34, nx + 94, sy + 64], radius=5, fill=th["panel"], outline=c, width=2 if is_p else 1)
        d.text((nx + 8, sy + 38), nm, font=fonts["mono_b_10"] if "mono_b_10" in fonts else fonts["mono_b_11"], fill=th["ink"])
        pct = ("99.975%" if repaired else "99.95%") if is_p else "99.99%"
        d.text((nx + 8, sy + 50), pct, font=fonts["mono_r_10"], fill=c if is_p else th["ink3"])
        if i < 2:
            d.line([(nx + 94, sy + 49), (nx + 116, sy + 49)], fill=th["ink3"], width=1)

    vx = x0 + 378
    vcol = th["green"] if repaired else th["red"]
    vtxt = "FEASIBLE  99.940%" if repaired else "INFEASIBLE 99.915%"
    d.rounded_rectangle([vx, sy + 34, x1 - 28, sy + 64], radius=5, fill=th["guard_bg"] if repaired else th["panel"], outline=vcol)
    d.text((vx + 12, sy + 42), vtxt, font=fonts["mono_b_12"], fill=vcol)
    d.text((x0 + 26, sy + 74), "108/108 infeasible public graphs caught · 0 FP · 141 ms on 200 services · Sloth/Pyrra/OpenSLO export", font=fonts["mono_r_10"], fill=th["ink2"])


def draw_specimen_clinical(d: ImageDraw.ImageDraw, th: dict, fonts: dict, t: float) -> None:
    """Scene 2: medanonymize scan straightening + word-boxes + clinical guards."""
    x0, y0, x1, y1 = 492, 148, W - 24, 390
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=th["panel"], outline=th["border"])
    d.text((x0 + 14, y0 + 10), "SPECIMEN 02 // OFFLINE CLINICAL NLP (HOSPICES CIVILS DE LYON)", font=fonts["mono_b_11"], fill=th["green"])

    stage = 0 if t < 1.1 else (1 if t < 2.1 else 2)
    d.rounded_rectangle([x0 + 14, y0 + 36, x1 - 14, y1 - 14], radius=6, fill=th["well"], outline=th["border"])

    step_labels = [
        "1/3  DESKEW & TESSERACT WORD-BOX LAYOUT (-3.8 deg -> 0.0 deg)",
        "2/3  FRENCH RULES + SYNTHETIC CAMEMBERT TAGGER (63.6 ms CPU)",
        "3/3  CLINICAL CONTEXT GUARDS + GDPR PSEUDONYMISATION (0 SOCKETS)",
    ]
    d.text((x0 + 26, y0 + 48), step_labels[stage], font=fonts["mono_b_11"], fill=[th["amber"], th["blue"], th["green"]][stage])

    # Simulated clinical document rows
    rows = [
        ("Patient", "M. Jean DUPONT", "<PRENOM_1>  <NOM_1>", "tag"),
        ("Identifiant", "IPP 08812345 · 12/04/1958", "<IPP>  ·  <DATE_NAISSANCE>", "tag"),
        ("Diagnostic", "Maladie de Crohn · Cortivex 20 mg", "Maladie de Crohn · Cortivex 20 mg", "guard"),
    ]
    for idx, (k, raw, out, kind) in enumerate(rows):
        ry = y0 + 74 + idx * 32
        d.text((x0 + 26, ry + 3), f"{k:<12}:", font=fonts["mono_r_12"], fill=th["ink3"])
        if stage == 0:
            # Draw OCR bounding boxes around raw text
            d.rounded_rectangle([x0 + 132, ry - 1, x0 + 430, ry + 21], radius=3, outline=th["amber"], width=1)
            d.text((x0 + 140, ry + 3), raw, font=fonts["mono_r_12"], fill=th["ink"])
        elif kind == "tag":
            d.rounded_rectangle([x0 + 132, ry - 1, x0 + 410, ry + 21], radius=4, fill=th["tag_bg"], outline=th["blue"], width=1)
            d.text((x0 + 140, ry + 3), out, font=fonts["mono_b_11"], fill=th["blue"])
        else:
            c = th["green"] if stage == 2 else th["ink2"]
            d.rounded_rectangle([x0 + 132, ry - 1, x0 + 440, ry + 21], radius=4, fill=th["guard_bg"] if stage == 2 else th["panel"], outline=c, width=1)
            d.text((x0 + 140, ry + 3), out, font=fonts["mono_b_11"], fill=c)
            if stage == 2:
                d.text((x0 + 454, ry + 3), "[GUARD PROTECTED]", font=fonts["mono_b_11"], fill=th["green"])

    d.line([(x0 + 26, y0 + 178), (x1 - 26, y0 + 178)], fill=th["border"], width=1)
    d.text((x0 + 26, y0 + 186), "AP-HP eds-pseudo held-out: rules+tagger 98.5% (63.6 ms) · rules 86.3% (3.1 ms) · Presidio 70.4%", font=fonts["mono_b_11"], fill=th["ink"])
    d.text((x0 + 26, y0 + 205), "Used by clinical team · Windows offline installer · CNIL MR-004 / EDPB 05/2014 scope", font=fonts["mono_r_10"], fill=th["ink3"])


def draw_specimen_arena(d: ImageDraw.ImageDraw, th: dict, fonts: dict, t: float) -> None:
    """Scene 3: murmell mask + deezcovery funnel + condorium anti-sycophancy cap."""
    x0, y0, x1, y1 = 492, 148, W - 24, 390
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=th["panel"], outline=th["border"])
    d.text((x0 + 14, y0 + 10), "SPECIMEN 03 // AI SECURITY, RANKING & CODE-GUARDED LLM EVAL", font=fonts["mono_b_11"], fill=th["amber"])

    # Left sub-card: murmell animated 8x8 mask
    mx, my = x0 + 14, y0 + 36
    d.rounded_rectangle([mx, my, mx + 212, y1 - 14], radius=6, fill=th["well"], outline=th["amber"])
    d.text((mx + 12, my + 8), "murmell  ·  1st/44 EU AI", font=fonts["mono_b_11"], fill=th["amber"])
    reveal = min(1.0, t / 2.0)
    for gx in range(8):
        for gy in range(8):
            in_mask = (2 <= gx <= 5 and 2 <= gy <= 5) or (gx == 6 and 3 <= gy <= 4)
            cx = mx + 26 + gx * 18
            cy = my + 32 + gy * 13
            if in_mask:
                c = lerp_c(th["panel"], th["amber"], reveal)
            else:
                c = th["panel"]
            d.rectangle([cx, cy, cx + 14, cy + 10], fill=c, outline=th["border"])
    d.text((mx + 12, my + 144), "0.8328 hidden test (Task 1)", font=fonts["mono_b_10"] if "mono_b_10" in fonts else fonts["mono_b_11"], fill=th["ink"])
    d.text((mx + 12, my + 162), "16 GPUs · JURECA + L40S", font=fonts["mono_r_10"], fill=th["ink3"])

    # Right-top sub-card: deezcovery funnel
    dx, dy = mx + 224, my
    d.rounded_rectangle([dx, dy, x1 - 14, dy + 88], radius=6, fill=th["well"], outline=th["border"])
    d.text((dx + 12, dy + 8), "deezcovery  ·  1st public leaderboard (0.213)", font=fonts["mono_b_11"], fill=th["pink"])
    stages = [("8.3M", 1.0), ("1,000", 0.76), ("256", 0.50), ("50", 0.34)]
    bx = dx + 14
    for i, (lbl, ratio) in enumerate(stages):
        bw = int(84 * ratio)
        d.rounded_rectangle([bx, dy + 32, bx + bw, dy + 52], radius=4, fill=th["panel"], outline=th["pink"])
        d.text((bx + 7, dy + 36), lbl, font=fonts["mono_b_10"], fill=th["ink"])
        if i < len(stages) - 1:
            ax0, ax1, ay = bx + bw + 3, bx + bw + 17, dy + 42
            d.line([(ax0, ay), (ax1, ay)], fill=th["pink"], width=1)
            d.polygon([(ax1, ay), (ax1 - 4, ay - 3), (ax1 - 4, ay + 3)], fill=th["pink"])
        bx += bw + 20
    d.text((dx + 12, dy + 64), "54 listwise transformers · refused +0.003 test-order leak", font=fonts["mono_r_10"], fill=th["ink2"])

    # Right-bottom sub-card: condorium
    cx, cy = dx, dy + 98
    d.rounded_rectangle([cx, cy, x1 - 14, y1 - 14], radius=6, fill=th["well"], outline=th["purple"])
    d.text((cx + 12, cy + 8), "condorium  ·  79% vs 63% ChatEval · 0% position flip", font=fonts["mono_b_11"], fill=th["purple"])
    d.text((cx + 12, cy + 32), "R1 blind  -->  cap(median + 3)  -->  R2 disagreements", font=fonts["mono_r_11"], fill=th["ink"])
    d.text((cx + 12, cy + 54), "2,703 tokens/decision · verified quotes · SQLite resume", font=fonts["mono_r_10"], fill=th["ink2"])


def render_theme(mode: str, fonts: dict, save_previews: bool = False) -> Path:
    th = THEMES[mode]
    ASSETS.mkdir(parents=True, exist_ok=True)
    out_gif = ASSETS / f"hero-{mode}.gif"
    scene_fns = [draw_specimen_silicon_bdd, draw_specimen_clinical, draw_specimen_arena]

    with tempfile.TemporaryDirectory() as tmp:
        tdir = Path(tmp)
        for f in range(TOTAL_FRAMES):
            global_t = f / FPS
            scene_idx = min(N_SCENES - 1, int(global_t / SCENE_SEC))
            scene_t = global_t - scene_idx * SCENE_SEC

            img = Image.new("RGB", (W, H), th["bg"])
            d = ImageDraw.Draw(img)
            draw_registration_frame(d, th, fonts, global_t)
            draw_3d_ascii_manifold(d, th, fonts, global_t, scene_idx)
            draw_oscilloscope(d, th, fonts, global_t)
            scene_fns[scene_idx](d, th, fonts, scene_t)
            img.save(tdir / f"frame_{f:04d}.png")

            if save_previews and f in (42, 108, 168):
                img.save(Path("/tmp") / f"hero_v2_{mode}_s{scene_idx + 1}.png")

        palette = tdir / "palette.png"
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-framerate", str(FPS),
                "-i", str(tdir / "frame_%04d.png"),
                "-vf", "palettegen=max_colors=128:stats_mode=diff",
                str(palette),
            ],
            check=True,
        )
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-framerate", str(FPS),
                "-i", str(tdir / "frame_%04d.png"),
                "-i", str(palette),
                "-lavfi", "paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle",
                str(out_gif),
            ],
            check=True,
        )
    print(f"wrote {out_gif} ({out_gif.stat().st_size / 1024:.1f} KB)")
    return out_gif


if __name__ == "__main__":
    fonts = load_fonts()
    render_theme("dark", fonts, save_previews=True)
    render_theme("light", fonts, save_previews=True)
