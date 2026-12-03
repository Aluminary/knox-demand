"""
Generate decorative PNG images to replace block SVG shapes.
Creates professional gradient images with simple icons for each site category.
"""
import os
from PIL import Image, ImageDraw, ImageFilter

out_dir = "/c/Users/Nathans first comput/knox/content/img"
os.makedirs(out_dir, exist_ok=True)

def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

palettes = [
    ("#1a3a5c", "#2e8b57"),
    ("#2d1b4e", "#6a1b9a"),
    ("#1b4f8a", "#e8560f"),
    ("#2e7d32", "#fbc02d"),
    ("#004e8c", "#0070ba"),
    ("#4a148c", "#7b1fa2"),
    ("#00695c", "#004e8c"),
    ("#33691e", "#fbc02d"),
    ("#004ba0", "#ff6f00"),
    ("#283593", "#3f51b5"),
]

def make_image(name, palette_idx, icon_name, icon_label, size=400):
    palette = palettes[palette_idx % len(palettes)]
    bg1 = hex_to_rgb(palette[0])
    bg2 = hex_to_rgb(palette[1])
    
    img = Image.new("RGB", (size, size), bg1)
    draw = ImageDraw.Draw(img)
    
    for y in range(size):
        t = y / size
        r = int(bg1[0] + (bg2[0] - bg1[0]) * t)
        g = int(bg1[1] + (bg2[1] - bg1[1]) * t)
        b = int(bg1[2] + (bg2[2] - bg1[2]) * t)
        for x in range(size):
            draw.point((x, y), fill=(r, g, b))
    
    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    for i in range(8):
        alpha = int(40 * (1 - i / 8))
        glow_draw.ellipse([i, i, size - i, size - i], fill=(255, 255, 255, alpha))
    glow = glow.filter(ImageFilter.GaussianBlur(60))
    img.paste(glow, (0, 0), glow)
    
    cx = cy = size // 2
    accent = hex_to_rgb(palette[0])
    
    if icon_name == "home":
        draw.polygon([(cx-100, cy-80), (cx+100, cy-80), (cx, cy+80)], fill=accent)
        draw.rectangle([cx-50, cy-80, cx+50, cy+80], fill=hex_to_rgb("#ffffff"))
    elif icon_name == "plumbing":
        draw.ellipse([cx-70, cy-70, cx+70, cy+70], fill=accent)
        draw.line([(cx, cy+70), (cx, cy+140)], fill=accent, width=16)
        draw.line([(cx-40, cy+140), (cx+40, cy+140)], fill=accent, width=8)
    elif icon_name == "electrical":
        draw.polygon([(cx-100, cy-50), (cx+100, cy+30), (cx-40, cy+60)], fill=accent)
    elif icon_name == "hvac":
        draw.ellipse([cx-80, cy-80, cx+80, cy+80], fill=accent)
        draw.line([(cx, cy-80), (cx, cy-140)], fill=hex_to_rgb("#ffffff"), width=8)
        draw.line([(cx, cy+80), (cx, cy+140)], fill=hex_to_rgb("#ffffff"), width=8)
    elif icon_name == "foundation":
        draw.polygon([(cx-100, cy-70), (cx+100, cy-70), (cx, cy+80)], fill=accent)
        draw.rectangle([cx-120, cy+20, cx+120, cy+90], fill=hex_to_rgb("#ffffff"))
    elif icon_name == "roofing":
        draw.polygon([(cx-130, cy-50), (cx+130, cy-50), (cx, cy+100)], fill=accent)
    elif icon_name == "kitchen":
        draw.ellipse([cx-60, cy-60, cx+60, cy+60], fill=accent)
        draw.line([(cx, cy+60), (cx, cy+160)], fill=accent, width=14)
        draw.line([(cx-40, cy+160), (cx+40, cy+160)], fill=accent, width=8)
        draw.rounded_rectangle([cx-140, cy+100, cx+140, cy+190], radius=20, fill=hex_to_rgb("#ffffff"))
    elif icon_name == "garden":
        draw.ellipse([cx-90, cy-50, cx+90, cy+90], fill=accent)
        draw.line([(cx, cy+90), (cx, cy+180)], fill=accent, width=10)
    elif icon_name == "safety":
        draw.arc([cx-130, cy-130, cx+130, cy+130], 0, 180, fill=accent, width=20)
        draw.line([(cx, cy-70), (cx, cy-10)], fill=hex_to_rgb("#ffffff"), width=8)
        draw.ellipse([cx-15, cy+10, cx+15, cy+35], fill=accent)
    elif icon_name == "diy":
        draw.line([(cx-100, cy+50), (cx-40, cy-30)], fill=accent, width=16)
        draw.line([(cx-40, cy-30), (cx+120, cy-30)], fill=accent, width=16)
        draw.ellipse([cx+70, cy-60, cx+120, cy-10], fill=hex_to_rgb("#ffffff"))
    elif icon_name == "interior":
        draw.rectangle([cx-100, cy-100, cx+100, cy+100], fill=accent)
        draw.line([(cx, cy-100), (cx, cy+100)], fill=hex_to_rgb("#ffffff"), width=6)
        draw.line([(cx-100, cy), (cx+100, cy)], fill=hex_to_rgb("#ffffff"), width=6)
    elif icon_name == "exterior":
        draw.polygon([(cx-130, cy-80), (cx+130, cy-80), (cx, cy+100)], fill=accent)
        draw.rectangle([cx-70, cy-80, cx+70, cy+100], fill=hex_to_rgb("#ffffff"))
    elif icon_name == "appliance":
        draw.rounded_rectangle([cx-120, cy-60, cx+120, cy+140], radius=20, fill=accent)
        draw.rectangle([cx-50, cy+20, cx+50, cy+80], fill=hex_to_rgb("#ffffff"))
    elif icon_name == "cleaning":
        draw.ellipse([cx-60, cy-60, cx+60, cy+60], fill=accent)
        draw.line([(cx, cy+60), (cx, cy+160)], fill=accent, width=14)
        draw.line([(cx-40, cy+160), (cx+40, cy+160)], fill=accent, width=8)
        draw.polygon([(cx-30, cy+160), (cx+30, cy+160), (cx, cy+200)], fill=accent)
    elif icon_name == "lighting":
        draw.ellipse([cx-80, cy-80, cx+80, cy+80], fill=accent)
        draw.line([(cx, cy+80), (cx, cy+170)], fill=accent, width=10)
        draw.ellipse([cx-30, cy+110, cx+30, cy+160], fill=hex_to_rgb("#ffffff"))
    elif icon_name == "energy":
        draw.ellipse([cx-80, cy-80, cx+80, cy+80], fill=accent)
        draw.line([(cx, cy+80), (cx+50, cy+170)], fill=accent, width=10)
        draw.line([(cx, cy+80), (cx-50, cy+170)], fill=accent, width=10)
    elif icon_name == "pest":
        draw.ellipse([cx-80, cy-50, cx+80, cy+90], fill=accent)
        draw.line([(cx, cy+90), (cx, cy+160)], fill=accent, width=12)
        draw.ellipse([cx-25, cy+120, cx+25, cy+160], fill=hex_to_rgb("#ffffff"))
    elif icon_name == "smart":
        draw.rectangle([cx-90, cy-90, cx+90, cy+90], fill=accent)
        draw.line([(cx, cy-90), (cx, cy-150)], fill=hex_to_rgb("#ffffff"), width=6)
    elif icon_name == "budget":
        draw.rounded_rectangle([cx-100, cy-90, cx+100, cy+140], radius=30, fill=accent)
        draw.line([(cx-60, cy-40), (cx+60, cy-40)], fill=hex_to_rgb("#ffffff"), width=8)
    elif icon_name == "structure":
        draw.polygon([(cx-90, cy-80), (cx+90, cy-80), (cx, cy+100)], fill=accent)
        draw.rectangle([cx-120, cy+20, cx+120, cy+120], fill=hex_to_rgb("#ffffff"))
    elif icon_name == "climate":
        draw.ellipse([cx-70, cy-70, cx+70, cy+70], fill=accent)
        draw.line([(cx, cy+70), (cx, cy+150)], fill=accent, width=10)
        draw.arc([cx-60, cy+100, cx+60, cy+140], 0, 180, fill=hex_to_rgb("#ffffff"), width=8)
    elif icon_name == "repair":
        draw.line([(cx-90, cy+40), (cx+30, cy-40)], fill=accent, width=16)
        draw.line([(cx+30, cy-40), (cx+150, cy-40)], fill=accent, width=16)
        draw.ellipse([cx+110, cy-90, cx+150, cy-20], fill=hex_to_rgb("#ffffff"))
    elif icon_name == "service":
        draw.line([(cx-110, cy+30), (cx+50, cy-60)], fill=accent, width=16)
        draw.line([(cx+50, cy-60), (cx+180, cy-20)], fill=accent, width=16)
    elif icon_name == "maintenance":
        draw.line([(cx-80, cy+40), (cx+30, cy-50)], fill=accent, width=14)
        draw.line([(cx+30, cy-50), (cx+130, cy-50)], fill=accent, width=14)
        draw.ellipse([cx+100, cy-100, cx+130, cy-50], fill=hex_to_rgb("#ffffff"))
    elif icon_name == "insurance":
        draw.arc([cx-110, cy-110, cx+110, cy+110], 0, 180, fill=accent, width=18)
        draw.line([(cx, cy-70), (cx, cy-5)], fill=hex_to_rgb("#ffffff"), width=8)
        draw.line([(cx, cy-5), (cx+80, cy+50)], fill=hex_to_rgb("#ffffff"), width=8)
    elif icon_name == "community":
        draw.ellipse([cx-110, cy-60, cx-40, cy+80], fill=accent)
        draw.ellipse([cx+40, cy-60, cx+110, cy+80], fill=accent)
        draw.line([(cx-40, cy+30), (cx+40, cy+30)], fill=hex_to_rgb("#ffffff"), width=6)
    elif icon_name == "research":
        draw.ellipse([cx-80, cy-80, cx+80, cy+80], fill=accent)
        draw.line([(cx, cy), (cx, cy-160)], fill=accent, width=6)
        draw.ellipse([cx-30, cy-130, cx+30, cy-110], fill=hex_to_rgb("#ffffff"))
    elif icon_name == "education":
        draw.polygon([(cx-120, cy-40), (cx-40, cy-40), (cx-80, cy+160)], fill=accent)
        draw.polygon([(cx+40, cy-40), (cx+120, cy-40), (cx+80, cy+160)], fill=accent)
        draw.line([(cx-80, cy+160), (cx+80, cy+160)], fill=hex_to_rgb("#ffffff"), width=6)
    elif icon_name == "home":
        draw.polygon([(cx-100, cy-70), (cx+100, cy-70), (cx, cy+80)], fill=accent)
        draw.rectangle([cx-50, cy-70, cx+50, cy+80], fill=hex_to_rgb("#ffffff"))
    else:
        draw.rectangle([(0, 0), (size, size)], fill=accent)
    
    draw.rectangle([(0, 0), (size-1, size-1)], outline=(255, 255, 255, 40), width=2)
    return img

