"""Batch 10: camera, chimney, phone, and watch blobs rewritten as real guides."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page304_camera-camera-repair.html",
    "url": "page304_camera-camera-repair.html",
    "title": "How to Repair a Security Camera | Knox Demand",
    "desc": "Camera offline, blurry, or not recording? Check power, wifi, SD card, and settings first, and know when a camera or DVR job needs a pro.",
    "h1": "How to Repair a Security Camera",
    "crumb": "Security",
    "img": "img-camera.jpg",
    "alt": "Security camera",
    "answer": "Most camera problems are power, network, storage, or focus. Check the basics first; sealed lenses, antennas, and DVR/NVR work usually need a technician.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Offline</strong> — power, wifi, or network.</li>
<li><strong>Blurry or dark</strong> — lens, focus, or lighting.</li>
<li><strong>Not recording</strong> — SD card, settings, or NVR.</li>
<li><strong>No audio or distorted</strong> — mic or cable.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Check the camera's power and LED indicator.</li>
<li>Confirm wifi signal and the app's device status.</li>
<li>Check the SD card is seated and not full; format only if you accept losing footage.</li>
<li>Restart the camera and the router, then recheck.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>SD card</strong> — replace or reformat a failing card.</li>
<li><strong>WiFi/network</strong> — move the camera, adjust the router, or reconfigure the app.</li>
<li><strong>Lens/focus</strong> — clean the lens; a motorized lens may need service.</li>
<li><strong>Cable/PoE</strong> — a bad injector or cable can kill power; a tech can test.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>SD card or power adapter</td><td>$15–60</td></tr>
<tr><td>Network/config fix</td><td>$0–150</td></tr>
<tr><td>Camera or NVR replacement/install</td><td>$150–800+ depending on setup</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Camera is sealed, mounted high, or needs drilling/cabling.</li>
<li>Multiple cameras are down and the NVR may be the cause.</li>
<li>You need new cabling or a networked setup.</li>
</ul>
""",
    "before": "The camera is high or hard to reach, the unit is damaged, or you need new wiring. Stop and call a pro.",
    "faqs": [
        ("Why is my camera offline?", "Usually power, wifi, or a network change; check the LED and router first."),
        ("Why is the picture blurry?", "Clean the lens, check focus/lighting, and confirm the resolution setting."),
        ("Why is it not recording?", "Check the SD card, free space, and recording settings in the app."),
        ("Can I replace the SD card myself?", "Yes, but back up footage first and format only if needed."),
    ],
    "cta_title": "Get cameras back online",
    "cta_text": "Browse more security and home maintenance guides, or check power and network first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page302_chimney-chimney-repair.html",
    "url": "page302_chimney-chimney-repair.html",
    "title": "How to Repair a Chimney | Knox Demand",
    "desc": "Chimney smoking, weak draft, or a blocked flue? Check the cap, liner, and creosote, and know when a sweep or mason is required.",
    "h1": "How to Repair a Chimney",
    "crumb": "Chimney",
    "img": "img-chimney.jpg",
    "alt": "Chimney",
    "answer": "Chimney problems are usually draft, blockage, creosote, or cap/liner damage. Cleaning and inspection are the first steps; structural or liner work needs a pro.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Smoke into the room</strong> — draft, blockage, or a bad cap.</li>
<li><strong>Weak draft</strong> — creosote, a downdraft, or a restricted flue.</li>
<li><strong>Animal noise</strong> — nest or debris in the flue.</li>
<li><strong>Cracked or missing cap/liner</strong> — water and safety risk.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Confirm the damper opens and the fireplace is clean.</li>
<li>Look for debris or animals from a safe distance; do not reach in.</li>
<li>Check the cap and flashing for obvious damage from the ground if safe.</li>
<li>Never burn with a blocked flue; get it inspected.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Creosote/soot</strong> — sweep per the fire department's recommendation; heavy creosote needs a pro.</li>
<li><strong>Cap/rain cover</strong> — replace or repair.</li>
<li><strong>Liner</strong> — a cracked liner is a hazard; replacement is a pro job.</li>
<li><strong>Masonry</strong> — repointing or repatching by a mason.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Chimney sweep</td><td>$150–400</td></tr>
<tr><td>Cap/rain cover</td><td>$100–400</td></tr>
<tr><td>Liner or masonry repair</td><td>$1,000–5,000+ depending on scope</td></tr>
</table>

