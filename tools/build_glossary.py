#!/usr/bin/env python3
"""Build the Knox Demand glossary page from a curated term list."""
import html
import os

CONTENT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content"))

# (term, definition, category, guide link)
TERMS = [
    # General
    ("Anchor", "A fastener that holds one object to another, such as a wall anchor for a shelf or a screw anchor for a railing.", "General", "page82_doors-doors-repair.html"),
    ("Backer rod", "A foam or rope-like filler pushed into a narrow gap before caulking, so the sealant has something to grip and does not sink too deep.", "General", "page102_siding-siding-repair.html"),
    ("Caulk", "A flexible sealant used close gaps and seams around windows, doors, trim, and plumbing. It stays slightly flexible so it can move with the house.", "General", "page102_siding-siding-repair.html"),
    ("Cure", "The time it takes for a material, such as concrete, adhesive, or paint, to reach its final hardness. Cure time is usually longer than dry time.", "General", "page14-paint.html"),
    ("DIY", "Do it yourself: handling a repair or project without hiring a professional. Good DIY is scoped, safe, and within your skill level.", "General", "page100_home-repair-home-repairs.html"),
    ("Drywall", "The interior wall panel made of gypsum paper-faced board. It is finished with joint compound, tape, and paint.", "General", "page100_home-repair-home-repairs.html"),
    ("Flange", "A flat rim or collar that connects two parts or seals an opening, such as the ring around a toilet drain.", "Plumbing", "page05-unclog-sink.html"),
    ("Grade", "The slope of the ground around a house. Grading soil away from the foundation helps move water away instead of toward the basement.", "General", "page100_home-repair-home-repairs.html"),
    ("Load", "The weight or force a system, material, or circuit is expected to carry. A load-bearing wall supports weight above it.", "Electrical", "page06-electrical.html"),
    ("Maintenance", "Regular upkeep that prevents small problems from becoming expensive ones, such as filter changes, gutter cleaning, and annual checks.", "General", "page113_maintenance-maintenance.html"),
    ("Primer", "A first coat of paint or finish that improves adhesion and blocks stains. It is not always the same as a paint-and-primer product.", "General", "page14-paint.html"),
    ("Scrape", "To remove loose paint, rust, or other material with a scraper before sanding or painting.", "General", "page14-paint.html"),
    ("Sealant", "A broader term for materials that seal gaps, including caulk, silicone, and foam. The right product depends on the surface and movement.", "General", "page102_siding-siding-repair.html"),
    ("Shim", "A thin wedge used to level, fill a gap, or adjust the fit of a door, cabinet, or fixture.", "General", "page82_doors-doors-repair.html"),
    ("Stud", "A vertical framing member, usually wood or metal, behind drywall that anchors cabinets, shelves, and TVs.", "General", "page100_home-repair-home-repairs.html"),
    ("Substrate", "The surface that a coating, tile, or adhesive is applied to. A clean, sound substrate is essential for a good bond.", "General", "page14-paint.html"),
    ("Trowel", "A hand tool with a flat blade used to spread mortar, plaster, or paint.", "General", "page14-paint.html"),
    ("Weatherproofing", "Sealing and detailing a building so water, air, and weather stay out. It includes flashing, caulk, drains, and grading.", "General", "page14-paint.html"),
    ("Square", "A tool used to check 90-degree corners and mark straight lines. A framing square is common on framing and deck work.", "General", "page102_siding-siding-repair.html"),

    # Plumbing
    ("Aerator", "The screen or nozzle at the end of a faucet that mixes air with water and controls splashing. It can unscrew for cleaning.", "Plumbing", "page03-leaky-faucet.html"),
    ("Cartridge", "A valve part inside many single-handle faucets that controls water flow and temperature. A worn cartridge is a common cause of drips or stiff handles.", "Plumbing", "page03-leaky-faucet.html"),
    ("Cleanout", "An access point, often a capped cap or plug, that lets you reach a drain or sewer line to clear a clog.", "Plumbing", "page102_plumbing-repair-plumbing-repair.html"),
    ("Drip", "A small, steady leak. Drips can waste water and damage finishes, so find the source before replacing a whole fixture.", "Plumbing", "page03-leaky-faucet.html"),
    ("Drain", "A pipe or opening that carries water or waste away from a fixture. A drain can clog at the trap, the branch line, or the main line.", "Plumbing", "page05-unclog-sink.html"),
    ("Drain snake", "A flexible, coiled tool used to break up or retrieve clogs past a trap. Use gentle force and avoid scratching old pipes.", "Plumbing", "page05-unclog-sink.html"),
    ("Main line", "The primary water or drain line that serves the house. A main-line problem often affects several fixtures at once.", "Plumbing", "page102_plumbing-repair-plumbing-repair.html"),
    ("Overflow", "Water rising above the normal level in a sink, tub, or toilet. An overflow can mean a clogged drain, a bad fill valve, or a blocked vent.", "Plumbing", "page07-toilet.html"),
    ("P-trap", "The U-shaped pipe under a sink or tub that holds a pocket of water to block sewer gases. It is a common place for hair and debris to collect.", "Plumbing", "page05-unclog-sink.html"),
    ("Pressure", "The force of water in a supply line, usually measured in pounds per square inch (PSI). Too much pressure can stress fixtures and pipes.", "Plumbing", "page102_plumbing-repair-plumbing-repair.html"),
    ("Sewer line", "The pipe that carries waste from the house to the sewer or septic system. Recurring clogs in multiple drains can point to the main line.", "Plumbing", "page102_plumbing-repair-plumbing-repair.html"),
    ("Shut-off valve", "A valve that stops the flow of water to a fixture or the house. Know where the main shut-off is before a leak starts.", "Plumbing", "page03-leaky-faucet.html"),
    ("Supply line", "The pipe or tube that brings pressurized water to a fixture. Flexible supply lines are common under sinks and behind appliances.", "Plumbing", "page03-leaky-faucet.html"),
    ("Trap", "A curved section of pipe that holds water to block sewer gases. The trap is part of the drainage system, not the supply system.", "Plumbing", "page05-unclog-sink.html"),
    ("Teflon tape", "A thin thread-sealing tape used on pipe threads. Wrap it clockwise in the direction of the thread, and do not use it on compression fittings.", "Plumbing", "page03-leaky-faucet.html"),
    ("Toilet flange", "The ring that connects a toilet to the drain pipe and seals the joint. A bad flange can cause leaks, wobbling, or sewer smells.", "Plumbing", "page07-toilet.html"),
    ("Trapway", "The path water takes through a toilet bowl and trap. A partial clog in the trapway can make a toilet flush weakly.", "Plumbing", "page07-toilet.html"),
    ("Vent", "A pipe that lets air into or out of a drain system so water can flow freely. A blocked vent can cause gurgling or slow drains.", "Plumbing", "page05-unclog-sink.html"),
    ("Water hammer", "A banging or thudding noise when a valve or faucet shuts off quickly. It is often caused by fast water flow and trapped air or steam.", "Plumbing", "page05-unclog-sink.html"),
    ("Wax ring", "A seal placed between the bottom of a toilet and the flange. It keeps sewer gas and water from leaking at the base.", "Plumbing", "page07-toilet.html"),
    ("Zone valve", "A valve that controls water to a specific area, such as a sprinkler zone or a loop of radiant heat.", "Plumbing", "page53_service-plumbing-service.html"),

    # Electrical
    ("AFCI", "Arc fault circuit interrupter. A breaker or outlet designed to detect dangerous electrical arcs and shut off power before a fire starts.", "Electrical", "page08-electrical.html"),
    ("Amp", "Ampere, a unit of electrical current. A circuit's amp rating tells you how much current it can safely carry.", "Electrical", "page06-electrical.html"),
    ("Breaker", "A switch in the electrical panel that shuts off power to a circuit when it is overloaded or shorted. A breaker that trips repeatedly is a clue, not a fix.", "Electrical", "page08-electrical.html"),
    ("Circuit", "A path of wiring that delivers power from the panel to outlets, lights, and appliances. Each circuit is protected by a breaker or fuse.", "Electrical", "page06-electrical.html"),
    ("Conduit", "A rigid or flexible tube that protects electrical wires. It is common in unfinished spaces and outdoor wiring.", "Electrical", "page06-electrical.html"),
    ("Dead outlet", "An outlet that has no power. It can be a tripped breaker, a bad connection, a failed receptacle, or a problem upstream.", "Electrical", "page06-electrical.html"),
    ("Grounding", "A safety path for electrical current to reach earth. Grounding helps reduce shock and fire risk; it should be done by a qualified electrician.", "Electrical", "page06-electrical.html"),
    ("GFCI", "Ground fault circuit interrupter. A receptacle or breaker that shuts off power when it detects a current imbalance, often near water.", "Electrical", "page06-electrical.html"),
    ("Junction box", "A box that protects wire connections and gives them a safe, accessible place. Splices should not be hidden inside a wall without a box.", "Electrical", "page06-electrical.html"),
    ("Neutral", "The return path for electrical current in a circuit. A loose or burned neutral can cause odd behavior in multiple lights or outlets.", "Electrical", "page06-electrical.html"),
    ("Outlet", "A receptacle that provides power to plugged-in devices. Also called a receptacle.", "Electrical", "page06-electrical.html"),
    ("Panel", "The electrical breaker panel or fuse box that distributes power to circuits. It is not a place to diagnose if you are not trained.", "Electrical", "page08-electrical.html"),
    ("Receptacle", "Another name for an electrical outlet.", "Electrical", "page06-electrical.html"),
    ("Short", "An unintended path for electricity, often where a hot wire touches a neutral or ground. A short can trip a breaker or start a fire.", "Electrical", "page08-electrical.html"),
    ("Switch", "A device that turns a circuit on or off. A switch that is warm, buzzing, or sparks should be checked by an electrician.", "Electrical", "page68_lighting-lighting-repairs.html"),
    ("Voltage", "Electrical pressure, measured in volts. Household circuits in the U.S. commonly use 120V or 240V.", "Electrical", "page06-electrical.html"),
    ("Wire nut", "A plastic connector used to join electrical wires. Use the correct size and strip the wires to the length specified by the connector.", "Electrical", "page06-electrical.html"),

    # HVAC
    ("ACH", "Air changes per hour. It measures how many times the air in a space is replaced in one hour, which affects comfort, ventilation, and energy use.", "HVAC", "page29_hvac-hvac-maintenance.html"),
    ("AFUE", "Annual fuel utilization efficiency. A rating for how efficiently a fuel-burning heating system converts fuel into heat over a year.", "HVAC", "page29_hvac-hvac-maintenance.html"),
    ("Btu", "British thermal unit, a measure of heat energy. HVAC systems are often sized by Btu per hour for heating or cooling.", "HVAC", "page09-hvac-system.html"),
    ("Compressor", "The heart of a cooling system, usually outdoors. It pressurizes refrigerant to move heat from the house to the outside.", "HVAC", "page45_hvac-ac-repair.html"),
    ("Condensate", "Water that forms when humid air is cooled. In HVAC, it drains away through a condensate line.", "HVAC", "page29_hvac-hvac-maintenance.html"),
    ("Condenser", "The outdoor part of a cooling system that releases heat from the refrigerant. A dirty coil can reduce efficiency.", "HVAC", "page45_hvac-ac-repair.html"),
    ("Condensate drain", "The line that carries water from the cooling coil or heating coil to a drain. A clogged line can cause water damage or shut down the system.", "HVAC", "page29_hvac-hvac-maintenance.html"),
    ("CFM", "Cubic feet per minute, a measure of airflow. Duct systems need enough CFM to keep rooms comfortable.", "HVAC", "page33_hvac-duct-repair.html"),
    ("Coil", "A series of tubes and fins that absorbs or releases heat. The evaporator cools air; the condenser releases heat.", "HVAC", "page29_hvac-hvac-maintenance.html"),
    ("Duct", "A channel that carries conditioned air through the house. Leaks, poor design, and blocked returns can weaken comfort and efficiency.", "HVAC", "page33_hvac-duct-repair.html"),
    ("Evaporator", "The coil that absorbs heat from indoor air. It is usually indoors and can collect dirt or condensate.", "HVAC", "page29_hvac-hvac-maintenance.html"),
    ("Filter", "A screen that traps dust, pollen, and other particles. A clean filter protects equipment and improves airflow.", "HVAC", "page04-hvac-filter.html"),
    ("Heat pump", "A system that moves heat instead of creating it, so it can heat and cool a home. It works best when matched to the climate and home.", "HVAC", "page31_hvac-heat-pump-repair.html"),
    ("Humidity", "The amount of moisture in the air. Comfort and indoor air quality depend on both temperature and humidity.", "HVAC", "page29_hvac-hvac-maintenance.html"),
    ("MERV", "Minimum efficiency reporting value. It rates how well a filter captures particles; higher is not always better for airflow.", "HVAC", "page04-hvac-filter.html"),
    ("Plenum", "A large air box or space that distributes air from a furnace or air handler into the ductwork.", "HVAC", "page33_hvac-duct-repair.html"),
    ("Refrigerant", "The fluid that absorbs and releases heat in a cooling system. It should be handled by a licensed technician.", "HVAC", "page45_hvac-ac-repair.html"),
    ("Return air", "Air pulled back to the HVAC system to be cooled or heated again. A blocked return can make the system work harder.", "HVAC", "page33_hvac-duct-repair.html"),
    ("SEER", "Seasonal energy efficiency ratio. A rating for cooling efficiency; higher generally means less energy use, but real savings depend on the system and home.", "HVAC", "page29_hvac-hvac-maintenance.html"),
    ("Thermostat", "The control that tells the HVAC system when to heat, cool, or fan. Smart thermostats can schedule and monitor, but they do not fix a bad system.", "HVAC", "page35_hvac-thermostat-installation.html"),
    ("Zone", "A separate area of a home with its own HVAC control. Zoning can help when one thermostat cannot serve the whole house well.", "HVAC", "page29_hvac-hvac-maintenance.html"),

    # Roof & Exterior
    ("Attic", "The space between the ceiling and the roof. It needs insulation, ventilation, and safe access; it is not storage unless it is designed for it.", "Roof & Exterior", "page64_hvac-insulation-repair.html"),
    ("Chimney", "The structure that vents smoke and gases from a fireplace or appliance. Masonry chimneys need inspection for cracks, liners, and caps.", "Roof & Exterior", "page34_fireplace-fireplace-repair.html"),
    ("Condensation", "Water vapor that turns into liquid when it cools. It can appear on windows, ducts, and cold surfaces and often points to humidity or insulation issues.", "Roof & Exterior", "page29_hvac-hvac-maintenance.html"),
    ("Course", "A row of shingles, brick, block, or another overlapping material. Courses are laid in a pattern so water flows over them.", "Roof & Exterior", "page10-roof-gut.html"),
    ("Deck", "A raised outdoor platform built for walking or sitting. Deck repairs include framing, decking, railings, and fasteners.", "Roof & Exterior", "page122_deck-deck-repair.html"),
    ("Downspout", "The pipe that carries water from a gutter down to the ground or a drainage system. A blocked downspout can cause siding and foundation problems.", "Roof & Exterior", "page10-roof-gut.html"),
    ("Eave", "The lower edge of a roof that overhangs the wall. The soffit is underneath the eave.", "Roof & Exterior", "page102_siding-siding-repair.html"),
    ("Fascia", "The board running along the edge of a roof, often behind the gutter. It helps support the gutter and protects the roof edge.", "Roof & Exterior", "page102_siding-siding-repair.html"),
    ("Fastener", "A screw, nail, bolt, or clip that holds materials together. The right fastener matters for holding power, corrosion, and code.", "Roof & Exterior", "page102_siding-siding-repair.html"),
    ("Flashing", "Metal or a membrane installed at joints and edges to shed water away from the building. It is a common leak point around chimneys and skylights.", "Roof & Exterior", "page10-roof-gut.html"),
    ("Gutters", "The troughs attached to the roof edge that collect rainwater and direct it to downspouts. They need cleaning and the right slope.", "Roof & Exterior", "page10-roof-gut.html"),
    ("Ice dam", "A ridge of ice that forms at the roof edge when warm air melts snow and the water refreezes. It can force water under shingles and into the house.", "Roof & Exterior", "page10-roof-gut.html"),
    ("Joist", "A horizontal framing member that supports floors, ceilings, or roofs. Joists are spaced at regular intervals and carry loads.", "Roof & Exterior", "page100_home-repair-home-repairs.html"),
    ("Mulch", "Material spread over soil to retain moisture, control weeds, and improve appearance. Keep it away from siding and tree trunks.", "Roof & Exterior", "page19-garden-bed.html"),
    ("Rafter", "A roof framing member that supports the roof sheathing. Rafters are sloped and form the basic shape of the roof.", "Roof & Exterior", "page10-roof-gut.html"),
    ("Ridge", "The highest line where two roof slopes meet. Ridge caps and ventilation help protect and ventilate the roof.", "Roof & Exterior", "page10-roof-gut.html"),
    ("Rot", "Wood decay caused by fungi when wood stays wet. Rot spreads, so find and fix the moisture source before replacing the wood.", "Roof & Exterior", "page102_siding-siding-repair.html"),
    ("Siding", "The exterior wall covering, such as vinyl, wood, fiber cement, or metal. It protects the house and affects how water drains.", "Roof & Exterior", "page102_siding-siding-repair.html"),
    ("Soffit", "The underside of an eave or roof overhang. Soffits can provide ventilation or be enclosed; they need drainage and proper attachment.", "Roof & Exterior", "page102_siding-siding-repair.html"),
    ("Trim", "The finished edge around doors, windows, and other openings. Trim covers gaps and gives a clean look.", "Roof & Exterior", "page102_siding-siding-repair.html"),
    ("Valley", "The V-shaped area where two roof slopes meet. Valleys need careful flashing and cleaning so water drains properly.", "Roof & Exterior", "page10-roof-gut.html"),
    ("Vapor barrier", "A material that slows the flow of water vapor through a wall or ceiling. It is not the same as insulation and must be placed correctly.", "Roof & Exterior", "page64_hvac-insulation-repair.html"),
    ("Weatherstrip", "A narrow strip that seals the gap around a door or window to reduce drafts and water intrusion.", "Roof & Exterior", "page62_windows-windows-repair.html"),

    # Foundation & Structure
    ("Basement", "The part of a house built below grade. Basements need waterproofing, drainage, and proper grading to stay dry.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),
    ("Clay soil", "Soil that expands when wet and shrinks when dry. In Knoxville, expansive clay can move foundations and cause cracks.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),
    ("Crawlspace", "A shallow, accessible space under a house, usually with a dirt or poured floor. It needs ventilation, moisture control, and safe access.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),
    ("Crack", "A split in a material. Hairline cracks are often cosmetic; wide, growing, or stair-step cracks in a foundation need a professional look.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),
    ("Efflorescence", "White, powdery stains on concrete or masonry caused by water carrying salts to the surface. It is usually a moisture problem, not a structural one by itself.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),
    ("Footing", "The widened base of a foundation or wall that spreads weight into the ground. A bad footing can lead to settlement.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),
    ("Foundation", "The base of a house that transfers its weight to the ground. Foundations can be slabs, basements, or crawlspaces, and they need the right soil and drainage.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),
    ("Load-bearing", "A structural element that supports weight. Removing or cutting a load-bearing wall or beam can be dangerous and usually needs an engineer.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),
    ("Piers", "Supports under a foundation or beam that transfer load to the ground. Piers are used in some foundation repair systems.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),
    ("Settlement", "When a foundation moves downward, often unevenly. Settlement can cause cracks, sticking doors, and gaps around openings.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),
    ("Slab", "A concrete floor foundation poured directly on grade. Slab homes can still have plumbing and drainage issues under the slab.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),
    ("Sump pump", "A pump in a sump pit that removes groundwater from a basement or crawlspace. It needs a power backup plan in storms.", "Foundation & Structure", "page100_home-repair-home-repairs.html"),

    # Safety
    ("Carbon monoxide", "An odorless, colorless gas that can come from fuel-burning appliances. A CO alarm is a safety device, not a substitute for maintenance.", "Safety", "page13-safety.html"),
    ("Emergency shutoff", "A valve or switch that stops a utility or system quickly. Know where the water, gas, and electrical shutoffs are before an emergency.", "Safety", "page15-checklist.html"),
    ("Extinguisher", "A device for putting out small fires. It has a limited range and is not a substitute for evacuation or a fire department.", "Safety", "page13-safety.html"),
    ("First aid", "Basic care for minor injuries or sudden illness. Keep a kit stocked and know when to call for professional help.", "Safety", "page15-checklist.html"),
    ("Gas smell", "A warning sign of a possible gas leak. Do not flip switches or use flames; leave the area and call the gas utility or emergency services.", "Safety", "page13-safety.html"),
    ("Lock", "A device that secures a door, gate, or cabinet. Locks are part of home security, but they do not replace good lighting and habits.", "Safety", "page13-safety.html"),
    ("Smoke detector", "A device that senses smoke and sounds an alarm. Test it regularly and replace the unit or battery as the manufacturer directs.", "Safety", "page13-safety.html"),
    ("Utility", "A service such as water, electricity, gas, or internet. Utility shutoffs and meters are part of home safety and maintenance.", "Safety", "page15-checklist.html"),

    # Buying & Selling
    ("Appraisal", "An expert estimate of a property's value, usually ordered by a lender. It can affect loan amount and the sale.", "Buying & Selling", "page02-preapproval.html"),
    ("Closing", "The final step in a real estate transaction when ownership transfers and funds are exchanged.", "Buying & Selling", "page01-afford.html"),
    ("Closing costs", "Fees and expenses paid at closing, such as lender, title, appraisal, and recording costs. They are separate from the purchase price.", "Buying & Selling", "page01-afford.html"),
    ("Contingencies", "Conditions in a sale contract, such as inspection or financing, that allow a buyer to back up under certain circumstances.", "Buying & Selling", "page01-afford.html"),
    ("DTI", "Debt-to-income ratio. A lender compares your monthly debt payments to your gross monthly income to assess risk.", "Buying & Selling", "page01-afford.html"),
    ("Earnest money", "A deposit a buyer puts down to show good faith. It is held in escrow and may be applied to the purchase price.", "Buying & Selling", "page01-afford.html"),
    ("Escrow", "A neutral account that holds funds or documents during a transaction until conditions are met.", "Buying & Selling", "page01-afford.html"),
    ("Inspection", "A visual evaluation of a home's condition by a qualified inspector. It is not a structural engineering report or a guarantee.", "Buying & Selling", "page02-preapproval.html"),
    ("Pre-approval", "A lender's written estimate of how much you may borrow, based on a review of income, assets, and credit. It is not a guarantee of a loan.", "Buying & Selling", "page02-preapproval.html"),
    ("Pre-qualification", "A basic assessment of how much you might be able to borrow, often based on self-reported information. It is usually less rigorous than pre-approval.", "Buying & Selling", "page02-preapproval.html"),
    ("Rate lock", "An agreement to hold a specific interest rate for a set period, subject to the lender's conditions. Rates can change after the lock expires.", "Buying & Selling", "page02-preapproval.html"),
    ("Title", "Legal ownership of property. A title search and title insurance help confirm ownership and protect against defects.", "Buying & Selling", "page01-afford.html"),
]


def esc(value):
    return html.escape(str(value), quote=True)


def letter_for(term):
    ch = term[0].upper()
    return ch if ch.isalpha() else "#"


def build():
    letters = []
    seen = set()
    for term, _, _, _ in TERMS:
        letter = letter_for(term)
        if letter not in seen:
            seen.add(letter)
            letters.append(letter)
    letters.sort()

    letter_buttons = ['<button class="letter-btn active" data-letter="All">All</button>']
    for letter in letters:
        letter_buttons.append(f'<button class="letter-btn" data-letter="{esc(letter)}">{esc(letter)}</button>')

    category_counts = {}
    for _, _, cat, _ in TERMS:
        category_counts[cat] = category_counts.get(cat, 0) + 1
    categories = ["All"] + sorted(category_counts)
    category_buttons = []
    for cat in categories:
        label = "All terms" if cat == "All" else f"{esc(cat)} ({category_counts.get(cat, 0)})"
        category_buttons.append(f'<option value="{esc(cat)}">{label}</option>')

    cards = []
    for term, definition, category, link in sorted(TERMS, key=lambda x: x[0].lower()):
        letter = letter_for(term)
        cards.append(
            f'<article class="term-card" data-term="{esc(term.lower())}" data-letter="{esc(letter)}" data-cat="{esc(category)}">'
            f'<div class="term-head">'
            f'<h3 class="term-name">{esc(term)}</h3>'
            f'<span class="term-cat">{esc(category)}</span>'
            f'</div>'
            f'<p class="term-def">{esc(definition)}</p>'
            f'<a class="term-link" href="{esc(link)}">Read the related guide →</a>'
            f'</article>'
        )

    terms_html = "\n".join(cards)
    letters_html = "\n      ".join(letter_buttons)
    missing = [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if c not in seen]
    if missing:
        letters_html += f'\n      <p class="letter-note">No terms start with {", ".join(missing)}.</p>'
    categories_html = "\n        ".join(category_buttons)

    page = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Glossary | Knox Demand</title>
<meta name="description" content="A plain-English glossary of home repair terms for Knoxville homeowners. Look up caulk, P-trap, GFCI, MERV, frost-free, and more, with links to the related guides." />
<meta property="og:title" content="Glossary | Knox Demand">
<meta property="og:description" content="Plain-English definitions for the home repair terms you see on quotes, labels, and contractor calls.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://3cae537a.knox-demand.pages.dev/glossary.html">
<meta property="og:image" content="https://3cae537a.knox-demand.pages.dev/img-home.png">
<meta name="robots" content="index, follow" />
<meta name="author" content="Knox Demand">
<link rel="stylesheet" href="site.css" />
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "WebPage",
  "name": "Glossary | Knox Demand",
  "description": "Plain-English definitions of common home repair terms for Knoxville homeowners."
}}
</script>
</head>
<body>

<header class="site-header">
  <div class="header-inner">
    <a href="index.html" class="brand">
      <span class="brand-mark">🏠</span>
      <span class="brand-text">
        <strong>Knox Demand</strong>
        <span>Homeowner guides</span>
      </span>
    </a>
    <nav class="nav-main" aria-label="Main">
      <a href="index.html">Home</a>
      <a href="browse.html">Browse</a>
      <a href="search.html">Search</a>
      <a href="glossary.html" aria-current="page">Glossary</a>
      <a href="business.html">For Business</a>
    </nav>
    <div class="header-cta">
      <a href="business.html" class="btn-business">Work with me</a>
    </div>
  </div>
</header>

<main>
  <section class="glossary-hero">
    <div class="container">
      <p class="eyebrow">Plain-English dictionary</p>
      <h1>Glossary: Home Repair Terms</h1>
      <p>You will hear these words on a quote, a label, a phone call, or a work site. Each entry gives you the short version and a link to the guide that explains the job. If a term points to gas, electrical panels, structural work, or a main sewer line, treat it as a pro job until a licensed professional says otherwise.</p>
    </div>
  </section>

  <div class="glossary-toolbar">
    <div class="inner">
      <div class="letter-nav" role="group" aria-label="Filter by first letter">
        %%LETTERS%%
      </div>
      <div class="filter-row">
        <label for="category-filter">Filter by category:</label>
        <select id="category-filter" class="filter-select">
          %%CATEGORIES%%
        </select>
        <span id="glossary-count" class="muted" style="font-size:13px;font-weight:700"></span>
      </div>
    </div>
  </div>

  <section class="section" style="padding-top:32px">
    <div class="container">
      <div id="glossary-list" class="glossary-list">
        %%TERMS%%
      </div>
      <div id="glossary-empty" class="term-empty" style="display:none">
        <h3 style="margin-bottom:6px">No terms match that filter.</h3>
        <p>Try another letter or category, or use the search page to look up a symptom.</p>
      </div>
    </div>
  </section>

  <section class="cta-section">
    <div class="container">
      <h2>Still stuck on the wording?</h2>
      <p>Search the guides for the job, or send a question with the term and what you are seeing.</p>
      <a href="search.html" class="btn btn-primary">Search all guides</a>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="footer-grid">
    <div class="footer-brand-content">
      <a href="index.html" class="brand">
        <span class="brand-mark">🏠</span>
        <span class="brand-text">
          <strong>Knox Demand</strong>
          <span>Homeowner guides</span>
        </span>
      </a>
      <p>Practical home repair and maintenance guides for Knoxville homeowners. Free to read, written for real houses and real budgets.</p>
    </div>
    <div class="footer-col">
      <h4>Guides</h4>
      <ul>
        <li><a href="browse.html">Browse all guides</a></li>
        <li><a href="search.html">Search guides</a></li>
        <li><a href="glossary.html">Glossary</a></li>
        <li><a href="page01-afford.html">Buying &amp; selling</a></li>
        <li><a href="page09-hvac-system.html">HVAC &amp; climate</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h4>Knox Demand</h4>
      <ul>
        <li><a href="about.html">About us</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a href="privacy.html">Privacy policy</a></li>
        <li><a href="terms.html">Terms of service</a></li>
        <li><a href="business.html">For Business</a></li>
      </ul>
    </div>
    <div class="footer-col footer-newsletter">
      <h4>Stay updated</h4>
      <p>Get a short note when a new guide is posted.</p>
      <form class="newsletter-form" onsubmit="alert('Thanks — this demo form does not collect emails yet.'); return false;">
        <input type="email" placeholder="Your email" aria-label="Your email" />
        <button type="submit">Subscribe</button>
      </form>
    </div>
  </div>
  <div class="footer-bottom">
    <span>© 2026 Knox Demand. All rights reserved.</span>
    <span>Made in Knoxville, TN · <a href="business.html" style="color:#9fb0bd">For Business</a></span>
  </div>
</footer>

<script>
  (function(){
    var cards = Array.prototype.slice.call(document.querySelectorAll('.term-card'));
    var letters = Array.prototype.slice.call(document.querySelectorAll('.letter-btn'));
    var filter = document.getElementById('category-filter');
    var count = document.getElementById('glossary-count');
    var empty = document.getElementById('glossary-empty');
    var activeLetter = 'All';
    var activeCat = 'All';

    function apply(){
      var visible = 0;
      cards.forEach(function(card){
        var okLetter = activeLetter === 'All' || card.getAttribute('data-letter') === activeLetter;
        var okCat = activeCat === 'All' || card.getAttribute('data-cat') === activeCat;
        var show = okLetter && okCat;
        card.style.display = show ? '' : 'none';
        if (show) visible++;
      });
      count.textContent = visible + ' term' + (visible === 1 ? '' : 's');
      empty.style.display = visible === 0 ? '' : 'none';
    }

    letters.forEach(function(btn){
      btn.addEventListener('click', function(){
        activeLetter = btn.getAttribute('data-letter');
        letters.forEach(function(b){ b.classList.remove('active'); });
        btn.classList.add('active');
        apply();
      });
    });

    if (filter) {
      filter.addEventListener('change', function(){
        activeCat = filter.value;
        apply();
      });
    }

    apply();
  })();
</script>
</body>
</html>
"""

    return (
        page.replace("%%LETTERS%%", letters_html)
        .replace("%%CATEGORIES%%", categories_html)
        .replace("%%TERMS%%", terms_html)
    )


if __name__ == "__main__":
    out = os.path.join(CONTENT, "glossary.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(build())
    # Fix the JSON helper: the template above used json.dumps but did not import json in scope.
    print("wrote", out, os.path.getsize(out), "bytes")
    print("terms:", len(TERMS))