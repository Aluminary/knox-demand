"""
Generate decorative PNG images to replace the block SVG shapes.
Creates professional gradient images with simple thematic icons.
"""
import os
from PIL import Image, ImageDraw, ImageFilter

out_dir = "/c/Users/Nathans first comput/knox/content/img"
os.makedirs(out_dir, exist_ok=True)

# Color palettes for gradients
palettes = [
    ("#1f4e79", "#2e7d32"),      # navy to green
    ("#1f4e79", "#c84a0e"),      # navy to orange
    ("#2e7d32", "#c84a0e"),      # green to orange
    ("#7b1fa2", "#1f4e79"),      # purple to navy
    ("#00838f", "#1f4e79"),      # teal to navy
    ("#e8560f", "#1f4e79"),      # orange to navy
    ("#004e8c", "#2e7d32"),      # blue to green
    ("#6a1b9a", "#004e8c"),      # purple to blue
    ("#00695c", "#1f4e79"),      # teal to navy
    ("#d81b60", "#e8560f"),      # pink to orange
    ("#388e3c", "#7b1fa2"),      # green to purple
    ("#006064", "#2e7d32"),      # dark teal to green
]

# Simple icon drawings using PIL
def draw_icon(draw, icon_name, cx, cy, size, palette):
    """Draw a simple icon based on name. palette = (bg, accent)"""
    bg, accent = palette
    # Clear with background
    draw.rectangle([(0, 0), (size, size)], fill=bg)
    
    if icon_name == "home-repair":
        # wrench + pipe icon
        draw.ellipse([cx-size//2, cy-size//2, cx+size//2, cy+size//2], fill=accent)
        # wrench
        draw.line([(cx-15, cy-15), (cx-5, cy)], fill=bg, width=4)
        draw.line([(cx-5, cy), (cx+10, cy+15)], fill=bg, width=4)
        # pipe
        draw.ellipse([cx-12, cy+8, cx+12, cy+20], fill=accent)
        
    elif icon_name == "plumbing":
        # faucet + pipes
        draw.ellipse([cx-15, cy-15, cx+15, cy+15], fill=accent)
        draw.line([(cx, cy+15), (cx, cy+35)], fill=accent, width=8)
        draw.line([(cx-8, cy+35), (cx+8, cy+35)], fill=accent, width=4)
        
    elif icon_name == "electrical":
        # lightning bolt
        draw.polygon([(cx-15, cy-10), (cx+15, cy+5), (cx-10, cy+10)], fill=accent)
        
    elif icon_name == "hvac":
        # thermostat / fan
        draw.ellipse([cx-10, cy-10, cx+10, cy+10], fill=accent)
        draw.line([(cx, cy-10), (cx, cy-20)], fill=bg, width=3)
        draw.line([(cx, cy+10), (cx, cy+20)], fill=bg, width=3)
        
    elif icon_name == "foundation":
        # house foundation
        draw.rectangle([cx-20, cy-10, cx+20, cy+10], fill=accent)
        draw.rectangle([cx-18, cy-15, cx+18, cy-5], fill=accent)
        draw.rectangle([cx-16, cy-20, cx+16, cy-10], fill=accent)
        
    elif icon_name == "roofing":
        # roof
        draw.polygon([(cx-25, cy-5), (cx+25, cy-5), (cx, cy+15)], fill=accent)
        draw.rectangle([cx-8, cy-5, cx+8, cy+5], fill=bg)
        
    elif icon_name == "kitchen":
        # faucet / sink
        draw.ellipse([cx-10, cy-10, cx+10, cy+10], fill=accent)
        draw.line([(cx, cy+10), (cx, cy+25)], fill=accent, width=6)
        draw.line([(cx-8, cy+25), (cx+8, cy+25)], fill=accent, width=4)
        draw.rectangle([cx-18, cy+18, cx+18, cy+30], fill=bg)
        
    elif icon_name == "garden":
        # leaf
        draw.ellipse([cx-15, cy-5, cx+15, cy+15], fill=accent)
        draw.line([(cx, cy+15), (cx, cy+35)], fill=bg, width=4)
        
    elif icon_name == "safety":
        # shield
        draw.arc([cx-20, cy-20, cx+20, cy+20], 0, 180, fill=accent, width=6)
        draw.line([(cx, cy-10), (cx, cy)], fill=bg, width=4)
        draw.ellipse([cx-4, cy+2, cx+4, cy+10], fill=accent)
        
    elif icon_name == "diy":
        # hammer
        draw.line([(cx-15, cy+10), (cx-8, cy-5)], fill=accent, width=8)
        draw.line([(cx-8, cy-5), (cx+15, cy-5)], fill=accent, width=8)
        draw.ellipse([cx+8, cy-15, cx+18, cy-5], fill=bg)
        
    elif icon_name == "interior":
        # window
        draw.rectangle([cx-15, cy-15, cx+15, cy+15], fill=accent)
        draw.line([(cx, cy-15), (cx, cy+15)], fill=bg, width=3)
        draw.line([(cx-15, cy), (cx+15, cy)], fill=bg, width=3)
        
    elif icon_name == "exterior":
        # house
        draw.polygon([(cx-20, cy-15), (cx+20, cy-15), (cx, cy+15)], fill=accent)
        draw.rectangle([cx-10, cy-15, cx+10, cy+15], fill=bg)
        
    elif icon_name == "appliances":
        # fridge / appliance
        draw.rounded_rectangle([cx-20, cy-10, cx+20, cy+20], radius=5, fill=accent)
        draw.rectangle([cx-8, cy+5, cx+8, cy+15], fill=bg)
        
    elif icon_name == "cleaning":
        # cleaning spray
        draw.ellipse([cx-10, cy-10, cx+10, cy+10], fill=accent)
        draw.line([(cx, cy+10), (cx, cy+25)], fill=accent, width=6)
        draw.line([(cx-8, cy+25), (cx+8, cy+25)], fill=accent, width=4)
        draw.arc([cx-12, cy+18, cx+12, cy+35], 0, 180, fill=bg, width=3)
        
    elif icon_name == "lighting":
        # light bulb
        draw.ellipse([cx-12, cy-12, cx+12, cy+12], fill=accent)
        draw.line([(cx, cy+12), (cx, cy+28)], fill=accent, width=5)
        draw.ellipse([cx-6, cy+18, cx+6, cy+30], fill=bg)
        
    elif icon_name == "energy":
        # energy / wind
        draw.ellipse([cx-10, cy-10, cx+10, cy+10], fill=accent)
        draw.line([(cx, cy+10), (cx+6, cy+22)], fill=accent, width=4)
        draw.line([(cx, cy+10), (cx-6, cy+22)], fill=accent, width=4)
        
    elif icon_name == "gardening":
        # plant
        draw.rectangle([cx-5, cy+5, cx+5, cy+20], fill=accent)
        draw.ellipse([cx-15, cy-10, cx+15, cy+10], fill=accent)
        
    elif icon_name == "pest":
        # bug
        draw.ellipse([cx-10, cy-10, cx+10, cy+10], fill=accent)
        draw.line([(cx, cy+10), (cx, cy+20)], fill=accent, width=5)
        draw.line([(cx-5, cy+15), (cx+5, cy+15)], fill=accent, width=4)
        
    elif icon_name == "smart":
        # smart home / router
        draw.rectangle([cx-15, cy-15, cx+15, cy+15], fill=accent)
        draw.line([(cx, cy-15), (cx, cy-25)], fill=bg, width=3)
        draw.ellipse([cx-6, cy-12, cx+6, cy-6], fill=bg)
        
    elif icon_name == "maintenance":
        # wrench (simple)
        draw.line([(cx-12, cy+8), (cx+5, cy-5)], fill=accent, width=6)
        draw.line([(cx+5, cy-5), (cx+18, cy-5)], fill=accent, width=6)
        draw.ellipse([cx+12, cy-15, cx+18, cy-5], fill=bg)
        
    elif icon_name == "repair":
        # hammer
        draw.line([(cx-12, cy+8), (cx+5, cy-5)], fill=accent, width=6)
        draw.line([(cx+5, cy-5), (cx+18, cy-5)], fill=accent, width=6)
        draw.ellipse([cx+12, cy-15, cx+18, cy-5], fill=bg)
        
    elif icon_name == "service":
        # handshake / link
        draw.line([(cx-15, cy+5), (cx+5, cy-7)], fill=accent, width=6)
        draw.line([(cx+5, cy-7), (cx+20, cy-5)], fill=accent, width=6)
        
    elif icon_name == "home":
        # house
        draw.polygon([(cx-20, cy-12), (cx+20, cy-12), (cx, cy+12)], fill=accent)
        draw.rectangle([cx-10, cy-12, cx+10, cy+12], fill=bg)
        
    elif icon_name == "budget":
        # money / calculator
        draw.rectangle([cx-15, cy-20, cx+15, cy+20], fill=accent)
        draw.line([(cx-10, cy-15), (cx+10, cy-15)], fill=bg, width=3)
        draw.line([(cx-10, cy-10), (cx+10, cy-10)], fill=bg, width=3)
        
    elif icon_name == "real-estate":
        # key
        draw.ellipse([cx-14, cy-14, cx+14, cy+14], fill=accent)
        draw.rectangle([cx-8, cy-8, cx+8, cy+8], fill=bg)
        
    elif icon_name == "construction":
        # hard hat
        draw.polygon([(cx-10, cy-15), (cx+10, cy-15), (cx, cy+10)], fill=accent)
        draw.rectangle([cx-8, cy-15, cx+8, cy-8], fill=bg)
        
    elif icon_name == "insurance":
        # shield with check
        draw.arc([cx-20, cy-20, cx+20, cy+20], 0, 180, fill=accent, width=6)
        draw.line([(cx, cy-15), (cx, cy-5)], fill=bg, width=4)
        draw.line([(cx, cy-5), (cx+10, cy+5)], fill=bg, width=4)
        
    elif icon_name == "community":
        # people
        draw.ellipse([cx-15, cy-10, cx-5, cy+10], fill=accent)
        draw.ellipse([cx+5, cy-10, cx+15, cy+10], fill=accent)
        draw.line([(cx-5, cy+5), (cx+5, cy+5)], fill=bg, width=3)
        
    elif icon_name == "research":
        # lightbulb (ideas)
        draw.ellipse([cx-10, cy-10, cx+10, cy+10], fill=accent)
        draw.line([(cx, cy), (cx, cy-20)], fill=accent, width=3)
        draw.ellipse([cx-4, cy-16, cx+4, cy-12], fill=bg)
        
    elif icon_name == "education":
        # book
        draw.polygon([(cx-15, cy-5), (cx-5, cy-5), (cx-10, cy+15)], fill=accent)
        draw.polygon([(cx+5, cy-5), (cx+15, cy-5), (cx+10, cy+15)], fill=accent)
        draw.line([(cx-10, cy+15), (cx+10, cy+15)], fill=bg, width=3)
        
    else:
        # fallback: simple house/logo
        draw.rectangle([(0, 0), (size, size)], fill=bg)
        draw.polygon([(cx-15, cy-10), (cx+15, cy-10), (cx, cy+10)], fill=accent)

def make_decorative_image(name, palette, icon_name, cx=100, cy=100, size=200):
    """Create a decorative PNG image."""
    img = Image.new("RGB", (size, size), "#ffffff")
    draw = ImageDraw.Draw(img)
    
    # Create gradient background
    for y in range(size):
        for x in range(size):
            # Simple vertical gradient interpolation
            t = y / size
            r = int(palette[0][0] + (palette[1][0] - palette[0][0]) * t)
            g = int(palette[0][1] + (palette[1][1] - palette[0][1]) * t)
            b = int(palette[0][2] + (palette[1][2] - palette[0][2]) * t)
            draw.point((x, y), fill=(r, g, b))
    
    # Draw icon
    draw_icon(draw, icon_name, cx, cy, size, palette)
    
    # Add subtle border
    draw.rectangle([(0, 0), (size-1, size-1)], outline=(255, 255, 255, 60), width=2)
    
    return img

# Define icon mappings by page category
# Each entry: (category_key, icon_name, palette_idx, letter)
categories = {
    "home-repair": ("#2D3436", "#E8560F", 0, "H"),
    "plumbing": ("#2D3436", "#E8560F", 1, "P"),
    "electrical": ("#2D3436", "#E8560F", 2, "E"),
    "hvac": ("#2D3436", "#E8560F", 3, "A"),
    "foundation": ("#2D3436", "#E8560F", 4, "F"),
    "roofing": ("#2D3436", "#E8560F", 5, "R"),
    "kitchen": ("#2D3436", "#E8560F", 6, "K"),
    "garden": ("#2D3436", "#E8560F", 7, "G"),
    "safety": ("#2D3436", "#E8560F", 8, "S"),
    "diy": ("#2D3436", "#E8560F", 9, "D"),
    "interior": ("#2D3436", "#E8560F", 10, "I"),
    "exterior": ("#2D3436", "#E8560F", 11, "X"),
    "appliance": ("#2D3436", "#E8560F", 12, "A"),
    "cleaning": ("#2D3436", "#E8560F", 13, "C"),
    "lighting": ("#2D3436", "#E8560F", 14, "L"),
    "energy": ("#2D3436", "#E8560F", 15, "E"),
    "pest": ("#2D3436", "#E8560F", 16, "P"),
    "smart-home": ("#2D3436", "#E8560F", 17, "S"),
    "budget": ("#2D3436", "#E8560F", 18, "B"),
    "home": ("#2D3436", "#E8560F", 19, "H"),
    "structure": ("#2D3436", "#E8560F", 20, "S"),
    "climate": ("#2D3436", "#E8560F", 21, "C"),
    "repair": ("#2D3436", "#E8560F", 22, "R"),
    "service": ("#2D3436", "#E8560F", 23, "S"),
    "maintenance": ("#2D3436", "#E8560F", 24, "M"),
}

# Generate images for each category
for key, (bg, accent, pidx, letter) in categories.items():
    # Use a color scheme based on palette
    palette = palettes[pidx % len(palettes)]
    icon = key.replace("-", "_")
    img = make_decorative_image(letter, palette, icon, 100, 100, 200)
    fname = f"img-{key}.png"
    img.save(os.path.join(out_dir, fname))
    print(f"Created {fname}")

print(f"\nAll images saved to {out_dir}")
print(f"Total: {len(categories)} images")
