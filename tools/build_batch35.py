"""Batch 35: fireplace, lighting, and hearing aid repair guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page40_fireplace-fireplace-repairs.html",
    "url": "page40_fireplace-fireplace-repairs.html",
    "title": "Fireplace Repair: What You Can Fix and What Needs a Pro",
    "desc": "A fireplace repair covers cracked fireboxes, weak drafts, and failing seals. Learn the checks, the worn parts, and the jobs that may need a chimney pro.",
    "h1": "Fireplace Repair: Diagnose the Problem Before You Buy Parts",
    "crumb": "Fireplace",
    "img": "img-fireplace.jpg",
    "alt": "A clean fireplace firebox with a spark screen in place",
    "answer": "A fireplace repair is usually one of three things: a seal or gasket that has stopped working, a firebox or damper that needs attention, or a draft problem that starts higher up the chimney. The first two are often DIY-able. The third usually means a chimney inspection and possibly a liner or masonry repair.",
    "body": """
<h2>What a fireplace repair actually covers</h2>
<p>A masonry fireplace has several separate parts: the firebox, the firebrick and mortar that hold it together, the damper, the smoke chamber, the flue, and the exterior chimney. A repair can be as small as a new door gasket or as large as relining the flue. Knowing which part is failing saves money, because the fix for a cracked firebrick is not the same as the fix for a cracked liner.</p>
<p>The firebox is where the burn happens. Firebrick is rated for high heat, and the mortar between the bricks is meant to crumble and be replaced rather than hold forever. A hairline crack in one brick is common. A crack that lets heat reach the surrounding masonry is a different problem, and it is the kind of thing that needs a professional look.</p>

<h2>The problems you can diagnose yourself</h2>
<p>Start with the flame and the smoke. If smoke spills into the room when the fire is lit, the problem is likely a weak draft, a closed or sticky damper, or a blockage high in the flue. If the fire burns but the room stays cold, heat is going up the chimney instead of into the house. That can be normal for an open fireplace, but it is worth understanding before you spend money on repairs.</p>
<p>Look for the visible failures. Cracked or missing firebrick, loose mortar at the corners, a warped or worn door gasket, a damper that does not close tightly, and glass doors with failed seals all show up as heat loss, smoke, or a fire that will not burn cleanly. Write down what you see and where it is. A photo with a ruler or a hand next to the crack gives a pro a much better starting point than a description.</p>
<p>Check the damper before you blame the fireplace. Many damper problems are simple: the plate is stuck, the handle is bent, or the damper is not fully open. If the damper will not close, smoke and heat rise when the fireplace is not in use. If it will not open, you will get poor draw and smoke spillover. A damper that moves freely but still leaks may need a new gasket or a professional adjustment.</p>

<h2>What you can reasonably do yourself</h2>
<p>Cleaning is the safest DIY job. Remove the ash, vacuum the cold ash with a shop vac that is rated for it, and check the firebox for cracks or loose brick while it is empty. Replace a worn screen or a door gasket that matches the original. A gasket is a cheap part, but the wrong size will not seal. Measure the door edge and buy the same profile and thickness.</p>
<p>A professional should handle anything that involves the flue liner, the masonry structure, or the smoke chamber. That includes a cracked or missing liner, crumbling mortar at the smoke chamber, spalled bricks, and any sign of a chimney leak. These are not cosmetic issues. Heat and combustion gases can find paths through them, and the fix often requires scaffolding, a camera inspection, or masonry work.</p>
<p>If you have a gas fireplace, stop at the gas side. The valve, the venting, and the connection to the appliance are not DIY territory. The glass, the logs, and the remote controls may be serviceable, but a gas leak or a blocked vent is a call-the-professional situation, not a weekend project.</p>

<h2>What a chimney pro will check</h2>
<p>A proper inspection is more than a look up the firebox. It usually includes a camera scan of the flue, a check of the damper and smoke chamber, and a look at the exterior chimney for crown, cap, and masonry condition. The report should say what was seen, not just that the chimney is okay. Ask for the findings in writing, including anything that is monitored rather than fixed now.</p>
<p>Costs depend on the job. A gasket or a screen is a small repair. A relined flue or a masonry rebuild is a different budget entirely. Ask for an itemized scope, the parts, the labor, and what happens if the camera finds something behind the walls. A quote that covers only the visible crack is not a quote for the chimney.</p>

