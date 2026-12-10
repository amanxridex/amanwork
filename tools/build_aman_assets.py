"""Generate bespoke high-DPI visual assets for Aman Mishra's cinematic portfolio.

Replaces Gireesh's baked artwork in:
  - public/fin/plate.jpg        (1600x900 finale plate with distressed AMAN wordmark)
  - public/tools/*.png          (12 crisp transparent emblems for Scene 2 3D stack cards)
  - public/years/2021..2026.jpg (480x360 warm-amber milestone thumbnails for Scene 3)
  - public/projects/p01..p12.png (2x retina dark-glass rim-lit build cards for Scene 4)
"""

from __future__ import annotations

import math
import os
import random
import tempfile
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTS_DIR = ROOT / "public" / "fonts"
TEX_DIR = ROOT / "public" / "tex"


def load_woff2_fonts() -> dict[str, Path]:
    """Resolve TTF fonts for Pillow, decoding WOFF2 if brotli is present or using Windows system fonts."""
    win_fonts = Path("C:/Windows/Fonts")
    return {
        "anton-400": win_fonts / "impact.ttf",
        "oswald-500": win_fonts / "ARIALN.TTF",
        "oswald-700": win_fonts / "ARIALNB.TTF",
        "bodonimoda-400": win_fonts / "georgia.ttf",
    }