generators = {
    "home": ("home", "Home"), "plumbing": ("plumbing", "Plumbing"),
    "electrical": ("electrical", "Electrical"), "hvac": ("hvac", "HVAC"),
    "foundation": ("foundation", "Foundation"), "roofing": ("roofing", "Roofing"),
    "kitchen": ("kitchen", "Kitchen"), "garden": ("garden", "Garden"),
    "safety": ("safety", "Safety"), "diy": ("diy", "DIY"),
    "interior": ("interior", "Interior"), "exterior": ("exterior", "Exterior"),
    "appliance": ("appliance", "Appliance"), "cleaning": ("cleaning", "Cleaning"),
    "lighting": ("lighting", "Lighting"), "energy": ("energy", "Energy"),
    "pest": ("pest", "Pest"), "smart": ("smart", "Smart Home"),
    "budget": ("budget", "Budget"), "structure": ("structure", "Structure"),
    "climate": ("climate", "Climate"), "repair": ("repair", "Repair"),
    "service": ("service", "Service"), "maintenance": ("maintenance", "Maintenance"),
    "insurance": ("insurance", "Insurance"), "community": ("community", "Community"),
    "research": ("research", "Research"), "education": ("education", "Education"),
}

for key, (icon_name, label) in generators.items():
    pidx = abs(hash(key)) % len(palettes)
    img = make_image(f"img-{key}.png", pidx, icon_name, label, 400)
    img.save(os.path.join(out_dir, f"img-{key}.png"))
    print(f"  Created img-{key}.png")

print(f"\nTotal: {len(generators)} images created")