<h2>When to stop and call someone</h2>
<p>Stop if you see a crack that goes through a brick, loose or falling mortar, a chimney that leans, water staining inside the firebox, or a flue liner that is missing or broken. Stop if the fireplace smokes after you have confirmed the damper is open and the flue is clear. Stop if you smell gas or if a gas fireplace is involved. In those cases the cost of diagnosis is small compared with the risk of burning the house or exposing the family to combustion gases.</p>
<p>Keep the fireplace clean and dry when it is not in use. A closed damper, a clean firebox, and a cap that keeps rain and debris out do more to prevent problems than any single repair. If you use the fireplace often, an annual inspection is cheaper than waiting for a crack to show up in a bad snowmelt season.</p>
""",
    "before": "Confirm the fireplace is not in use and the hearth is clear before you inspect it. Wear gloves and eye protection, keep the area ventilated, and stop at any crack that goes through a brick, any loose masonry, or any gas smell.",
    "faqs": [
        ("Can I repair a cracked firebrick myself?", "A single cracked firebrick can sometimes be replaced if the firebox is empty and the brick is accessible, but the mortar and the surrounding bricks have to be sound. If the crack is in a row of bricks or the mortar is crumbling, have the whole section inspected. A pro can tell whether it is a cosmetic crack or a structural one."),
        ("Why does my fireplace smoke when the damper is open?", "Usually it is a draft problem, not the damper. A blocked or poorly lined flue, a cold chimney, or a windy day can all cause backdrafts. Try burning a rolled newspaper to start the draw, and if it continues, get the flue checked. A pro with a camera can find a blockage or a liner problem that you cannot see."),
        ("How much does it cost to repair a fireplace?", "It depends on whether the work is in the firebox or the flue. A gasket, screen, or damper part is inexpensive. Masonry repair, relining, or a crown replacement is a much larger job. Ask for an itemized quote and a camera inspection before approving a number."),
        ("Should I use the fireplace if the liner is cracked?", "No. A cracked liner can allow combustion gases into the room. Have the liner inspected and repaired or replaced before you use the fireplace. If you are not sure whether the crack is in the liner or just the firebrick, treat it as a liner problem until someone checks."),
    ],
    "cta_title": "Plan the next repair",
    "cta_text": "Browse more home guides, or use these checks when you are deciding whether a fireplace job is a small seal repair or a chimney job.",
    "related": [
        ("How to Repair a Chimney: Masonry, Cap, and Crown", "page308_chimney-chimney-repairs.html"),
        ("How to Repair Siding", "page108_siding-siding-repairs.html"),
        ("Repair a Wobbly Railing: Posts, Brackets, and Boards", "page114_railing-railing-repair.html"),
        ("Repair a Deck: Boards, Fasteners, and Structure", "page128_deck-deck-repairs.html"),
        ("Plan a Home Repair Job You Can Finish", "page100_home-repair-home-repairs.html"),
    ],
})

PAGES.append({
    "file": "page68_lighting-lighting-repairs.html",
    "url": "page68_lighting-lighting-repairs.html",
    "title": "Lighting Repair: Fix Switches, Fixtures, and Flickers",
    "desc": "A lighting repair starts with the switch and the breaker, not the fixture. Learn how to trace a flickering or dead light, and when to call an electrician.",
    "h1": "Lighting Repair: Start With Power, Then the Fixture",
    "crumb": "Lighting",
    "img": "img-light-fixture.jpg",
    "alt": "A table lamp with its shade removed next to a light bulb on a wooden table",
    "answer": "A light that will not turn on is usually a power problem, a switch problem, or a fixture problem, in that order. Check the breaker, then the switch, then the bulb, then the fixture itself. The rule that keeps you safe is simple: kill the power and verify it is dead before you touch the wiring.",
    "body": """