def make_finale_plate(fonts: dict[str, Path]) -> None:
    """Build 1600x900 smoky crimson plate with giant distressed AMAN wordmark."""
    W, H = 1600, 900
    rng = random.Random(42)

    # 1. Deep dark crimson radial atmosphere
    base = Image.new("RGB", (W, H), (0, 0, 0))
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    # Central furnace glow behind wordmark & silhouette
    for r, col in [
        (680, (52, 4, 5)),
        (520, (105, 8, 9)),
        (370, (165, 16, 15)),
        (230, (215, 36, 26)),
        (110, (240, 80, 52)),
    ]:
        gd.ellipse((W // 2 - r * 1.15, H * 0.44 - r * 0.78, W // 2 + r * 1.15, H * 0.44 + r * 0.78), fill=col)
    glow = glow.filter(ImageFilter.GaussianBlur(85))
    base = ImageChops.add(base, glow)

    # Subtle smoky wisps using grain texture
    grain_path = TEX_DIR / "grain.png"
    if grain_path.exists():
        grain = Image.open(grain_path).convert("L").resize((W, H), Image.Resampling.BILINEAR)
        smoke = Image.new("RGB", (W, H), (0, 0, 0))
        smoke.paste((88, 10, 10), mask=grain.point(lambda p: max(0, int((p - 110) * 1.4))))
        smoke = smoke.filter(ImageFilter.GaussianBlur(26))
        base = ImageChops.add(base, smoke)

    # 2. Giant condensed AMAN wordmark rendered into mask
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    anton = ImageFont.truetype(str(fonts["anton-400"]), 540)
    word = "AMAN"
    # Render into tight temp canvas then stretch to monumental poster proportions
    tmp_m = Image.new("L", (1400, 720), 0)
    td = ImageDraw.Draw(tmp_m)
    x_pen = 30
    for ch in word:
        bb = td.textbbox((0, 0), ch, font=anton)
        cw = bb[2] - bb[0]
        td.text((x_pen - bb[0], 40 - bb[1]), ch, fill=255, font=anton)
        x_pen += cw + 14
    crop_box = tmp_m.getbbox()
    cropped = tmp_m.crop(crop_box)
    # Fit wordmark spanning x 18.5%..81.5%, y 4%..88% (tall poster proportion)
    target_w = int(W * 0.635)
    target_h = int(H * 0.83)
    word_mask = cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)
    mask.paste(word_mask, ((W - target_w) // 2, int(H * 0.045)))

    # 3. Gradient fill for the letters: hot cream top -> bright red mid -> dark oxblood bottom
    grad = Image.new("RGB", (W, H), (0, 0, 0))
    px = grad.load()
    for y in range(H):
        t = max(0.0, min(1.0, (y - H * 0.05) / (H * 0.82)))
        if t < 0.28:
            u = t / 0.28
            r = int(255 - 6 * u)
            g = int(252 - 72 * u)
            b = int(248 - 96 * u)
        elif t < 0.62:
            u = (t - 0.28) / 0.34
            r = int(249 - 24 * u)
            g = int(180 - 148 * u)
            b = int(152 - 126 * u)
        else:
            u = (t - 0.62) / 0.38
            r = int(225 - 140 * u)
            g = int(32 - 24 * u)
            b = int(26 - 18 * u)
        for x in range(W):
            px[x, y] = (r, g, b)

    # Apply grunge distress texture onto the letters without dimming the top highlights
    grunge_path = TEX_DIR / "grunge.png"
    if grunge_path.exists():
        grunge = Image.open(grunge_path).convert("L").resize((W, H), Image.Resampling.BILINEAR)
        # lift grunge midtones so white stays luminous
        grunge = grunge.point(lambda p: min(255, int(115 + p * 0.58)))
        grunge_rgb = Image.merge("RGB", (grunge, grunge, grunge))
        grad_distressed = ImageChops.multiply(grad, grunge_rgb)
        grad = Image.blend(grad, grad_distressed, 0.52)

    # Composite letters over smoky background
    base.paste(grad, (0, 0), mask)

    # 4. Soft dark silhouette aura at center so man.png sits naturally in red fog
    aura = Image.new("L", (W, H), 0)
    ad = ImageDraw.Draw(aura)
    ad.ellipse((W // 2 - 220, int(H * 0.22), W // 2 + 220, int(H * 1.05)), fill=170)
    aura = aura.filter(ImageFilter.GaussianBlur(75))
    red_veil = Image.new("RGB", (W, H), (140, 14, 14))
    base = Image.composite(Image.blend(base, red_veil, 0.52), base, aura)

    # Edge vignette
    vig = Image.new("L", (W, H), 255)
    vd = ImageDraw.Draw(vig)
    vd.ellipse((int(W * 0.06), int(H * 0.04), int(W * 0.94), int(H * 0.96)), fill=255)
    vig_outer = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vig_outer).ellipse((int(W * 0.04), int(H * 0.02), int(W * 0.96), int(H * 0.98)), fill=255)
    vig_outer = vig_outer.filter(ImageFilter.GaussianBlur(120))
    black = Image.new("RGB", (W, H), (0, 0, 0))
    base = Image.composite(base, black, vig_outer)

    # Subtle noise grain
    for _ in range(18000):
        x = rng.randrange(W)
        y = rng.randrange(H)
        c = base.getpixel((x, y))
        d = rng.randint(-6, 6)
        base.putpixel((x, y), (max(0, min(255, c[0] + d)), max(0, min(255, c[1] + d)), max(0, min(255, c[2] + d))))

    out_path = ROOT / "public" / "fin" / "plate.jpg"
    base.save(out_path, quality=88, optimize=True, progressive=True)
    print(f"wrote {out_path}")


def draw_emblem(draw: ImageDraw.ImageDraw, kind: str, cx: int, cy: int, r: int, accent: tuple[int, int, int]) -> None:
    """Draw clean geometric vector-like emblem for Scene 2 tool cards."""
    white = (242, 236, 232, 255)
    dim = (180, 175, 175, 220)
    if kind == "llamaindex":
        # Indexed layered stack + spark
        for i, dy in enumerate((-r * 0.45, 0, r * 0.45)):
            col = accent if i == 0 else white
            draw.rounded_rectangle((cx - r * 0.72, cy + dy - r * 0.16, cx + r * 0.72, cy + dy + r * 0.16), radius=8, outline=col, width=4)
    elif kind == "langgraph":
        # 3-node directed agent graph
        pts = [(cx, cy - r * 0.58), (cx - r * 0.58, cy + r * 0.42), (cx + r * 0.58, cy + r * 0.42)]
        draw.line([pts[0], pts[1], pts[2], pts[0]], fill=dim, width=4)
        for idx, (px, py) in enumerate(pts):
            col = accent if idx == 0 else white
            draw.ellipse((px - 12, py - 12, px + 12, py + 12), fill=col)
    elif kind == "claude":
        # Sunburst rays
        for k in range(10):
            ang = k * math.pi / 5
            x1 = cx + math.cos(ang) * r * 0.18
            y1 = cy + math.sin(ang) * r * 0.18
            x2 = cx + math.cos(ang) * r * 0.72
            y2 = cy + math.sin(ang) * r * 0.72
            draw.line((x1, y1, x2, y2), fill=accent, width=6)
    elif kind == "openai":
        # Interlocking hex ring
        for k in range(6):
            ang = k * math.pi / 3
            px = cx + math.cos(ang) * r * 0.34
            py = cy + math.sin(ang) * r * 0.34
            draw.ellipse((px - r * 0.28, py - r * 0.28, px + r * 0.28, py + r * 0.28), outline=white, width=3)
        draw.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=accent)
    elif kind == "vllm":
        # Lightning / high-throughput tensor chevron
        poly = [
            (cx + r * 0.12, cy - r * 0.72),
            (cx - r * 0.48, cy + r * 0.06),
            (cx + r * 0.04, cy + r * 0.06),
            (cx - r * 0.14, cy + r * 0.72),
            (cx + r * 0.50, cy - r * 0.08),
            (cx - r * 0.02, cy - r * 0.08),
        ]
        draw.polygon(poly, fill=accent, outline=white)
    elif kind == "pinecone":
        # Vector lattice diamond
        for s in (0.72, 0.44):
            pts = [(cx, cy - r * s), (cx + r * s, cy), (cx, cy + r * s), (cx - r * s, cy)]
            draw.polygon(pts, outline=accent if s > 0.5 else white, width=4)
        draw.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=white)
    elif kind == "fastapi":
        # Circle + bolt
        draw.ellipse((cx - r * 0.65, cy - r * 0.65, cx + r * 0.65, cy + r * 0.65), outline=accent, width=5)
        draw.polygon([
            (cx + r * 0.08, cy - r * 0.42), (cx - r * 0.24, cy + r * 0.05),
            (cx + r * 0.04, cy + r * 0.05), (cx - r * 0.08, cy + r * 0.42),
            (cx + r * 0.24, cy - r * 0.05), (cx - r * 0.04, cy - r * 0.05),
        ], fill=white)
    elif kind == "nextjs":
        # Geometric N monogram inside ring
        draw.ellipse((cx - r * 0.66, cy - r * 0.66, cx + r * 0.66, cy + r * 0.66), outline=white, width=4)
        draw.line([(cx - r * 0.28, cy + r * 0.34), (cx - r * 0.28, cy - r * 0.34),
                   (cx + r * 0.32, cy + r * 0.38), (cx + r * 0.28, cy - r * 0.34)], fill=accent, width=5)
    elif kind == "postgres":
        # Database cylinder stack
        for dy in (-r * 0.38, 0, r * 0.38):
            draw.ellipse((cx - r * 0.58, cy + dy - r * 0.16, cx + r * 0.58, cy + dy + r * 0.16), outline=white if dy != -r * 0.38 else accent, width=4)
        draw.line((cx - r * 0.58, cy - r * 0.38, cx - r * 0.58, cy + r * 0.38), fill=white, width=4)
        draw.line((cx + r * 0.58, cy - r * 0.38, cx + r * 0.58, cy + r * 0.38), fill=white, width=4)
    elif kind == "redis":
        # Stacked isometric diamonds (cache / queue)
        for idx, dy in enumerate((-r * 0.34, 0, r * 0.34)):
            pts = [(cx, cy + dy - r * 0.24), (cx + r * 0.68, cy + dy), (cx, cy + dy + r * 0.24), (cx - r * 0.68, cy + dy)]
            draw.polygon(pts, outline=accent if idx == 0 else white, width=4)
    elif kind == "aws":
        # Cloud arc + smile arrow
        draw.arc((cx - r * 0.72, cy - r * 0.25, cx + r * 0.72, cy + r * 0.55), start=15, end=165, fill=accent, width=6)
        draw.arc((cx - r * 0.55, cy - r * 0.55, cx + r * 0.25, cy + r * 0.15), start=160, end=350, fill=white, width=4)
        draw.arc((cx - r * 0.10, cy - r * 0.45, cx + r * 0.55, cy + r * 0.15), start=180, end=20, fill=white, width=4)
    elif kind == "langsmith":
        # Telemetry scope / pulse waveform
        draw.rounded_rectangle((cx - r * 0.68, cy - r * 0.52, cx + r * 0.68, cy + r * 0.52), radius=10, outline=dim, width=3)
        pts = [
            (cx - r * 0.52, cy + r * 0.10),
            (cx - r * 0.22, cy + r * 0.10),
            (cx - r * 0.08, cy - r * 0.30),
            (cx + r * 0.10, cy + r * 0.32),
            (cx + r * 0.26, cy - r * 0.10),
            (cx + r * 0.52, cy - r * 0.10),
        ]
        draw.line(pts, fill=accent, width=5)


def make_tool_logos(fonts: dict[str, Path]) -> None:
    """Create 12 transparent PNG badges for Scene 2 procedural 3D stack cards."""
    specs = [
        ("llamaindex", "LlamaIndex", "RAG · INDEX", (255, 118, 86, 255)),
        ("langgraph", "LangGraph", "AGENTS", (245, 92, 72, 255)),
        ("claude", "Anthropic", "CLAUDE · MCP", (244, 108, 72, 255)),
        ("openai", "OpenAI", "GPT-4O · EVAL", (235, 235, 235, 255)),
        ("vllm", "vLLM · LoRA", "LLAMA 3 · PEFT", (255, 165, 92, 255)),
        ("pinecone", "Pinecone", "HYBRID · BM25", (120, 212, 255, 255)),
        ("fastapi", "FastAPI", "PYTHON · GRPC", (96, 214, 178, 255)),
        ("nextjs", "Next.js", "REACT · TS", (235, 235, 235, 255)),
        ("postgres", "PostgreSQL", "PGVECTOR · KAFKA", (130, 185, 255, 255)),
        ("redis", "Redis", "BULLMQ · PUBSUB", (255, 86, 76, 255)),
        ("aws", "AWS · K8s", "ECS · DOCKER", (255, 172, 82, 255)),
        ("langsmith", "LangSmith", "OTEL · PHOENIX", (255, 128, 96, 255)),
    ]
    title_font = ImageFont.truetype(str(fonts["oswald-700"]), 40)
    sub_font = ImageFont.truetype(str(fonts["oswald-500"]), 20)
    out_dir = ROOT / "public" / "tools"
    W, H = 300, 260
    for name, label, sub, accent in specs:
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        draw_emblem(d, name, W // 2, 86, 54, accent)
        tb = d.textbbox((0, 0), label, font=title_font)
        d.text(((W - (tb[2] - tb[0])) // 2 - tb[0], 158), label, fill=(246, 240, 234, 255), font=title_font)
        sb = d.textbbox((0, 0), sub, font=sub_font)
        d.text(((W - (sb[2] - sb[0])) // 2 - sb[0], 214), sub, fill=(195, 178, 168, 220), font=sub_font)
        img.save(out_dir / f"{name}.png", optimize=True)
    print("wrote 12 tool badges to public/tools/")


def make_year_thumbs(fonts: dict[str, Path]) -> None:
    """Create 6 atmospheric warm-amber 480x360 thumbnails for Scene 3 timeline."""
    specs = [
        (2021, "SYS // 01", "DOCKER · NGINX"),
        (2022, "RT // 02", "WS · REDIS"),
        (2023, "RAG // 03", "AWS · ROUTING"),
        (2024, "FT // 04", "QLORA · VLLM"),
        (2025, "IP // 05", "820M+ RECORDS"),
        (2026, "ARCH // 06", "AI SYSTEMS"),
    ]
    num_font = ImageFont.truetype(str(fonts["anton-400"]), 116)
    tag_font = ImageFont.truetype(str(fonts["oswald-500"]), 22)
    out_dir = ROOT / "public" / "years"
    W, H = 480, 360
    for idx, (yr, tag, sub) in enumerate(specs):
        img = Image.new("RGB", (W, H), (14, 9, 8))
        d = ImageDraw.Draw(img)
        # Warm amber glow core
        glow = Image.new("RGB", (W, H), (0, 0, 0))
        gd = ImageDraw.Draw(glow)
        cx = int(W * (0.28 + 0.09 * idx))
        cy = int(H * 0.45)
        for r, col in [(220, (70, 22, 10)), (140, (145, 48, 14)), (70, (235, 110, 32))]:
            gd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
        glow = glow.filter(ImageFilter.GaussianBlur(42))
        img = ImageChops.add(img, glow)
        d = ImageDraw.Draw(img)

        # Architectural grid lines
        for gx in range(24, W, 48):
            d.line((gx, 0, gx, H), fill=(46, 28, 20), width=1)
        for gy in range(24, H, 48):
            d.line((0, gy, W, gy), fill=(46, 28, 20), width=1)

        # Orbital arc
        d.arc((cx - 135, cy - 135, cx + 135, cy + 135), start=-35, end=195, fill=(255, 130, 56), width=2)
        d.arc((cx - 95, cy - 95, cx + 95, cy + 95), start=30, end=270, fill=(195, 72, 32), width=2)

        # Crisp year watermark & metadata
        yr_str = f"'{str(yr)[2:]}"
        yb = d.textbbox((0, 0), yr_str, font=num_font)
        d.text((W - (yb[2] - yb[0]) - 26, H - (yb[3] - yb[1]) - 36), yr_str, fill=(248, 226, 204), font=num_font)
        d.text((24, 22), tag, fill=(255, 162, 86), font=tag_font)
        d.text((24, H - 46), sub, fill=(210, 185, 165), font=tag_font)

        img.save(out_dir / f"{yr}.jpg", quality=86, optimize=True, progressive=True)
    print("wrote 6 year thumbnails to public/years/")


def make_project_cards(fonts: dict[str, Path]) -> None:
    """Create 12 2x-retina dark-glass rim-lit project showcase cards for Scene 4."""
    cards = [
        ("p01_timeless", 384, 273, "02 // PLATFORM", "Women's IP\nAlliance", "International IP community · Forums · Real-time DM", (235, 92, 68), "womensipalliance.com"),
        ("p02_game", 428, 269, "03 // LEGAL AI", "SallyIP\nWorkspace", "Verification-first AI research for IP law", (220, 86, 62), "sallyip.com"),
        ("p03_build", 471, 288, "01 // FLAGSHIP SCALE", "PatentMind\n820M+ Records", "Cross-jurisdictional IP search · 82+ countries", (245, 78, 52), "GLOBAL IP SEARCH"),
        ("p04_driven", 460, 377, "04 // AGENTIC RAG", "Production RAG &\nMulti-Agent", "Hybrid BM25 + Dense · LangGraph · -40% Hallucinations", (240, 128, 72), "LLAMAINDEX · LANGGRAPH"),
        ("p05_ideas", 232, 198, "05 // SAAS", "Social\nDaddy AI", "1,000+ accounts · BullMQ", (238, 124, 68), "ASYNC QUEUE"),
        ("p06_sound", 173, 203, "06 // COST", "Model\nRouter", "-35% inference spend", (228, 146, 92), "GPT-4O · CLAUDE"),
        ("p07_food", 211, 204, "07 // WEIGHTS", "QLoRA +\nvLLM", "Llama 3 8B on AWS", (245, 96, 66), "4-BIT PEFT"),
        ("p08_travel", 195, 206, "08 // SCALE", "Nexus\nTicketing", "Sub-100ms WebSockets", (128, 192, 240), "POSTGRES · REDIS"),
        ("p09_space", 231, 208, "09 // OPS", "Cloud &\nTelemetry", "AWS ECS · OTel · Grafana", (235, 134, 86), "LANGSMITH"),
        ("p10_play", 355, 242, "10 // SEARCH", "Semantic\nProperty AI", "Vector search & assistants · 15+ apps", (245, 118, 62), "EMBEDDINGS"),
        ("p11_cleaner", 345, 243, "11 // MATRIX", "8-Domain\nAI Stack", "LLM · Retrieval · Backend · Cloud · Eval", (156, 212, 148), "FULL-STACK"),
        ("p12_steps", 325, 234, "12 // CREDENTIALS", "B.Tech CSE &\nCertifications", "AWS · Hugging Face · DeepLearning.AI", (184, 216, 196), "2020 – 2026"),
    ]
    out_dir = ROOT / "public" / "projects"

    for cid, bw, bh, over, title, sub, accent, badge in cards:
        # 2x resolution for crisp retina rendering
        S = 2
        W, H = bw * S, bh * S
        pad = 22 * S
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))

        # Outer dark shadow/glow feather
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        gd.rounded_rectangle((pad - 6, pad - 6, W - pad + 6, H - pad + 6), radius=18 * S, fill=(0, 0, 0, 220))
        gd.rounded_rectangle((pad - 2, pad - 2, W - pad + 2, H - pad + 2), radius=16 * S, outline=(*accent, 115), width=4 * S)
        glow = glow.filter(ImageFilter.GaussianBlur(12 * S))
        img = Image.alpha_composite(img, glow)

        # Card body
        card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((pad, pad, W - pad, H - pad), radius=14 * S, fill=(10, 10, 12, 246), outline=(*accent, 210), width=max(2, int(1.6 * S)))

        # Subtle radial sheen on right bottom of card
        sheen = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sheen)
        sd.ellipse((W * 0.44, H * 0.38, W * 1.08, H * 1.18), fill=(*accent, 42))
        sd.arc((W * 0.48, H * 0.42, W * 1.04, H * 1.12), start=175, end=275, fill=(*accent, 210), width=3 * S)
        sheen = sheen.filter(ImageFilter.GaussianBlur(1.5 * S))
        # Mask sheen to card interior
        card_mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(card_mask).rounded_rectangle((pad + 2, pad + 2, W - pad - 2, H - pad - 2), radius=13 * S, fill=255)
        sheen.putalpha(ImageChops.multiply(sheen.split()[3], card_mask))
        card = Image.alpha_composite(card, sheen)

        # Typography scaled to card width
        compact = bw < 250
        over_sz = (10 if compact else 11) * S
        title_sz = (24 if compact else (34 if bw >= 450 else 28)) * S
        sub_sz = (11 if compact else 13) * S
        badge_sz = (9 if compact else 10) * S

        f_over = ImageFont.truetype(str(fonts["oswald-500"]), over_sz)
        f_title = ImageFont.truetype(str(fonts["bodonimoda-400"]), title_sz)
        f_sub = ImageFont.truetype(str(fonts["oswald-500"]), sub_sz)
        f_badge = ImageFont.truetype(str(fonts["oswald-700"]), badge_sz)

        td = ImageDraw.Draw(card)
        ix = pad + (16 if compact else 24) * S
        iy = pad + (14 if compact else 20) * S

        # Red dot + overline
        td.ellipse((ix, iy + 3 * S, ix + 6 * S, iy + 9 * S), fill=(*accent, 255))
        td.text((ix + 11 * S, iy - 1 * S), over, fill=(195, 185, 178, 225), font=f_over)

        # Top-right badge on wider cards
        if not compact:
            bb = td.textbbox((0, 0), badge, font=f_badge)
            bw_px = (bb[2] - bb[0]) + 14 * S
            bh_px = (bb[3] - bb[1]) + 8 * S
            bx = W - pad - 18 * S - bw_px
            by = iy - 2 * S
            td.rounded_rectangle((bx, by, bx + bw_px, by + bh_px), radius=bh_px // 2, fill=(242, 238, 234, 240))
            td.text((bx + 7 * S, by + 3 * S - bb[1]), badge, fill=(14, 12, 12, 255), font=f_badge)

        # Main serif title
        ty = iy + (24 if compact else 34) * S
        td.multiline_text((ix, ty), title, fill=(245, 240, 235, 255), font=f_title, spacing=4 * S)

        # Subtitle & Explore pill
        t_box = td.multiline_textbbox((ix, ty), title, font=f_title, spacing=4 * S)
        sy = t_box[3] + (10 if compact else 14) * S
        td.text((ix, sy), sub, fill=(182, 176, 172, 225), font=f_sub)

        if not compact:
            py = H - pad - 34 * S
            td.rounded_rectangle((ix, py, ix + 78 * S, py + 20 * S), radius=10 * S, outline=(*accent, 190), width=max(2, int(1.2 * S)))
            td.text((ix + 13 * S, py + 4 * S), "INSPECT ->", fill=(242, 232, 224, 240), font=f_badge)

        img = Image.alpha_composite(img, card)
        img.save(out_dir / f"{cid}.png", optimize=True)
    print("wrote 12 project cards to public/projects/")


def main() -> None:
    fonts = load_woff2_fonts()
    make_finale_plate(fonts)
    make_tool_logos(fonts)
    make_year_thumbs(fonts)
    make_project_cards(fonts)


if __name__ == "__main__":
    main()
