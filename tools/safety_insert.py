"""Insert an emergency/safety section into each guide page.

Idempotent: skips pages that already contain class="safety".
Inserts before the first </main>. Never edits existing body copy.
"""
import os
import re
import json

CONTENT = os.path.dirname(os.path.abspath(__file__)) + "/../content"
REPORT = os.path.join(CONTENT, "safety-report.json")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def urgent(label, text):
    return (f'<div class="safety-urgent"><span class="label">{esc(label)}</span>'
            f"<p>{text}</p></div>")


def qa(q, a):
    return f'<div class="qa"><h3>{esc(q)}</h3><p>{a}</p></div>'


def scenario(text):
    return f'<p class="scenario"><strong>In a real home:</strong> {text}</p>'


def module_fire():
    return (
        urgent("Immediate danger — fire",
               "If smoke or flame is present, get everyone out and call 911 (or your local emergency number) from outside. "
               "Do not re-enter for belongings. Close doors behind you to slow the spread."),
        "<h3>Do this first</h3>",
        ol([
            "Get out immediately and stay out; help others get out without going back for yourself.",
            "Call emergency services once you are safely away, and say your exact address.",
            "If a small fire is confined and you have a clear exit, use the correct extinguisher (e.g., Class ABC for most ordinary fires, Class K for kitchen grease) only if you are trained and the exit is behind you.",
            "If smoke is thick, stay low under it and feel a door with the back of your hand before opening it.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Never use water on an electrical or grease fire — it can spread fire or cause electrical injury.",
            "Do not open windows/doors unnecessarily once you are deciding to fight a fire; it can feed oxygen and pull flames toward you.",
            "Do not go back inside for pets or possessions.",
            "Do not assume a small fire stays small; flames can escalate in seconds.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("Can I put out a kitchen grease fire myself?",
           "Only if it is small, contained, and you have a clear exit. Turn off the heat if safe, smother it with a lid or a Class K extinguisher, and never water. If it is growing or you are unsure, get out and call emergency services."),
        qa("What if there is smoke but no visible fire?",
           "Treat it as a possible fire. Get out, call emergency services, and tell them what you see and smell. Do not investigate deep in a smoke-filled space."),
        scenario("A pan of oil ignites on a stovetop while someone is cooking. The fastest safe response is usually to cut the power/heat if reachable, cover the pan with a tight lid if available, and evacuate if the fire does not go out immediately — not to carry a burning pan."),
    )


def module_gas():
    return (
        urgent("Immediate danger — possible gas leak",
               "If you smell gas or suspect a leak, leave the building immediately. Do not flip light switches, use phones, or strike anything that could spark. Call emergency services or the gas utility from outside or a safe distance."),
        "<h3>Do this first</h3>",
        ol([
            "Get everyone out and leave doors open as you exit if you can do so safely.",
            "Do not operate electrical switches, appliances, or phones inside the space.",
            "From a safe location, call the gas utility or emergency services and follow their instructions.",
            "Do not re-enter until professionals declare it safe.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Do not turn on or off lights or use a doorbell/switch — a spark can ignite gas.",
            "Do not try to find the leak with a flame or a lighter.",
            "Do not ignore a faint smell because it seems small.",
            "Do not run a generator or grill indoors or in an attached garage.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("What does a gas leak smell like, and what if I am not sure?",
           "A gas odor is treated as a leak until proven otherwise. If you smell gas, evacuate and call from a safe distance rather than investigating."),
        qa("Can I use my phone to call while I am in the house?",
           "Avoid using phones or switches inside if gas may be present. Step outside or to a safe distance before calling."),
        scenario("A rotten-egg smell is noticed near a stove or appliance. The safe response is to leave the space, avoid switches and devices, and call the gas utility or emergency services from outside — not to hunt for the leak with a flame."),
    )


def module_electrical():
    return (
        urgent("Immediate danger — shock or arc",
               "If someone is being shocked, do not touch them while they are in contact with the source. Cut power at the breaker/unplug if you can do so safely, then call emergency services."),
        "<h3>Do this first</h3>",
        ol([
            "Kill power at the breaker or unplug the device if you can do it safely and without contact.",
            "If a person is in contact with a live source, do not touch them — cut power first or call emergency services for guidance.",
            "For sparks, smoke, or a burning outlet, stop using the circuit and get it inspected by a licensed electrician.",
            "Keep away from wet areas near electrical equipment.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Do not touch a person or device that is still energized.",
            "Do not use water on electrical equipment or fires.",
            "Do not keep using a outlet/circuit that sparks, smells burning, or is hot.",
            "Do not bypass breakers or overload circuits to 'fix' a trip.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("What should I do if someone is shocked?",
           "Ensure the power is off before touching them if it is safe to do so, call emergency services, and follow dispatcher instructions. Do not put yourself at risk."),
        qa("Why did my breaker trip, and can I just reset it?",
           "A trip can be a normal overload or a sign of a fault. Reset once if the circuit is not overloaded; if it trips again or you see damage/smell burning, stop and call a licensed electrician."),
        scenario("A receptacle sparks and gets hot after a device is plugged in. The safe move is to stop using it, turn off the circuit if you can do so safely, and have a electrician inspect it rather than continuing to use it."),
    )


def module_water():
    return (
        urgent("Immediate danger — flooding near electricity",
               "If water is near electrical outlets, panels, or appliances, do not touch electrical equipment or stand in water. Shut off power at the breaker if you can do so safely, then shut off the water and call for help."),
        "<h3>Do this first</h3>",
        ol([
            "Keep people and pets out of the flooded area.",
            "Shut off the water supply if you can locate the valve safely.",
            "If water is contacting electrical equipment, cut power at the breaker only if you can reach it safely and dryly; otherwise call an electrician/emergency services.",
            "Document damage with photos after the immediate risk is controlled, for insurance.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Do not walk through standing water near electrical outlets or panels.",
            "Do not use a wet vacuum or ordinary vacuum on water/electrical hazards.",
            "Do not ignore a slow leak that can reach wiring or framing.",
            "Do not run a dehumidifier or heater on a wet circuit.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("What do I do first when a pipe bursts?",
           "Shut off the water at the main/valve if safe, contain what you can, and keep electrical hazards away. Call a plumber and your insurer as appropriate."),
        qa("How quickly should I dry a water-damaged area?",
           "Dry and assess promptly; prolonged moisture can grow mold. Follow professional guidance for extensive or contaminated water, and wear protective gear as needed."),
        scenario("A supply line fails under a kitchen sink and water spreads toward a outlet. The priority is to stop the water and keep clear of electrical contact, then get professional help — not to mop around live equipment."),
    )


def module_food():
    return (
        urgent("Food safety — power or refrigeration loss",
               "When refrigerators/freezers lose power, keep doors closed. Discard perishable food that has been above 40°F (4°C) for more than 2 hours (or 1 hour if above 90°F/32°C). When in doubt, throw it out."),
        "<h3>Do this first</h3>",
        ol([
            "Keep refrigerator and freezer doors closed to preserve cold.",
            "Use a thermometer if available; know how long the power has been out.",
            "Discard perishables that have been in the danger zone too long; do not taste to test.",
            "Refrigerate or freeze perishables promptly once power returns, if still safe.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Do not open the fridge/freezer repeatedly — it speeds warming.",
            "Do not eat food that smells/looks off or has been above safe temperatures too long.",
            "Do not rely on taste alone to decide if food is safe.",
            "Do not put hot food straight into a full refrigerator in a way that warms nearby food.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("How long is food safe after a power outage?",
           "It depends on temperature and time. As a general guide, discard perishables above 40°F for more than 2 hours (1 hour if above 90°F); frozen food that still has ice or is at 40°F or below may be usable, but follow official food-safety guidance."),
        qa("Can I refreeze food that thawed?",
           "If it still contains ice or is at 40°F or below, it may be safe to refreeze for quality/safety per guidance; if it has been above 40°F too long, discard. When unsure, throw it out."),
        scenario("A storm knocks out power for a day. Keeping the fridge closed preserves the cold longer; deciding what to keep versus discard is based on temperature and time, not appearance alone."),
    )


def module_water_storage():
    return (
        urgent("Water safety — stored or well water",
               "If stored water looks cloudy, discolored, or smells odd, do not drink it. Treat questionable water per local guidance (e.g., boiling or approved treatment) and use a trusted source if available."),
        "<h3>Do this first</h3>",
        ol([
            "Store water in clean, approved containers and label the date.",
            "Keep stored water cool and dark; rotate per a schedule.",
            "If water is questionable, use a trusted supply or follow official treatment guidance.",
            "Wash hands with safe water and keep containers covered.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Do not drink water of unknown origin or quality.",
            "Do not use containers that held chemicals or non-food substances.",
            "Do not assume stored water stays safe indefinitely without rotation.",
            "Do not ignore contamination after flooding or a boil-water notice.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("How long can stored water stay safe?",
           "It depends on the container, handling, and local guidance; rotate on a schedule and follow official recommendations. When in doubt, treat or replace."),
        qa("What if I have a boil-water notice?",
           "Follow local instructions: use boiled or bottled water for drinking, cooking, and brushing teeth until the notice is lifted."),
        scenario("After a disruption, a household finds stored water has been open for a while. The safe response is to assess, rotate/refresh as appropriate, and use a trusted source rather than guess."),
    )


def module_cyber():
    urgent_block = urgent(
        "Privacy/security risk — connected devices",
        "Change default passwords on cameras, routers, and smart devices; enable two-factor authentication where offered; keep firmware updated. If a device is behaving strangely or you suspect compromise, disconnect it from the network and change credentials from a trusted device.")
    return (
        urgent_block,
        "<h3>Do this first</h3>",
        ol([
            "Change default admin credentials on routers, cameras, and smart devices.",
            "Use unique passwords and enable two-factor authentication where available.",
            "Apply firmware/software updates.",
            "Separate sensitive devices on a guest/IoT network if your router supports it.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Do not reuse a default or recycled password.",
            "Do not ignore update prompts for long.",
            "Do not use the same password across email, banking, and device accounts.",
            "Do not keep using a device that shows signs of compromise without changing credentials and disconnecting it.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("What if my security camera has a default password?",
           "Change it immediately, use a strong unique password, enable 2FA if offered, and update firmware. If it was exposed, disconnect and reconfigure it."),
        qa("How do I know if a device has been compromised?",
           "Signs can include unexpected behavior, unknown accounts, or changed settings. If suspected, disconnect from the network, change passwords from a trusted device, and review accounts."),
        scenario("A smart camera is found with its factory password unchanged. The practical response is to change the credential, update firmware, and check for unfamiliar access — small steps that reduce a common risk."),
    )


def module_structural():
    return (
        urgent("Immediate danger — falling debris or structural movement",
               "If you hear cracking, see a new large crack, or notice a door/window suddenly sticking, get people away from the area and do not stand under the affected part. Call emergency services or a structural professional if the risk seems active."),
        "<h3>Do this first</h3>",
        ol([
            "Move people and pets away from the area, especially under ceilings, decks, or stacked materials.",
            "Do not stand or sleep under the affected structure if it is shifting.",
            "If there is active movement, fire, or gas involvement, call emergency services.",
            "Have a licensed professional assess before re-entering or making repairs.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Do not prop, brace, or lean on a structurally compromised part.",
            "Do not stand under a sagging ceiling or deck to 'look.'",
            "Do not ignore a new crack or sudden change because it seems minor.",
            "Do not run heavy loads or water against a failing structure.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("How do I know if a crack is serious?",
           "Width, growth, and location matter. A new, widening, or horizontal crack in a foundation/wall, or one with sticking doors or sagging, deserves professional assessment. Small hairline cracks are often normal; when unsure, get it checked."),
        qa("What should I do during a storm with a loose roof or tree?",
           "Stay away from the area and downed power lines. Do not attempt to catch or move heavy limbs. Call emergency services for imminent danger and a professional for repairs."),
        scenario("A homeowner notices a new diagonal crack and a sticking door after a storm. The safer response is to keep clear, avoid loads on the area, and get a professional assessment rather than hammer or brace it themselves."),
    )


def module_chemical():
    return (
        urgent("Immediate danger — chemical exposure or fumes",
               "If you smell strong fumes, feel dizzy, or have skin/eye contact with a chemical, move to fresh air and call emergency services or a poison control center. Follow the product label and responder instructions."),
        "<h3>Do this first</h3>",
        ol([
            "Get to fresh air and remove contaminated clothing if safe.",
            "For skin/eye contact, flush with water per the label/emergency guidance and seek help.",
            "Call emergency services or poison control for exposure; have the product label ready.",
            "Do not mix cleaning products unless the label explicitly says to.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Do not mix bleach with ammonia or acids — it can create toxic gas.",
            "Do not use a flame or spark near flammable vapors.",
            "Do not induce vomiting unless instructed by a professional.",
            "Do not ignore symptoms like dizziness or breathing trouble.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("What if I mix cleaning products by mistake?",
           "Leave the area, get fresh air, and call poison control or emergency services for guidance. Do not try to 'neutralize' it by mixing more chemicals."),
        qa("What do I do after skin contact with a chemical?",
           "Follow the product label and flush with water as directed, remove contaminated clothing, and seek medical/professional advice, especially for strong or unknown substances."),
        scenario("A cleaning supply closet smells strongly after a bottle was knocked over. The safe response is ventilation, keeping sparks/flames away, and calling poison control or emergency services with the product info — not blending or neutralizing it."),
    )


def module_pest():
    return (
        urgent("Immediate danger — bite/sting or severe reaction",
               "If someone has a severe allergic reaction (trouble breathing, swelling of the face/throat, collapse), call emergency services immediately. For bites/stings, move to a safe area and seek appropriate care."),
        "<h3>Do this first</h3>",
        ol([
            "For a severe allergic reaction, call emergency services immediately and follow instructions (e.g., use an epinephrine auto-injector if prescribed and available).",
            "Remove the stinger if present by scraping, wash the area, and reduce swelling; seek care for severe or spreading reactions.",
            "Do not handle pests or nests yourself if you risk stings/bites or disturbed wildlife.",
            "Follow label directions for any pesticide; do not misuse or over-apply.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Do not spray pesticides near food, pets, or without following the label.",
            "Do not swat or handle stinging insects bare-handed.",
            "Do not ignore breathing trouble or swelling after a sting/bite.",
            "Do not use pesticides indoors beyond labeled use.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("What is a severe reaction to a sting or bite?",
           "Trouble breathing, throat/face swelling, dizziness, or collapse can be anaphylaxis — call emergency services immediately and use prescribed emergency medication if available."),
        qa("How should I safely deal with rodents or bed bugs?",
           "Avoid direct contact, use documented methods/products per label, and consider professional help for infestations. Do not misuse chemicals or handle rodents bare-handed."),
        scenario("A child is stung near a nest and develops swelling and breathing difficulty. The priority is emergency services and prescribed medication if available, not trying to remove the nest or swat the insect."),
    )


def module_pool():
    return (
        urgent("Immediate danger — drowning or electrical hazard near water",
               "If someone is in the water and not breathing/responsive, call emergency services and get trained help; do not become a victim yourself. For electrical hazards near pools (pumps, lights), do not touch; cut power if safe and call for help."),
        "<h3>Do this first</h3>",
        ol([
            "Call emergency services for a drowning or unresponsive swimmer; do not enter unsafe water alone.",
            "Reach or throw rather than go, if you are not trained, and keep others clear.",
            "For electrical equipment near water, do not touch; shut off power at the source if safe, otherwise call for help.",
            "Ensure barriers/fencing and supervision are in place for pools.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Do not jump in after someone without training or a flotation/contact plan.",
            "Do not touch electrical pool equipment if you suspect a hazard.",
            "Do not rely on a drain/covers as the only supervision.",
            "Do not swim alone or leave children unattended.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("What do I do if someone is drowning?",
           "Call emergency services immediately. If trained and safe, provide rescue/CPR; otherwise reach/throw and keep others clear. Do not become a second victim."),
        qa("Is it safe to use electrical equipment near a pool?",
           "Only equipment designed and installed for wet locations, with proper grounding/GFCI protection. If you suspect a hazard, do not touch it and call a qualified professional."),
        scenario("A swimmer goes quiet at the edge of a pool. The safe response is to call for help/emergency services and use a reach or throw tool rather than a blind swim-in, especially without training."),
    )


def module_generic():
    return (
        urgent("Immediate danger — emergency",
               "If someone is in immediate danger, call emergency services (911 in the U.S.) and follow the dispatcher's instructions. Do not delay the call to try to fix it yourself."),
        "<h3>Do this first</h3>",
        ol([
            "Call emergency services if there is immediate danger and follow instructions.",
            "Make the area safe only if you can do so without putting yourself at risk.",
            "Keep others away from the hazard.",
            "Document or gather details for responders/aftercare as directed.",
        ]),
        "<h3>What makes it worse</h3>",
        '<div class="worst">' + ul([
            "Do not put yourself or others in harm's way to 'handle it.'",
            "Do not ignore warning signs or delay calling for help.",
            "Do not move an injured person unless there is immediate danger.",
            "Do not assume someone else has already called.",
        ]) + "</div>",
        "<h3>Questions people ask</h3>",
        qa("What counts as an emergency?",
           "Immediate threats to life, safety, or property (fire, gas, severe injury, flooding near electricity, etc.) warrant an emergency call. When unsure, call and let the dispatcher triage."),
        qa("What should I have ready?",
           "A plan, emergency contacts, and basic supplies (water, flashlights, medications, important documents) help. Follow local guidance for specific risks."),
        scenario("A household faces an unexpected urgent situation. The consistent safe move is to get to safety and call for help early rather than attempt risky repairs alone."),
    )


MODULES = {
    "fire": module_fire,
    "gas": module_gas,
    "electric": module_electrical,
    "water": module_water,
    "food": module_food,
    "water_storage": module_water_storage,
    "cyber": module_cyber,
    "structural": module_structural,
    "chemical": module_chemical,
    "pest": module_pest,
    "pool": module_pool,
    "generic": module_generic,
}


def pick_module(page, h1):
    text = (page + " " + h1).lower()
    # order matters: more specific hazards first
    if any(k in text for k in ["pool", "drown", "swim"]):
        return "pool"
    if any(k in text for k in ["pest", "bed bug", "rodent", "rat", "mouse", "insect", "bee", "wasp", "tick", "infestation"]):
        return "pest"
    if any(k in text for k in ["dry-clean", "dry clean", "fabric", "paint", "solvent", "chemical", "cleaner", "stain", "thinner", "adhesive"]):
        return "chemical"
    if any(k in text for k in ["siding", "roof", "foundation", "ceiling", "stair", "deck", "chimney", "structural", "crack", "settle", "wall", "collapse", "fall", "ladder"]):
        return "structural"
    if any(k in text for k in ["fire", "flame", "combust", "candle", "curtain", "space heater", "heater", "smoke", "extinguisher", "burn", "scald"]):
        return "fire"
    if any(k in text for k in ["gas", "propane", "boiler", "furnace", "odor", "rotten", "gas leak"]):
        return "gas"
    if any(k in text for k in ["electric", "breaker", "outlet", "shock", "short", "wiring", "panel", "gfci", "afci"]):
        return "electric"
    if any(k in text for k in ["water", "leak", "flood", "plumbing", "washing machine", "pipe", "drain", "sink", "toilet", "septic"]):
        return "water"
    if any(k in text for k in ["food", "refrigerator", "freezer", "cooler", "power outage", "food safety"]):
        return "food"
    if any(k in text for k in ["water storage", "store water", "well", "boil-water", "bottled"]):
        return "water_storage"
    if any(k in text for k in ["camera", "mic", "smart", "device", "hack", "router", "digital", "computer", "phone", "electronics", "cyber", "privacy", "password"]):
        return "cyber"
    return "generic"


def build(page, h1, topic):
    mod = MODULES[topic]()
    # module returns tuple where first element may be urgent string and rest are strings
    parts = [mod[0]] if isinstance(mod[0], str) and mod[0].startswith("<div") else []
    # normalize: module returns (urgent_or_h3, ...); easier: rebuild uniformly
    return parts


TOPIC_FACTS = {
    "fire": "Cooking is a leading cause of home fires, and grease fires spread fast if you use water. A working smoke alarm and a clear escape route change the outcome more than anything else you can do.",
    "gas": "Gas is odorized so you can smell it, but a leak can build quickly in an enclosed space. Never assume a small smell is harmless, and never create a spark near it.",
    "electric": "Shock risk rises fast when water, damaged cords, or overloaded circuits are involved. A circuit that trips repeatedly is often a signal, not an annoyance to reset endlessly.",
    "water": "Water near electricity is the dangerous combination in flooding. The priority is always to keep people clear of electrical contact before cleanup.",
    "food": "Bacteria can multiply in the 'danger zone' between 40F and 140F. Time and temperature, not appearance, decide whether food is safe.",
    "water_storage": "Contaminants are not always visible or smellable. Stored water needs clean containers and rotation, and official guidance should govern any boil-water or treatment decision.",
    "cyber": "Default device passwords are a common entry point. Updates and two-factor authentication close many of the easiest attacks.",
    "structural": "Structural problems often show small signs before a big failure. A new crack, sticking door, or sagging is a reason to get assessed, not to prop it yourself.",
    "chemical": "Some household mixtures create toxic gas (for example, bleach with ammonia or acids). Label directions and ventilation matter more than intuition.",
    "pest": "Most pest encounters are not dangerous, but severe allergic reactions and pesticide misuse are. Avoid bare-handed handling and follow labels.",
    "pool": "Drowning can be silent, and electrical hazards near water add another risk. Supervision, barriers, and not touching wet electrical equipment are the core protections.",
    "generic": "When in doubt, call for help early. Delaying to attempt a risky fix is a common way a manageable situation becomes an emergency.",
}


def make_section(page, h1, topic):
    m = MODULES[topic]()
    # Each module returns a tuple: (urgent_html_or_None, h3_do, ol_do, h3_worst, worst_html, h3_qa, qa_html..., scenario_html_or_None)
    urgent_html = m[0] if m and str(m[0]).startswith("<div") else None
    # Detect structure: modules return either 7 or 8 elements; last may be scenario
    # Normalize by known layout
    # (0) urgent or None, (1) h3 do, (2) ol, (3) h3 worst, (4) worst div, (5) h3 qa, (6+) qa blocks, last scenario optional
    head = (m[0] if m and str(m[0]).startswith("<div") else "") or ""
    if head:
        head += "\n"
    head += m[1] + "\n" + m[2]
    head += m[3] + "\n" + m[4]
    head += m[5] + "\n"
    # qa blocks are m[6] onward except trailing scenario
    tail = m[-1] if m and str(m[-1]).startswith('<p class="scenario"') else None
    qa_items = m[6:-1] if tail else m[6:]
    for q in qa_items:
        head += q
    if tail:
        head += tail
    fact = TOPIC_FACTS.get(topic, TOPIC_FACTS["generic"])
    return (
        '<section class="safety">\n'
        "<h2>If this goes wrong: emergency steps</h2>\n"
        '<p class="lead">Safety guidance for this topic. If anyone is in immediate danger, call emergency services and follow their instructions.</p>\n'
        + head +
        f'\n<p class="fact"><strong>Why it matters:</strong> {fact}</p>\n'
        "\n</section>"
    )


def main(replace=False):
    pages = sorted(f for f in os.listdir(CONTENT) if f.endswith(".html"))
    report = {"updated": [], "skipped": []}
    safety_re = re.compile(r'<section class="safety">.*?</section>\s*(?=</main>)', re.S | re.I)
    for page in pages:
        path = os.path.join(CONTENT, page)
        h = open(path, encoding="utf-8", errors="ignore").read()
        has_safety = 'class="safety"' in h
        if has_safety and not replace:
            report["skipped"].append(page)
            continue
        if "</main>" not in h:
            report["skipped"].append(page)
            continue
        m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
        h1 = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""
        topic = pick_module(page, h1)
        section = make_section(page, h1, topic)
        if has_safety:
            # replace the existing safety section that sits right before </main>
            h2, n = safety_re.subn(section + "\n", h, count=1)
            if n == 0:
                # fallback: strip any safety section then insert before </main>
                h2 = safety_re.sub("", h, count=1)
                h2 = h2.replace("</main>", section + "\n</main>", 1)
        else:
            h2 = h.replace("</main>", section + "\n</main>", 1)
        open(path, "w", encoding="utf-8").write(h2)
        report["updated"].append({"page": page, "topic": topic, "replaced": has_safety})
    with open(REPORT, "w") as f:
        json.dump(report, f, indent=1)
    print("pages:", len(pages))
    print("updated:", len(report["updated"]))
    print("skipped:", len(report["skipped"]))


if __name__ == "__main__":
    main()