<h2>Work out where the power stops</h2>
<p>Three things can kill a light: no power at the breaker, a broken switch or connection, or a failed fixture or bulb. Start with the breaker panel. Find the circuit that controls the light and see whether the lever is fully on. A breaker that is tripped often sits halfway between on and off. Turn it fully off, then back on. If it trips again immediately, stop. That is a fault, not a switch problem.</p>
<p>If the breaker is on and the light is still dead, test the switch. With the power off at the breaker, remove the switch cover and check for a loose wire or a scorched connection. A switch that is warm, discolored, or buzzing is not a switch to keep using. Replace it with the same rating and type, or call an electrician if the wiring looks damaged.</p>
<p>Test the bulb in a different fixture before you buy a new one. A bulb that is dead in one lamp may work in another, and a socket that is loose may need the bulb seated properly. If the bulb works elsewhere and the light still does not, the problem is the fixture or the wiring to it.</p>

<h2>Flickering is a different problem</h2>
<p>A light that flickers can be a loose bulb, a failing switch, a dimmer that is not compatible with the bulbs, or a voltage problem in the house. Start with the bulb. Tighten it, and if the light is on a dimmer, try a different bulb type or a dimmer rated for LED or CFL. A dimmer and an incompatible bulb can flicker badly and shorten the bulb's life.</p>
<p>If the flicker follows a specific appliance, such as a refrigerator or a microwave, it may be a voltage drop or a loose neutral. That is an electrician's job, especially if the lights dim when a large motor starts. If the flicker happens in several rooms at once, the problem is probably in the panel or the service, not in any one fixture. Do not keep resetting a breaker that trips when a large load runs.</p>
<p>A loose neutral can be dangerous. It can cause lights to dim or brighten, outlets to work oddly, and appliances to misbehave. If you see signs of that, stop using the circuit and call an electrician. This is not a bulb or switch issue.</p>

<h2>Replacing a fixture without losing the circuit</h2>
<p>Turn off the breaker and test the wires at the fixture with a non-contact tester or a multimeter. Cap or tape the live wires so they cannot touch anything. Take a photo of the wiring before you disconnect it. Match the wire colors and the mounting method. A new fixture must be supported by the box, not by the rods or the canopy.</p>
<p>Check the box rating. An old plastic box may not be strong enough for a heavy fixture, and a box that is not grounded may need a different approach. Use the weight rating on the fixture and the box. If the box is damaged or the wiring is brittle, replace the box or call an electrician.</p>
<p>Match the light source to the room. A fixture that draws too much heat can damage insulation or a shade. Check the maximum wattage on the fixture label and use bulbs that stay within it. With LEDs, the actual heat is lower, but the fixture's rating still matters.</p>

<h2>When the wiring needs an electrician</h2>
<p>Call an electrician if you see scorched plugs or outlets, a burning smell, a switch that is hot to the touch, or wiring that is aluminum, knob-and-tube, or hidden in a wall and damaged. Also call if the breaker trips, the light flickers across the house, or you are not comfortable working with the power off. A licensed electrician can test the circuit, check the panel, and find the fault.</p>
<p>A few repairs are worth paying for because the risk is high. Aluminum wiring, a damaged service cable, a panel that is overheating, or a light circuit that shares a neutral with another circuit are not beginner jobs. The cost of an inspection is small next to a fire or a shock.</p>
""",
    "before": "Turn off the breaker and verify the power is dead at the fixture before you touch the wires. Use a tester, not your finger, and keep the area dry. Stop if the wiring is aluminum, knob-and-tube, scorched, or you cannot identify the circuit.",
    "faqs": [
        ("Why did my light stop working but the breaker is on?", "The breaker may not be the one that controls that light, or the switch may be the problem. Check the breaker label, then test the switch with the power off. If the switch is good, the fixture or the wiring to it is the likely cause."),
        ("Can I fix a flickering light myself?", "Often, yes. Tighten the bulb, replace it, and check whether a dimmer or a loose connection is involved. If the flicker is tied to an appliance or happens in several rooms, stop and call an electrician. A loose neutral is a safety issue."),
        ("What size bulb can I put in a fixture?", "Use the maximum wattage printed on the fixture or in the manual. A higher-wattage bulb can produce too much heat and damage the fixture. With LEDs, check that the bulb is rated for an enclosed fixture if it is one."),
        ("How do I know if the switch is bad?", "With the power off, test the switch for continuity, or replace it with a known-good switch of the same type. If the light works with a new switch, the old switch was the problem. If the light is still dead, the issue is elsewhere in the circuit."),
    ],
    "cta_title": "Find the next repair",
    "cta_text": "Browse more home guides, or use these checks when you are deciding whether a lighting job stays small or needs an electrician.",
    "related": [
        ("How to Paint a Room", "page14-paint.html"),
        ("How to Repair a Door", "page82_doors-doors-repair.html"),
        ("How to Change Your HVAC Air Filter", "page04-hvac-filter.html"),
        ("Build a Raised Garden Bed", "page19-garden-bed.html"),
        ("Repair a Wobbly Railing: Posts, Brackets, and Boards", "page114_railing-railing-repair.html"),
    ],
})

PAGES.append({
    "file": "page130_hearing-hearing-repairs.html",
    "url": "page130_hearing-hearing-repairs.html",
    "title": "Hearing Aid Repair: Cleaning, Feedback, and Replacement",
    "desc": "Most hearing aid problems are cleaning, wax, or fit issues. Learn what to check at home, how to stop feedback, and when a repair or replacement makes sense.",
    "h1": "Hearing Aid Repair: What You Can Check and What to Hand Back",
    "crumb": "Hearing Aids",
    "img": "img-hearing-aid.jpg",
    "alt": "A hearing aid and its small cleaning brush on a clean cloth",
    "answer": "Most hearing aid problems are not failures. They are wax, a poor fit, a dead battery, or a setting that no longer matches the room. Check those first. If the device is cracked, the receiver is damaged, or the problem returns after cleaning, a repair shop or the manufacturer needs to look at it.",
    "body": """
