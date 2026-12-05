"""
Generate proper decorative PNG images for Knox Demand pages.
Creates category-themed illustrations (no more block/shape placeholders).
"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = "content"
os.makedirs(OUT_DIR, exist_ok=True)

# Category -> (filename, base colors, theme)
CATEGORIES = {
    "home":      ("img-home.png",      (30, 58, 95),    (147, 197, 253), "house"),
    "appliance": ("img-appliance.png", (55, 65, 81),    (209, 213, 219), "appliance"),
    "kitchen":   ("img-kitchen.png",   (194, 65, 12),   (252, 211, 77),  "kitchen"),
    "hvac":      ("img-hvac.png",      (14, 116, 144),  (125, 211, 252), "snowflake"),
    "electrical":("img-electrical.png",(120, 53, 15),   (253, 224, 71),  "bolt"),
    "plumbing":  ("img-plumbing.png",  (21, 94, 137),   (125, 211, 252), "droplet"),
    "roofing":   ("img-roofing.png",   (120, 53, 15),   (252, 186, 36),  "roof"),
    "exterior":  ("img-exterior.png",  (47, 84, 46),    (134, 239, 172), "house"),
    "interior":  ("img-interior.png",  (71, 58, 42),    (222, 184, 135), "sofa"),
    "diy":       ("img-diy.png",       (89, 66, 30),    (217, 179, 128), "wrench"),
    "service":   ("img-service.png",   (30, 64, 175),   (147, 197, 253), "tool"),
    "pest":      ("img-pest.png",      (75, 82, 29),    (202, 212, 153),"bug"),
    "garden":    ("img-garden.png",    (22, 101, 52),   (134, 239, 172),"leaf"),
    "safety":    ("img-safety.png",    (180, 38, 38),   (252, 165, 165), "shield"),
    "lighting":  ("img-lighting.png",  (120, 53, 15),   (253, 224, 71),  "bulb"),
    "energy":    ("img-energy.png",    (21, 94, 137),   (125, 211, 252),"bolt"),
    "smart":     ("img-smart.png",     (49, 46, 129),   (165, 180, 252), "chip"),
    "cleaning":  ("img-cleaning.png",  (13, 148, 136),  (94, 234, 212),  "spray"),
    "dryer":     ("img-dryer.png",     (55, 65, 81),    (209, 213, 219), "dryer"),
    "plumbing2": ("img-plumbing.png",  (21, 94, 137),   (125, 211, 252), "droplet"),
}

def get_font(size):
    for path in [
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibri.ttf",
    ]:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()

def create_icon(draw, kind, cx, cy, r, color, bg_color):
    """Draw a simple icon centered at (cx, cy)."""
    white = (255, 255, 255)
    if kind == "house":
        # House shape
        draw.polygon([(cx - r*0.7, cy - r*0.1), (cx, cy - r*0.8), (cx + r*0.7, cy - r*0.1)], fill=white)
        draw.rectangle([cx - r*0.5, cy - r*0.1, cx + r*0.5, cy + r*0.7], fill=white)
        draw.rectangle([cx - r*0.15, cy + r*0.1, cx + r*0.15, cy + r*0.7], fill=color)
        draw.rectangle([cx - r*0.45, cy + r*0.25, cx - r*0.1, cy + r*0.6], fill=color)
        draw.rectangle([cx + r*0.1, cy + r*0.25, cx + r*0.45, cy + r*0.6], fill=color)
    elif kind == "appliance":
        # Refrigerator
        draw.rounded_rectangle([cx - r*0.6, cy - r*0.9, cx + r*0.6, cy + r*0.9], radius=10, fill=white)
        draw.rectangle([cx - r*0.45, cy - r*0.7, cx + r*0.45, cy + r*0.7], fill=color, outline=white, width=4)
        draw.rectangle([cx - r*0.2, cy - r*0.5, cx - r*0.05, cy - r*0.4], fill=white)
        draw.rectangle([cx - r*0.2, cy + r*0.1, cx - r*0.05, cy + r*0.2], fill=white)
    elif kind == "kitchen":
        # Faucet
        draw.rounded_rectangle([cx - r*0.15, cy - r*0.8, cx + r*0.15, cy + r*0.2], radius=5, fill=white)
        draw.arc([cx - r*0.5, cy - r*0.9, cx + r*0.5, cy - r*0.3], 180, 360, fill=white, width=8)
        draw.rounded_rectangle([cx - r*0.6, cy - r*0.75, cx - r*0.15, cy - r*0.6], radius=3, fill=white)
        draw.rounded_rectangle([cx + r*0.15, cy - r*0.75, cx + r*0.6, cy - r*0.6], radius=3, fill=white)
        draw.rectangle([cx - r*0.15, cy + r*0.2, cx + r*0.15, cy + r*0.8], fill=white)
        draw.rectangle([cx - r*0.6, cy + r*0.7, cx + r*0.6, cy + r*0.85], fill=white)
    elif kind == "snowflake":
        # HVAC / snowflake
        import math
        for angle in range(0, 360, 60):
            rad = math.radians(angle)
            x2 = cx + r * 0.7 * math.cos(rad)
            y2 = cy + r * 0.7 * math.sin(rad)
            draw.line([(cx, cy), (x2, y2)], fill=white, width=8)
            # branches
            for ba in [angle - 30, angle + 30]:
                bra = math.radians(ba)
                draw.line([(x2, y2), (x2 - r*0.25*math.cos(bra), y2 - r*0.25*math.sin(bra))], fill=white, width=6)
        draw.ellipse([cx - r*0.15, cy - r*0.15, cx + r*0.15, cy + r*0.15], fill=color)
    elif kind == "bolt":
        # Lightning bolt
        pts = [(cx + r*0.25, cy - r*0.9), (cx - r*0.35, cy + r*0.1), (cx - r*0.05, cy + r*0.1), (cx - r*0.25, cy + r*0.9), (cx + r*0.35, cy - r*0.1), (cx + r*0.05, cy - r*0.1)]
        draw.polygon(pts, fill=white)
    elif kind == "droplet":
        # Water drop
        draw.ellipse([cx - r*0.45, cy - r*0.3, cx + r*0.45, cy + r*0.5], fill=white)
        draw.pieslice([cx - r*0.45, cy - r*0.55, cx + r*0.45, cy + r*0.35], 180, 360, fill=white)
        draw.ellipse([cx - r*0.15, cy + r*0.05, cx + r*0.15, cy + r*0.35], fill=color)
    elif kind == "roof":
        # Roof / house roof
        draw.polygon([(cx - r*0.9, cy + r*0.2), (cx, cy - r*0.9), (cx + r*0.9, cy + r*0.2)], fill=white)
        draw.rectangle([cx - r*0.7, cy + r*0.2, cx + r*0.7, cy + r*0.8], fill=color)
        draw.rectangle([cx - r*0.2, cy + r*0.35, cx + r*0.2, cy + r*0.8], fill=white)
    elif kind == "sofa":
        # Sofa
        draw.rounded_rectangle([cx - r*0.9, cy - r*0.2, cx + r*0.9, cy + r*0.7], radius=15, fill=white)
        draw.rounded_rectangle([cx - r*0.9, cy - r*0.7, cx - r*0.5, cy + r*0.2], radius=10, fill=white)
        draw.rounded_rectangle([cx + r*0.5, cy - r*0.7, cx + r*0.9, cy + r*0.2], radius=10, fill=white)
        draw.rounded_rectangle([cx - r*0.4, cy - r*0.9, cx + r*0.4, cy - r*0.3], radius=8, fill=white)
        draw.rectangle([cx - r*0.6, cy + r*0.2, cx - r*0.3, cy + r*0.85], fill=white)
        draw.rectangle([cx + r*0.3, cy + r*0.2, cx + r*0.6, cy + r*0.85], fill=white)
    elif kind == "wrench":
        # Wrench
        draw.ellipse([cx - r*0.4, cy - r*0.4, cx + r*0.4, cy + r*0.4], outline=white, width=12)
        draw.rectangle([cx - r*0.1, cy - r*0.1, cx + r*0.1, cy + r*0.1], fill=white)
        draw.line([(cx, cy + r*0.1), (cx, cy + r*0.85)], fill=white, width=12)
        draw.polygon([(cx - r*0.25, cy + r*0.85), (cx + r*0.25, cy + r*0.85), (cx + r*0.35, cy + r*1.05), (cx - r*0.35, cy + r*1.05)], fill=white)
    elif kind == "tool":
        # Wrench/tool
        draw.ellipse([cx - r*0.45, cy - r*0.5, cx + r*0.15, cy + r*0.2], outline=white, width=10)
        draw.line([(cx + r*0.05, cy + r*0.05), (cx + r*0.8, cy + r*0.8)], fill=white, width=12)
    elif kind == "bug":
        # Bug
        draw.ellipse([cx - r*0.15, cy - r*0.2, cx + r*0.15, cy + r*0.4], fill=white)
        draw.ellipse([cx - r*0.45, cy - r*0.35, cx - r*0.15, cy - r*0.15], fill=color)
        draw.ellipse([cx + r*0.15, cy - r*0.35, cx + r*0.45, cy - r*0.15], fill=color)
        draw.line([(cx, cy - r*0.2), (cx - r*0.2, cy - r*0.5)], fill=white, width=4)
        draw.line([(cx, cy - r*0.2), (cx + r*0.2, cy - r*0.5)], fill=white, width=4)
        draw.ellipse([cx - r*0.05, cy - r*0.55, cx + r*0.05, cy - r*0.45], fill=white)
    elif kind == "leaf":
        # Leaf
        import math
        draw.ellipse([cx - r*0.8, cy - r*0.3, cx + r*0.2, cy + r*0.4], fill=white)
        draw.line([(cx - r*0.6, cy + r*0.1), (cx + r*0.1, cy - r*0.2)], fill=color, width=4)
    elif kind == "shield":
        # Shield
        draw.polygon([(cx, cy - r*0.9), (cx + r*0.7, cy - r*0.5), (cx + r*0.7, cy + r*0.1), (cx, cy + r*0.9), (cx - r*0.7, cy + r*0.1), (cx - r*0.7, cy - r*0.5)], fill=white)
        draw.line([(cx - r*0.3, cy), (cx - r*0.1, cy + r*0.25)], fill=color, width=8)
        draw.line([(cx - r*0.1, cy + r*0.25), (cx + r*0.35, cy - r*0.25)], fill=color, width=8)
    elif kind == "bulb":
        # Light bulb
        draw.ellipse([cx - r*0.5, cy - r*0.8, cx + r*0.5, cy + r*0.2], fill=white)
        draw.rectangle([cx - r*0.25, cy + r*0.2, cx + r*0.25, cy + r*0.5], fill=white)
        draw.rectangle([cx - r*0.3, cy + r*0.5, cx + r*0.3, cy + r*0.65], fill=white)
    elif kind == "chip":
        # Chip / smart
        draw.rounded_rectangle([cx - r*0.6, cy - r*0.6, cx + r*0.6, cy + r*0.6], radius=8, fill=white)
        draw.rectangle([cx - r*0.35, cy - r*0.35, cx + r*0.35, cy + r*0.35], fill=color)
        for dx in [-0.75, -0.5, 0.5, 0.75]:
            draw.rectangle([cx - r*0.05, cy - r*0.85 + (dx*20 if dx<0 else -20), cx + r*0.05, cy - r*0.75 + (dx*20 if dx<0 else -20)], fill=white)
        for dy in [-0.75, -0.5, 0.5, 0.75]:
            draw.rectangle([cx - r*0.85 + (dy*20 if dy<0 else -20), cy - r*0.05, cx - r*0.75 + (dy*20 if dy<0 else -20), cy + r*0.05], fill=white)
            draw.rectangle([cx + r*0.75 - (dy*20 if dy<0 else -20), cy - r*0.05, cx + r*0.85 - (dy*20 if dy<0 else -20), cy + r*0.05], fill=white)
    elif kind == "spray":
        # Cleaning spray
        draw.rounded_rectangle([cx - r*0.3, cy - r*0.5, cx + r*0.3, cy + r*0.7], radius=8, fill=white)
        draw.rounded_rectangle([cx - r*0.2, cy - r*0.9, cx + r*0.2, cy - r*0.5], radius=4, fill=color)
        draw.rectangle([cx - r*0.1, cy - r*0.65, cx + r*0.1, cy - r*0.45], fill=color)
        draw.ellipse([cx - r*0.1, cy - r*1.1, cx + r*0.1, cy - r*0.9], fill=white)
    elif kind == "dryer":
        # Dryer
        draw.rounded_rectangle([cx - r*0.7, cy - r*0.8, cx + r*0.7, cy + r*0.8], radius=20, fill=white)
        draw.rounded_rectangle([cx - r*0.5, cy - r*0.6, cx + r*0.5, cy + r*0.6], radius=12, fill=color)
        draw.ellipse([cx - r*0.25, cy - r*0.25, cx + r*0.25, cy + r*0.25], fill=white)
        draw.ellipse([cx - r*0.08, cy - r*0.08, cx + r*0.08, cy + r*0.08], fill=color)
        draw.rectangle([cx - r*0.7, cy + r*0.75, cx + r*0.7, cy + r*0.9], fill=color)
    elif kind == "plumbing":
        # Pipe / droplet
        draw.rounded_rectangle([cx - r*0.8, cy - r*0.2, cx + r*0.8, cy + r*0.15], radius=8, fill=white)
        draw.rounded_rectangle([cx - r*0.8, cy - r*0.1, cx + r*0.8, cy + r*0.2], radius=6, fill=color)
        draw.ellipse([cx - r*0.3, cy - r*0.5, cx - r*0.1, cy - r*0.3], fill=color)
        draw.ellipse([cx + r*0.1, cy - r*0.5, cx + r*0.3, cy - r*0.3], fill=color)
    elif kind == "appliance2":
        # Washing machine
        draw.rounded_rectangle([cx - r*0.6, cy - r*0.8, cx + r*0.6, cy + r*0.8], radius=12, fill=white)
        draw.rounded_rectangle([cx - r*0.45, cy - r*0.65, cx + r*0.45, cy + r*0.15], radius=8, fill=color)
        draw.ellipse([cx - r*0.25, cy - r*0.35, cx + r*0.25, cy + r*0.05], fill=white)
        draw.rounded_rectangle([cx - r*0.4, cy + r*0.35, cx + r*0.4, cy + r*0.7], radius=6, fill=color)

def make_image(category_key, width=800, height=400):
    """Create a decorative category image."""
    fname, base_color, accent, icon_type = CATEGORIES.get(category_key, CATEGORIES["home"])
    img = Image.new("RGB", (width, height), base_color)
    draw = ImageDraw.Draw(img)

    # Gradient background
    for y in range(height):
        ratio = y / height
        r = int(base_color[0] + (accent[0] - base_color[0]) * ratio * 0.4)
        g = int(base_color[1] + (accent[1] - base_color[1]) * ratio * 0.4)
        b = int(base_color[2] + (accent[2] - base_color[2]) * ratio * 0.4)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    # Decorative circles
    for i, (cx, cy, r, alpha) in enumerate([
        (width - 100, 80, 120, 40),
        (100, height - 80, 90, 30),
        (width - 250, height - 60, 60, 25),
    ]):
        overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        odraw = ImageDraw.Draw(overlay)
        odraw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=accent + (alpha,))
        img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
        draw = ImageDraw.Draw(img)

    # Icon in a circle
    icon_circle_r = 90
    icon_cx, icon_cy = width // 2, height // 2 - 20
    draw.ellipse([icon_cx - icon_circle_r, icon_cy - icon_circle_r, icon_cx + icon_circle_r, icon_cy + icon_circle_r], fill=(255, 255, 255, 220))
    # Re-draw on RGB - use a solid circle
    img = Image.new("RGB", (width, height), base_color)
    draw = ImageDraw.Draw(img)
    for y in range(height):
        ratio = y / height
        r = int(base_color[0] + (accent[0] - base_color[0]) * ratio * 0.4)
        g = int(base_color[1] + (accent[1] - base_color[1]) * ratio * 0.4)
        b = int(base_color[2] + (accent[2] - base_color[2]) * ratio * 0.4)
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    draw.ellipse([icon_cx - icon_circle_r, icon_cy - icon_circle_r, icon_cx + icon_circle_r, icon_cy + icon_circle_r], fill=(255, 255, 255))
    create_icon(draw, icon_type, icon_cx, icon_cy + 10, 55, base_color, accent)

    # Bottom text
    font = get_font(28)
    try:
        bbox = draw.textbbox((0, 0), category_key.upper(), font=font)
        tw = bbox[2] - bbox[0]
    except Exception:
        tw = 150
    draw.text(((width - tw) // 2, height - 55), category_key.upper(), fill=(255, 255, 255), font=font)

    path = os.path.join(OUT_DIR, fname)
    img.save(path, "PNG")
    return path, fname

# Generate all unique category images
generated = []
seen = set()
for key in CATEGORIES:
    fname = CATEGORIES[key][0]
    if fname in seen:
        continue
    seen.add(fname)
    path, name = make_image(key)
    generated.append(path)
    print(f"Generated: {path}")

print(f"\nTotal generated: {len(generated)}")
