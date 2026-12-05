# Main generator: content + images + page03 look, applied to all stub pages from page 30.
import os, re, glob, json, time, html, urllib.parse
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
CONTENT_DIR = os.path.join(BASE, "content")
IMG_DIR = os.path.join(CONTENT_DIR, "img2")
os.makedirs(IMG_DIR, exist_ok=True)

# Map clean topic -> image query + img slug
TOPIC_IMG = {
    "fireplace": ("wood burning brick fireplace fire", "fireplace"),
    "chimney": ("brick chimney house masonry", "chimney"),
    "camera": ("security camera outdoor", "security-camera"),
    "computer": ("laptop computer desk", "computer"),
    "phone": ("smartphone hand", "smartphone"),
    "mobile": ("mobile phone repair", "mobile-phone"),
    "watch": ("wristwatch", "wristwatch"),
    "optical": ("eyeglasses glasses", "eyeglasses"),
    "jewelry": ("jewelry ring gemstone", "jewelry"),
    "hearing": ("hearing aid", "hearing-aid"),
    "deck": ("wooden deck boards outdoor", "wooden-deck"),
    "doors": ("front door house", "front-door"),
    "windows": ("window house glass", "window"),
    "siding": ("house siding exterior", "siding"),
    "flooring": ("wood floor planks", "wood-floor"),
    "railing": ("stair railing", "railing"),
    "stairs": ("wooden stairs", "wooden-stairs"),
    "pool": ("swimming pool water", "swimming-pool"),
    "storage": ("storage box organizer", "storage"),
    "toilet": ("toilet bathroom bowl", "toilet"),
    "sink": ("kitchen sink faucet", "kitchen-sink"),
    "plumbing": ("plumbing pipes tools", "plumbing"),
    "garbage": ("garbage disposal sink", "garbage-disposal"),
    "oven": ("kitchen oven range", "oven"),
    "dryer": ("clothes dryer laundry", "clothes-dryer"),
    "refrigerator": ("refrigerator kitchen", "refrigerator"),
    "lighting": ("light fixture lamp", "light-fixture"),
    "electronics": ("television electronics", "television"),
    "carpet": ("carpet floor room", "carpet"),
    "clothing": ("shirt clothing", "clothing"),
    "fabric": ("fabric texture", "fabric"),
    "upholstery": ("couch sofa upholstery", "sofa"),
    "footwear": ("shoes boots", "shoes"),
    "pest_control": ("insect pest bug", "pest"),
    "handyman": ("tools handyman work", "handyman-tools"),
    "contractor": ("construction worker building", "contractor"),
    "repair-service": ("repair technician tools", "repair-service"),
    "services": ("home services professional", "home-services"),
    "maintenance": ("home maintenance tools", "home-maintenance"),
    "home-repair": ("home repair wrench", "home-repair"),
    "home-improvement": ("home improvement project", "home-improvement"),
    "DIY": ("DIY tools workbench", "diy-tools"),
    "local-home-repairs": ("home repair contractor", "local-repairs"),
    "hvac-furnace": ("gas furnace home", "furnace"),
    "hvac-ac": ("air conditioner outdoor unit", "air-conditioner"),
    "hvac-heat-pump": ("heat pump outdoor", "heat-pump"),
    "hvac-duct": ("air ductwork ventilation", "air-duct"),
    "hvac-boiler": ("boiler heating", "boiler"),
    "hvac-water-heater": ("water heater tank", "water-heater"),
    "hvac-thermostat-installation": ("thermostat wall", "thermostat"),
    "hvac-air-filter-replacement": ("air filter HVAC", "air-filter"),
    "hvac-vent-cleaning": ("air vent register", "air-vent"),
    "hvac-maintenance": ("HVAC technician service", "hvac-maintenance"),
    "hvac-insulation": ("attic insulation", "insulation"),
    "hvac-energy": ("energy efficient home", "energy-efficient"),
    "hvac-garage": ("garage heater", "garage-heater"),
    "hvac-security-system": ("security system", "security-system"),
    "hvac-heat-recovery-ventilator": ("ventilation system", "ventilation"),
    "plumbing-repair": ("plumbing pipes faucet", "plumbing-repair"),
    "dry-cleaning": ("dry cleaning shirt", "dry-cleaning"),
    "appliance": ("kitchen appliance", "appliance"),
}

# Also handle "hvac-*" base and generic fallbacks
def get_topic_info(topic):
    # direct
    if topic in TOPIC_IMG:
        return TOPIC_IMG[topic]
    # hvac-* handled above; otherwise generic
    if topic in ("appliances-appliance", "appliance-repair"):
        return ("kitchen appliance", "appliance")
    if topic in ("dry-cleaning-dry-cleaning", "dry-cleanings"):
        return ("dry cleaning shirt", "dry-cleaning")
    if topic in ("pest_control-pest_control", "pest_control-repair", "pest-control"):
        return ("insect pest bug", "pest")
    # fallback: use topic words
    slug = topic.replace("-", " ")
    return (slug, topic.replace("-", "-").strip() or "home-repair")