<h2>Start with the things that mimic a repair</h2>
<p>Before you open anything, confirm the basics. A rechargeable aid that has been off for a week may simply need a full charge. A battery aid may have a dead cell. Check the battery door, the contacts, and the charging contacts. Clean the contacts with a dry cloth and try again. A device that works with a fresh battery and a different program may be working fine, and the problem is the setting or the fit, not the hardware.</p>
<p>Wax is the most common cause of weak sound. It can block the microphone, the receiver, or the wax guard. Look into the opening with a light and a small mirror. If you see wax, clean the outside of the device with a soft, dry cloth and use the tool that came with it. Do not use water, and do not push a probe into the ear.</p>

<h2>Cleaning that actually helps</h2>
<p>Daily care is simple. Wipe the outside with a dry, soft cloth. Brush wax off the receiver and the microphone opening with the supplied brush. Use the wax guard if the device has one, and replace it when it is full. For a behind-the-ear device, keep the tubing clear and check for cracks or moisture. For an in-the-ear device, clean the shell and the vent.</p>
<p>Do not use alcohol or household cleaners on the device unless the manufacturer says it is safe. Alcohol can damage the materials and the finish. Do not put the device in water, and do not use a hair dryer on a hot setting. If the device got wet, follow the manufacturer's drying steps, and if it has a charging port, do not charge it until it is dry.</p>

<h2>Feedback and whistling</h2>
<p>A whistle or howl usually means sound is leaking back into the microphone. It can come from a poor fit, wax blocking the earmold or dome, a damaged tube, or the device being turned up too high. Try a different dome or earmold size, clean the fitting, and lower the volume for a moment. If the feedback only happens when you press the device or put it in, the fit is the problem.</p>
<p>If the feedback happens only in one ear or only with certain programs, note the situation and take it to the fitting appointment. A programming change or a new dome can solve it. Do not try to fix a cracked tube or a loose receiver with tape. That can trap moisture and make the damage worse.</p>

<h2>No sound, weak sound, or a device that cuts out</h2>
<p>Work through the basics in order: battery or charge, wax, program, and volume. If the device still does not work, the receiver, microphone, or the internal electronics may be at fault. A repair shop can test each part. Some repairs are inexpensive, such as a receiver or a tubing replacement. Others, like a mainboard failure, may cost close to the value of a new device.</p>
<p>Ask the shop or the manufacturer what the repair includes. A repair quote should say which parts are replaced, whether the device is tested after the repair, and what warranty comes with the work. Keep the receipt and the warranty card. If the device is under warranty, contact the manufacturer before paying for a repair, because a third-party repair can void coverage.</p>