<h2>When to call a professional</h2>
<ul class="plain">
<li>Any suspected liner damage, heavy creosote, or masonry crack.</li>
<li>Animal removal from the flue.</li>
<li>After a chimney fire or a strong draft problem.</li>
</ul>
""",
    "before": "You smell smoke, see a cracked liner, or hear animals in the flue. Stop using the fireplace and call a sweep or pro.",
    "faqs": [
        ("Why does my chimney smoke into the house?", "Usually poor draft, a blockage, or a cap issue; get it inspected."),
        ("How often should a chimney be swept?", "At least once a year with use, or more with heavy creosote."),
        ("Can I clean the chimney myself?", "Basic light soot can be done with the right kit; creosote and liner work need a pro."),
        ("What causes a weak draft?", "Creosote, a downdraft, a closed damper, or weather; inspect and clear restrictions."),
    ],
    "cta_title": "Keep the fireplace safe",
    "cta_text": "Browse more home safety and maintenance guides, or schedule a sweep/inspection.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page284_phone-phone-repair.html",
    "url": "page284_phone-phone-repair.html",
    "title": "How to Repair a Phone | Knox Demand",
    "desc": "Cracked screen, dead battery, or charging issues? Try the safe fixes first, and know when to back up and take it to a repair shop.",
    "h1": "How to Repair a Phone",
    "crumb": "Phone",
    "img": "img-phone.jpg",
    "alt": "Smartphone",
    "answer": "Most phone issues are screen, battery, charging port, or water damage. Back up first; screen and battery are often DIY-friendly, while board-level repair needs a pro.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Cracked screen</strong> — touch/display issue; replace the screen.</li>
<li><strong>Battery drains fast</strong> — battery health or a background app.</li>
<li><strong>Won't charge</strong> — port lint, cable, or charging circuit.</li>
<li><strong>Water damage</strong> — power off, dry, and get it checked.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Back up the phone before any repair.</li>
<li>Clean the charging port with a non-metal tool; lint is a common cause.</li>
<li>Try a different cable/adapter and a known-good charger.</li>
<li>Check battery health in settings; replace if worn.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Screen</strong> — replace with the correct part; calibrate/trim afterward.</li>
<li><strong>Battery</strong> — replace if health is low or it shuts down.</li>
<li><strong>Charging port</strong> — clean or replace; a tech can test the flex.</li>
<li><strong>Water damage</strong> — do not charge; let it dry and get a pro evaluation.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Battery replacement</td><td>$50–150</td></tr>
<tr><td>Screen replacement</td><td>$100–400 depending on model</td></tr>
<tr><td>Board-level/water damage</td><td>$150–500+; sometimes not worth it</td></tr>
</table>

<h2>When to call a repair shop</h2>
<ul class="plain">
<li>Water damage, motherboard issues, or a screen on a high-end phone.</li>
<li>You cannot back up or the phone will not turn on.</li>
<li>The repair cost is close to a new phone.</li>
</ul>
""",
    "before": "The phone got wet and is still on, or it will not power on. Do not charge it; back up when possible and seek a repair evaluation.",
    "faqs": [
        ("Can I replace my phone screen myself?", "Sometimes, with the correct part and tools; back up first and be careful with adhesives."),
        ("Why is my phone not charging?", "Clean the port and try another cable/adapter; a bad port or battery may need service."),
        ("Should I repair or replace?", "If the quote is close to a new phone or the data is not worth it, replace."),
        ("What if it got wet?", "Power off, don't charge, dry it, and get a pro check; corrosion can spread."),
    ],
    "cta_title": "Save your phone",
    "cta_text": "Browse more device and home maintenance guides, or back up and try the safe fixes first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page164_watch-watch-repair.html",
    "url": "page164_watch-watch-repair.html",
    "title": "How to Repair a Watch | Knox Demand",
    "desc": "Watch not keeping time, stopped, or screen issues? Check the battery, strap, and settings, and know when a watchmaker or module replacement is needed.",
    "h1": "How to Repair a Watch",
    "crumb": "Watch",
    "img": "img-watch.jpg",
    "alt": "Watch",
    "answer": "Most watch issues are the battery, strap, crown, or settings. Quartz battery swaps are easy; mechanical service and module replacement need a watchmaker.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Stopped</strong> — battery or movement.</li>
<li><strong>Slow/fast</strong> — regulation or magnet exposure.</li>
<li><strong>Screen issue</strong> — crystal, digitizer, or connector.</li>
<li><strong>Strap/band</strong> — replace the strap or spring bar.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Check the crown/buttons and any time-zone/settings mode.</li>
<li>For quartz, check battery voltage/health; a simple swap often fixes it.</li>
<li>Confirm it is not in a reset or smartwatch pairing mode.</li>
<li>Keep water exposure in mind; check the crown seal.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Battery</strong> — replace with the correct size; avoid shorting contacts.</li>
<li><strong>Strap/spring bar</strong> — replace with the right lug width.</li>
<li><strong>Crystal/screen</strong> — replace if chipped or cracked.</li>
<li><strong>Movement/service</strong> — a watchmaker can clean, lubricate, or replace the module.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Battery</td><td>$15–60</td></tr>
<tr><td>Strap/crystal</td><td>$20–150</td></tr>
<tr><td>Movement/service or module</td><td>$100–500+ depending on watch</td></tr>
</table>

<h2>When to call a watchmaker</h2>
<ul class="plain">
<li>Mechanical/automatic movement issues.</li>
<li>Water damage or a stopped movement with a valuable watch.</li>
<li>Module replacement or precision regulation.</li>
</ul>
""",
    "before": "The watch has been in water or the case is cracked. Stop wearing it and get it checked before moisture gets in.",
    "faqs": [
        ("Why did my watch stop?", "Usually the battery; check age and swap it if needed."),
        ("Can I change the battery myself?", "Often yes with the right tool, but risk shorting/ damaging the movement."),
        ("Why is my watch fast or slow?", "Regulation, magnets, or wear; a watchmaker can adjust/service it."),
        ("When should a watch be serviced?", "Every few years for mechanical watches, or when accuracy/operation declines."),
    ],
    "cta_title": "Keep time",
    "cta_text": "Browse more device and personal-item repair guides, or try the battery/settings first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")