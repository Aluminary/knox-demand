"""Batch 12: hearing, jewelry, lighting, and mobile blobs rewritten as real guides."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page124_hearing-hearing-repair.html",
    "url": "page124_hearing-hearing-repair.html",
    "title": "How to Repair a Hearing Aid | Knox Demand",
    "desc": "Hearing aid whistling, quiet, or not working? Check batteries, wax, feedback, and pairing first, and know when a hearing professional is needed.",
    "h1": "How to Repair a Hearing Aid",
    "crumb": "Hearing",
    "img": "img-hearing-aid.jpg",
    "alt": "Hearing aid",
    "answer": "Most hearing aid issues are batteries, wax, feedback, or pairing. Try the safe fixes first; internal repairs and fitting changes need a hearing professional.",
    "body": """
<h2>Start with the problem</h2>
<ul class="plain">
<li><strong>No sound/quiet</strong> — battery, switch, or wax blockage.</li>
<li><strong>Whistling/feedback</strong> — fit, volume, or moisture.</li>
<li><strong>One side only</strong> — battery, wax, or device fault.</li>
<li><strong>Not pairing</strong> — app/phone settings or device mode.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Replace/check the battery and confirm the switch/program.</li>
<li>Clean the microphone and receiver openings with the supplied tools; never use a pin.</li>
<li>Remove moisture and let the device dry if it got wet (follow the maker's instructions).</li>
<li>Re-pair with the phone/app and confirm the device is recognized.</li>
</ul>

<h2>Common fixes</h2>
<ul class="plain">
<li><strong>Wax blockage</strong> — professional cleaning; do not dig.</li>
<li><strong>Feedback</strong> — re-fit or adjust volume/settings with a professional.</li>
<li><strong>Battery/contact</strong> — clean contacts or replace the battery.</li>
<li><strong>Internal repair</strong> — a hearing professional or audiologist can service/replace the device.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Battery/cleaning</td><td>$0–50</td></tr>
<tr><td>Professional cleaning/fitting</td><td>$50–200</td></tr>
<tr><td>Repair/replacement device</td><td>$200–2,000+ depending on device</td></tr>
</table>

<h2>When to see a hearing professional</h2>
<ul class="plain">
<li>Sudden hearing loss, pain, or discharge — seek medical care.</li>
<li>Persistent feedback or one-sided loss after basic checks.</li>
<li>Device repair, replacement, or fitting changes.</li>
</ul>
""",
    "before": "You have sudden hearing loss, ear pain, or drainage. Get medical care rather than trying to repair the device.",
    "faqs": [
        ("Why does my hearing aid whistle?", "Usually feedback from fit/volume; a professional can adjust the fit."),
        ("Can I clean it myself?", "Yes, with the supplied tools and gentle care; avoid inserting anything into the openings."),
        ("Why is it only on one side?", "Check battery/wax first; persistent one-sided issues need a professional check."),
        ("Can I repair it internally?", "Internal work and fitting changes should be done by a hearing professional."),
    ],
    "cta_title": "Get hearing back",
    "cta_text": "Browse more health and home maintenance guides, or check batteries/wax and book a fitting if needed.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page204_jewelry-jewelry-repair.html",
    "url": "page204_jewelry-jewelry-repair.html",
    "title": "How to Repair Jewelry | Knox Demand",
    "desc": "Loose stone, broken clasp, or tarnished jewelry? Try the safe fixes first, and know when a jeweler should do the work.",
    "h1": "How to Repair Jewelry",
    "crumb": "Jewelry",
    "img": "img-jewelry.jpg",
    "alt": "Jewelry",
    "answer": "Most jewelry issues are a loose stone, worn clasp, tarnish, or sizing. Simple fixes can be DIY; stone setting, sizing, and delicate metals need a jeweler.",
    "body": """
<h2>Start with the problem</h2>
<ul class="plain">
<li><strong>Loose stone</strong> — worn prongs or setting.</li>
<li><strong>Broken clasp/ring</strong> — metal fatigue or impact.</li>
<li><strong>Tarnish/dirt</strong> — cleaning can restore shine.</li>
<li><strong>Wrong size</strong> — resizing needed.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Inspect prongs and the setting; do not pull on a loose stone.</li>
<li>Check the clasp and solder joints for cracks.</li>
<li>Clean gently with the right cloth/cleaner for the metal; avoid abrasives on soft stones.</li>
<li>Keep precious/unknown pieces away from harsh chemicals.</li>
</ul>

<h2>Common fixes</h2>
<ul class="plain">
<li><strong>Tarnish</strong> — appropriate polishing cloth/cleaner.</li>
<li><strong>Loose stone</strong> — a jeweler should reset/re-tighten prongs.</li>
<li><strong>Clasp/spring</strong> — replace with the correct part or have a jeweler repair.</li>
<li><strong>Sizing</strong> — a jeweler resizes rings/bracelets; avoid DIY on valuable pieces.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Cleaning/polishing</td><td>$0–50</td></tr>
<tr><td>Clasp/spring repair</td><td>$25–150</td></tr>
<tr><td>Stone reset/sizing</td><td>$50–300+ depending on stone/metal</td></tr>
</table>

<h2>When to go to a jeweler</h2>
<ul class="plain">
<li>Loose or damaged stones, broken prongs, or valuable pieces.</li>
<li>Sizing, soldering, or anything involving gemstones.</li>
<li>You are unsure of the metal/stone.</li>
</ul>
""",
    "before": "A stone is falling out, the setting is bent, or the piece is valuable/antique. Stop wearing it and take it to a jeweler.",
    "faqs": [
        ("Can I tighten a loose stone myself?", "No — prongs need proper tools and setting; a jeweler should reset it."),
        ("How do I clean jewelry safely?", "Use the right cleaner for the metal/stone; avoid harsh chemicals and ultrasonic on fragile stones."),
        ("Can a ring be resized?", "Yes, by a jeweler; very large/small sizes or some stones may limit options."),
        ("When should a jeweler repair it?", "Loose stones, broken clasps, sizing, or valuable/antique pieces."),
    ],
    "cta_title": "Save the piece",
    "cta_text": "Browse more personal-item repair guides, or take loose stones/broken clasps to a jeweler.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page62_lighting-lighting-repair.html",
    "url": "page62_lighting-lighting-repair.html",
    "title": "How to Repair Lighting | Knox Demand",
    "desc": "Flickering light, dead fixture, or a faulty switch? Check bulbs, power, and connections first, and know when to call an electrician.",
    "h1": "How to Repair Lighting",
    "crumb": "Lighting",
    "img": "img-lighting.png",
    "alt": "Light fixture",
    "answer": "Most lighting issues are a bad bulb, loose connection, switch/plate, or fixture. Turn off power first; wiring or panel work needs an electrician.",
    "body": """
<h2>Start with the problem</h2>
<ul class="plain">
<li> **Flickering</strong> — bulb, connection, or dimmer compatibility.</li>
<li><strong>No light</strong> — bulb, switch, breaker, or fixture.</li>
<li><strong>Half a fixture</strong> — loose socket/connection.</li>
<li> **Buzzing/heat** — wiring/dimmer issue; stop and check.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Turn off the breaker and confirm power is off before touching wires.</li>
<li>Try a known-good bulb of the correct type.</li>
<li>Check the switch/plate and connections with power off.</li>
<li>Confirm the dimmer is compatible with the bulb.</li>
</ul>

<h2>Common fixes</h2>
<ul class="plain">
<li><strong>Bulb</strong> — replace with the correct wattage/type.</li>
<li><strong>Socket/connection</strong> — tighten/replace a loose socket or wire nut (power off).</li>
<li><strong>Switch/plate</strong> — replace the switch/plate if wiring is sound.</li>
<li><strong>Fixture</strong> — replace a failed fixture or call an electrician for wiring/panel issues.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Bulb/dimmer</td><td>$10–60</td></tr>
<tr><td>Switch/plate/socket</td><td>$15–100</td></tr>
<tr><td>Electrician wiring/panel work</td><td>$150–800+ depending on scope</td></tr>
</table>

<h2>When to call an electrician</h2>
<ul class="plain">
<li>Burning smell, heat, sparks, or repeated breaker trips.</li>
<li>Work inside the panel or on fixed wiring.</li>
<li>You are not comfortable working with power off.</li>
</ul>
""",
    "before": "You smell burning, see sparks, or the breaker keeps tripping. Turn it off at the breaker and call an electrician.",
    "faqs": [
        ("Why is my light flickering?", "Often a loose bulb/connection, dimmer compatibility, or a wiring issue."),
        ("Can I replace a light fixture myself?", "Yes, with the breaker off and the right fixtures; wiring issues need an electrician."),
        ("Why is one outlet/light out?", "Check the breaker and switch; a loose connection or failed device may need repair."),
        ("When should an electrician be called?", "Burning smell, heat, sparks, panel work, or repeated tripping."),
    ],
    "cta_title": "Get the light back",
    "cta_text": "Browse more electrical and home maintenance guides, or check the bulb and power first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page264_mobile-mobile-repair.html",
    "url": "page264_mobile-mobile-repair.html",
    "title": "How to Repair a Mobile Device | Knox Demand",
    "desc": "Phone or tablet not charging, screen, or battery? Try the safe fixes, back up first, and know when a repair shop or replacement makes sense.",
    "h1": "How to Repair a Mobile Device",
    "crumb": "Mobile",
    "img": "img-mobile-phone.jpg",
    "alt": "Mobile phone",
    "answer": "Most mobile issues are battery, charging port, screen, or water damage. Back up first; battery/screen are often DIY-friendly, board-level repair needs a pro.",
    "body": """
<h2>Start with the problem</h2>
<ul class="plain">
<li><strong>Not charging</strong> — port lint, cable, or charging circuit.</li>
<li><strong>Battery drains/ dies</strong> — battery health or a app.</li>
<li><strong>Screen/ touch issue</strong> — screen or connector.</li>
<li><strong>Water damage</strong> — power off, dry, and get it checked.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Back up the device before any repair.</li>
<li>Clean the charging port gently; lint is a common cause.</li>
<li>Try another cable/adapter and a known-good charger.</li>
<li>Check battery health/settings; replace if worn.</li>
</ul>

<h2>Common fixes</h2>
<ul class="plain">
<li><strong>Battery</strong> — replace if health is low or it shuts down.</li>
<li><strong>Charging port</strong> — clean or replace; a tech can test the flex.</li>
<li><strong>Screen</strong> — replace with the correct part; calibrate/trim afterward.</li>
<li><strong>Water damage</strong> — do not charge; dry and get a professional evaluation.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Battery replacement</td><td>$50–150</td></tr>
<tr><td>Screen replacement</td><td>$100–400 depending on model</td></tr>
<tr><td>Board-level/water damage</td><td>$150–500+; sometimes not worth it</td></tr>
</table>

<h2>When to use a repair shop</h2>
<ul class="plain">
<li>Water damage, motherboard issues, or a device that will not turn on.</li>
<li>You cannot back up or the repair is close to replacement cost.</li>
</ul>
""",
    "before": "The device got wet and is still on, or it will not power on. Do not charge it; back up when possible and seek an evaluation.",
    "faqs": [
        ("Can I replace a mobile screen myself?", "Sometimes with the correct part/tools; back up first and be careful with connectors."),
        ("Why is my device not charging?", "Clean the port and try another cable/adapter; a bad port or battery may need service."),
        ("Should I repair or replace?", "If the quote is close to a new device or the data is not worth it, replace."),
        ("What if it got wet?", "Power off, don't charge, dry it, and get a pro check; corrosion can spread."),
    ],
    "cta_title": "Save the device",
    "cta_text": "Browse more device and home maintenance guides, or back up and try the safe fixes first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")