<h2>Repair or replace</h2>
<p>Repair is usually the better choice when the device is newer than the repair cost, the warranty is still open, or the failure is a common part. Replacement makes sense when the repair costs close to the price of a current device, when the device no longer fits your hearing loss, or when you are making multiple repair calls. A hearing aid that fits poorly may need a new earmold or a new fitting even if the electronics are fine.</p>
<p>Bring your hearing test and a list of situations where the device is not working. That helps the shop test the right thing and helps the audiologist decide whether the problem is the device or the fit. If you are replacing the device, ask for a new fitting and a follow-up appointment. A new device that is not adjusted to your ears and your loss will disappoint you.</p>
""",
    "before": "Stop if the device is cracked, the receiver is bent or wet, or you smell burning. Do not open the case or use solvents. Keep the device dry and contact the manufacturer or a hearing aid shop.",
    "faqs": [
        ("Can I clean a hearing aid myself?", "Yes. Wipe it with a dry, soft cloth, brush wax from the receiver and microphone opening, and replace the wax guard if it has one. Follow the manufacturer's cleaning steps. Do not use water, alcohol, or a hair dryer on a hot setting."),
        ("Why does my hearing aid whistle?", "Usually the fit is too loose or wax is blocking the earmold or dome. Try a different dome or a new fitting, clean the wax, and lower the volume. If it still whistles, have the fit checked."),
        ("How much does it cost to repair a hearing aid?", "It depends on the part and the shop. A receiver, tubing, or wax-related repair is often much less than a new device. A mainboard or custom-molded repair can approach the cost of replacement. Ask for an itemized quote and the warranty before you approve it."),
        ("When should I replace instead of repair?", "Replace when the repair costs close to a current device, when the device no longer matches your hearing loss, or when repeated repairs keep coming. If the device is under warranty, contact the manufacturer first."),
    ],
    "cta_title": "See hearing aid guides",
    "cta_text": "Browse more home guides, or use these checks when you are deciding whether a hearing aid issue is cleaning, a fit change, or a repair.",
    "related": [
        ("Hearing Aid Tips: 10 Mistakes to Avoid", "page128_hearing-hearing-repair-tips.html"),
        ("Hearing Aid Checklist: Inspect Before You Start", "page132_hearing-hearing-repair-checklist.html"),
        ("Hearing Aid Repair Guide: From Symptom to Tested Fix", "page136_hearing-hearing-repair-guide.html"),
        ("Hearing Aid Repair Cost 2026: What to Expect", "page138_hearing-hearing-repair-cost.html"),
        ("Hearing Aid Repair Services: Choosing a Shop or Mail-In", "page140_hearing-hearing-repair-services.html"),
    ],
})

if __name__ == "__main__":
    for p in PAGES:
        t, d = p["title"], p["desc"]
        print(p["file"], "title", len(t), "desc", len(d))
        assert 50 <= len(t) <= 60, (p["file"], "title", len(t), t)
        assert 150 <= len(d) <= 160, (p["file"], "desc", len(d), d)
        html = render(p)
        body = html.split("<body>", 1)[1].split("</body>", 1)[0]
        text = re.sub(r"<[^>]+>", " ", body)
        words = len(text.split())
        assert words >= 550, (p["file"], "body words", words)
        assert "—" not in html, (p["file"], "em dash")
        low = html.lower()
        ai_words = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive",
                    "pivotal", "meticulous", "holistic", "actionable", "impactful", "tapestry",
                    "realm", "paradigm", "embark", "beacon", "testament", "game-changer",
                    "nestled", "vibrant", "thriving", "showcasing", "intricate", "complexities",
                    "ever-evolving", "enduring", "daunting", "synergy", "interplay", "genuinely",
                    "symphony", "load-bearing", "moreover", "furthermore", "additionally",
                    "streamline", "cutting-edge", "groundbreaking"]
        found = [w for w in ai_words if w in low]
        assert not found, (p["file"], "ai words", found)
        assert "not AI." not in html, (p["file"], "blob marker")
        assert "<li>C</li>" not in html, (p["file"], "garbled list")
        path = os.path.join(CONTENT, p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("  wrote", len(html), "bytes, body words", words)