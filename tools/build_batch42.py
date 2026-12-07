"""Batch 42: storage, home service selection, and garage heating guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page140_storage-storage-repairs.html",
    "url": "page140_storage-storage-repairs.html",
    "title": "Storage Unit Repairs: Doors, Tracks, Moisture, and Pests",
    "desc": "Fix a sticking storage door, adjust tracks and rollers, stop damp and odors in a unit, keep pests out of stored belongings, with practical steps and costs.",
    "h1": "Storage Unit and Home Storage Repairs: Doors, Tracks, Moisture, and Pests",
    "crumb": "Storage and Storage Units",
    "img": "img-storage.jpg",
    "alt": "A homeowner checking a rolling storage door track and roller in a garage storage area",
    "answer": "Storage problems usually fall into three groups: the door or track mechanism, moisture and odor, and pests. A door that sticks is often a track, roller, or alignment issue rather than a broken door. Damp comes from a missing seal, poor drainage, or units placed against a wall that holds water. Pests follow easy access and food, so sealing and storage habits matter as much as treatment. Fix the cause, then the symptom, and test each repair before moving stored items back in.",
    "body": """
<h2>What storage repairs cover</h2>
<p>Storage work covers two different situations: a home storage area such as a garage, closet, or shed, and a rented or owned storage unit. The door and track problems are similar in both. The climate is not. A garage swings hot in summer and cold in winter, a unit stays cooler and more stable, and a basement or closet can hold humidity that a garage does not. Start by identifying which one you have, because the fix for a damp closet is ventilation and air movement, while the fix for a damp unit is often a seal, a dehumidifier, or drainage.</p>
<p>Most storage repairs are mechanical and small. A roller that has popped off a track, a hinge that has loosened, a weatherstrip that has cracked, or a latch that no longer lines up can be handled with basic tools. A door that has come off its track, a spring that is stretched or broken, or a door that will not stay level is a different job. Heavy rolling doors use springs under tension, and a mistake with those springs can cause serious injury. If the door is heavier than you can lift comfortably, or if you hear a cable snap, stop and call a door service.</p>

<h2>Diagnose the door problem first</h2>
<p>Watch the door move slowly and listen to where it catches. A door that drags on one side usually has an uneven track or a roller that is worn on that side. A door that binds at the same height every time points to a track that has come out of its bracket or a floor that has settled. A door that closes but will not latch is often a strike plate that has shifted or a hinge that has pulled away from the frame.</p>
<p>Check the rollers before the tracks. Rollers are the small wheels that ride in the track, and they wear or pop out of the channel. Look for a roller sitting at an angle, a wheel with flat spots, or a track with a gap where a roller should be. Clean the track with a stiff brush and a damp cloth, then check that the track is still bolted to the wall or ceiling. A track that has pulled loose will keep catching the door no matter how well you clean it.</p>
<p>Test the door by hand if the opener is disconnected. Lift it slowly at the bottom corner. If one side is much heavier, the door is out of level or a roller has failed. If the door feels springy or jumps, the spring or cable system needs attention. Do not test a door with a broken cable by pulling harder; the cable can part and the door can drop.</p>

<h2>Tracks, rollers, and hinges</h2>
<p>Rollers are usually the first part to fail. A roller that is worn flat will make the door scrape, and a roller that has jumped the track will jam. Replace the roller rather than forcing it back into the channel if the wheel is cracked or flat. Match the roller to the door width and weight; a light roller on a heavy door will fail again. Slide the old roller out, note its orientation, and fit the new one in the same position before testing.</p>
<p>Track repair depends on the type. A track that is slightly out of alignment can be adjusted at the brackets, but only a small amount at a time. Loosen the bracket, nudge the track, and test the door before tightening fully. A track that is bent or has a broken bracket usually needs replacement. When you replace a track, keep the old one as a gauge for height and angle.</p>
<p>Hinges and bolts work loose in a door that is used often. Check the hinge pins and the bolts at the top and bottom of the door. A loose top hinge puts weight on the track and pulls it out of line over time. Tighten to the manufacturer's torque or use a thread-locking product if the bolts are the type that can take it. Replace a hinge with a bent pin rather than tightening a broken one.</p>
<p>Weatherstripping and seals keep weather out and pests out. A cracked or compressed strip lets in air, water, and insects. Pull the old strip, clean the channel, and press in a new one of the same size. If the door has a bottom sweep, check that it still touches the floor when the door is closed. A sweep that has ridden up lets light, water, and rodents through the gap.</p>

<h2>Moisture and odors in a storage unit</h2>
<p>Damp storage smells musty because moisture is trapped with organic material. Find the source before you treat the smell. Look for a door that does not seal, a corner that stays wet after rain, a floor that is colder than the walls, and a wall that has water stains or peeling paint. A unit that touches an outside wall can pick up condensation in summer and cold in winter.</p>
<p>Improve air movement first. A small fan running for a few hours a day, especially after a humid day, moves moisture that a closed unit traps. Open the door when weather allows. If the unit has a vapor barrier or a sealed floor, check that it is not torn or lifted, because a damaged barrier traps moisture under stored items.</p>
<p>Use a dehumidifier in units that stay damp. A small compressor dehumidifier works in a closed unit, but it needs power and it adds a little heat. A desiccant type works better in cold units and does not depend on airflow as much. Empty and clean the tank or drain it continuously, and check the unit's humidity with a cheap meter so you can tell whether it is working.</p>
<p>Remove porous items that hold odor, such as cardboard, fabric, and paper, if the unit is persistently damp. Cardboard softens, stains, and grows mold when it stays wet. Plastic totes with tight lids protect contents better in a humid space. Let items dry fully before they go back in, and do not stack wet or damp items against the walls.</p>

<h2>Pests in stored belongings</h2>
<p>Rodents and insects follow access and food. A gap under a door, a hole in a corner, or a unit that shares a wall with another storage space can be enough. Walk the unit and the exterior door line and look for droppings, gnaw marks, and grease trails along the floor. Check the door frame, the corners where walls meet, and any opening for wiring or pipes.</p>
<p>Seal the gaps you find with a material that rodents cannot chew through, such as metal mesh plus sealant, rather than foam alone. Foam is a good filler but not a barrier. Keep the bottom sweep intact and replace it if it is torn. Store food, pet supplies, and anything sweet in sealed containers, and clean up crumbs and spills, because a single open bag can draw pests.</p>
<p>For insects, identify the pest before treating. Silverfish, pantry beetles, and moths need different handling from a biting insect or a nest. Vacuum cracks and corners, discard infested items, and avoid spreading eggs by moving contaminated boxes into clean areas. If you find a nest or a large infestation, a pest service can treat the unit and advise on what to keep.</p>

<h2>Organizing a unit so it stays usable</h2>
<p>A unit that is packed to the ceiling is hard to use and easy to damage. Leave a path wide enough to stand in and reach the back of the unit, and put items you need often near the door. Use shelving or stacked bins that are stable, and do not stack heavy items high. Label bins on more than one side so you can read them from the aisle.</p>
<p>Keep heavy items low and light items high. Store anything that could leak, such as paint or fuel, in a container that will not spill on the rest. Use a tarp or sheet over items that are exposed to dust, but do not wrap everything, because trapped moisture can worse problems. Check the unit after the first heavy rain and again in the cold season, when seals and drainage behave differently.</p>

<h2>What storage repairs cost</h2>
<table>
<thead><tr><th>Job</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Replace a rolling door roller</td><td>$15-$40 part, $75-$200 installed</td></tr>
<tr><td>Realign or repair a track</td><td>$100-$300</td></tr>
<tr><td>Replace weatherstripping or a bottom sweep</td><td>$20-$60 part, $100-$250 installed</td></tr>
<tr><td>Repair a latch or locking mechanism</td><td>$75-$250</td></tr>
<tr><td>Treat a damp unit with ventilation and a dehumidifier</td><td>$50-$400</td></tr>
<tr><td>Pest treatment for an infested unit</td><td>$100-$300</td></tr>
<tr><td>Inspect and adjust a heavy door</td><td>$100-$250</td></tr>
<tr><td>Replace a rolling door</td><td>$400-$1,200</td></tr>
</tbody>
</table>
<p>Prices assume a standard single door and easy access. A two-car door, a high ceiling, or a unit that must be cleared first adds labor. If the door is on a slope or the track is routed around a corner, expect more.</p>

<h2>When to call a professional</h2>
<p>Call a door service for a door that has come off its track, a spring or cable that is damaged, a door that will not stay level after adjustment, or a track that is bent. Call a pest service for a nest, repeated activity, or a unit that has been infested more than once. Call a contractor for insulation work, a new door, or any repair that requires removing a door from its frame.</p>
<p>Before work starts, ask what the quote covers: parts, labor, disposal of the old parts, and any follow-up visit. For a rented unit, check the lease before making changes to the door or the walls. For a home storage area, check that you have permission to seal or drill the structure.</p>
""",
    "before": "Photograph the door and track before you adjust anything, and test the door with the opener disconnected. Do not work under a door that is held by a spring or cable you have not checked, and do not stand on a ladder while the door is moving.",
    "faqs": [
        ("How do I stop a storage door from sticking?", "Clean the track, check that the track is still bolted in place, and look at the rollers. A door that drags on one side usually has a worn roller or an uneven track. Adjust the track a little at a time and test after each change."),
        ("Why does my storage unit smell musty?", "Moisture is trapped with stored items. Find the source first, such as a door seal, a wet corner, or a damaged vapor barrier. Improve air movement, use a dehumidifier if the unit stays damp, and store fabric and paper in sealed plastic."),
        ("Can I repair a rolling door myself?", "Small roller, hinge, and seal repairs are usually doable with basic tools. Work on the springs, cables, or a door that has come off its track only if you have experience and the right tools. Those parts are under tension."),
        ("How do I keep pests out of stored items?", "Seal gaps with metal mesh plus sealant, keep the bottom sweep intact, and store food and pet supplies in sealed containers. Identify the pest before treating, and remove infested items instead of treating around them."),
    ],
    "cta_title": "Fix the door, then the damp",
    "cta_text": "Test one change at a time, photograph the setup before you adjust it, and keep a log of what you tried. If the door drops, the track pulls out, or the damp returns after treatment, call a door or pest service and describe the problem with photos.",
    "related": [
        ("Home Maintenance: A Room-by-Room Plan for Knoxville Homes", "page113_maintenance-maintenance.html"),
        ("How to Maintain an HRV (Heat Recovery Ventilator)", "page41_hvac-heat-recovery-ventilator.html"),
        ("How to Repair a Water Heater: Complete Guide", "page56_hvac-water-heater-repair.html"),
        ("Winterize Your Home: Pipes, Faucets, and Outdoor Systems", "page18-winterize.html"),
        ("How to Change Your HVAC Air Filter", "page04-hvac-filter.html"),
    ],
})

PAGES.append({
    "file": "page114_services-service.html",
    "url": "page114_services-service.html",
    "title": "Which Type of Home Service Pro Do You Need? Practical Guide",
    "desc": "Handyman, plumber, electrician, or HVAC tech: match the trade to the job, check license and insurance, compare quotes, and avoid payment or warranty surprises.",
    "h1": "Home Services: Which Type of Pro Do You Need?",
    "crumb": "Home Services",
    "img": "img-home-services.jpg",
    "alt": "A homeowner and a contractor reviewing a repair plan in a Knoxville living room",
    "answer": "The right service depends on the trade, not on how fast someone answers the phone. A handyman is a good fit for a short list of small tasks with no special license. A plumber, electrician, or HVAC technician is the right choice for work inside a system that can leak, shock, or fail. Match the work to the trade, confirm that the person is licensed and insured for that specific job, and get the scope, price, and payment terms in writing before anyone starts.",
    "body": """
<h2>Home services are not one job</h2>
<p>The phrase home service covers a wide range of work, from painting a room to replacing a water heater. The categories differ in training, licensing, insurance, and how much risk a mistake carries. A loose cabinet door and a loose gas line are both home repairs, but they are not the same job. The first can be handled by someone with general skills and a screwdriver. The second needs a licensed technician and the right permits.</p>
<p>Start with the problem, not the trade name. Describe what is happening, where it happens, and what you have already tried. "The sink under the kitchen runs slowly and backs up" is more useful than "I need plumbing." A good provider will ask about age, water pressure, and what the drain looks like. If the answer you get is a price before any questions, be cautious.</p>

<h2>Match the trade to the problem</h2>
<p>Plumbers handle water supply lines, drains, fixtures, and water heaters. Electricians handle wiring, panels, outlets, and lighting circuits. HVAC technicians handle furnaces, air conditioners, heat pumps, and ventilation. Roofers handle the roof, flashing, and gutters. Handymen handle a mix of small tasks: door hardware, drywall patches, caulking, minor furniture assembly, and general upkeep.</p>
<p>Some work is restricted by license or permit. Changing a light fixture is usually a simple swap, but adding a circuit or working inside the panel is electrical work that requires a licensed electrician. Replacing a faucet is often a plumbing job that a handyman can do, while replacing a main supply valve or working on a gas line is not. When you are unsure, ask the provider to confirm their license and what the permit covers before they arrive.</p>

<h2>Handyman or specialist?</h2>
<p>A handyman is a generalist. That is useful when you have several small tasks, when the work does not need a specific license, or when one visit can cover a list. A specialist is worth the extra cost when the job involves a system, a safety risk, or a code requirement. A specialist also usually carries insurance for the work they do and can provide a warranty on that work.</p>
<p>Ask what a handyman is not allowed to do in your area. Rules vary by state and by the size of the job. Some places let a handyman do electrical work up to a certain amperage or replace fixtures without a permit; others do not. The answer changes with the job, so ask for the specific work rather than a general yes or no.</p>

<h2>What to ask before hiring</h2>
<p>Ask for the license number and verify it with the issuing agency. Ask for a certificate of insurance that names the work and shows the policy is current. Ask for two or three recent references for similar work, not just the provider's favorite jobs. Ask how long the business has operated and who will actually be on site.</p>
<p>Put the scope in writing: what will be done, what materials are included, who supplies them, how long it should take, and what happens if something unexpected is found. A written quote should break out labor and parts. If the price is a single number with no detail, ask how it changes if the wall opens and the problem is bigger than it looked.</p>
<p>Agree on payment before work starts. A small deposit is normal for materials, but a large deposit up front is a warning sign. Tie final payment to inspection or completion, and keep receipts. If the work needs a permit, ask who pulls it and when the inspection happens.</p>

<h2>What home service work costs</h2>
<table>
<thead><tr><th>Job</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Handyman small repair visit</td><td>$75-$150</td></tr>
<tr><td>Plumbing fixture swap, faucet or sink</td><td>$150-$500</td></tr>
<tr><td>Electrical outlet or switch replacement</td><td>$100-$250</td></tr>
<tr><td>HVAC service call and tune-up</td><td>$100-$250</td></tr>
<tr><td>Roof leak repair</td><td>$300-$1,000</td></tr>
<tr><td>Drywall patch and paint</td><td>$150-$500</td></tr>
<tr><td>Room paint, prep included</td><td>$300-$800</td></tr>
<tr><td>Home inspection before purchase</td><td>$300-$600</td></tr>
</tbody>
</table>
<p>These are ranges for typical work in a mid-size market. City rates, travel, and the condition of the house move the number. A repair that looks small can become a larger job once a wall or ceiling is opened.</p>

<h2>Red flags in a service quote</h2>
<p>Be cautious with a quote that arrives by text within minutes of a cold call, a price that is far below every other quote, or a request for cash with no receipt. Be equally cautious with a provider who will not give a license number or insurance certificate. Ask for the company name, address, and a phone number that is not only a cell.</p>
<p>Walk-away signs include pressure to sign the same day, a contract with no scope or payment schedule, and a promise that no permit is needed for work that requires one. A legitimate provider will explain what the permit covers and who pulls it. If the work involves gas, the panel, or the roof structure, ask specifically how the job meets code.</p>
<p>After the work is done, test it before final payment. Run water, flip the switch, start the system, and look for leaks or unusual noise. Keep the written warranty and note the date. If a problem appears later, the paperwork is what starts the conversation.</p>
""",
    "before": "Confirm the license and insurance before money changes hands, and get the scope and payment schedule in writing. Ask who pulls the permit and what the quote includes if a wall or ceiling opens.",
    "faqs": [
        ("What is the difference between a handyman and a specialist?", "A handyman handles a mix of small tasks that do not need a specific license. A specialist has focused training and licensing for one trade, such as plumbing, electrical, or HVAC. Choose a specialist when the work touches a system, a safety risk, or a permit."),
        ("How do I check a service provider's license?", "Ask for the license number and verify it with the state or local agency that issues it. Ask for a current insurance certificate and confirm it covers the work you are hiring. A legitimate provider can provide both without hesitation."),
        ("Should I pay a deposit before the work starts?", "A small deposit for materials is common. A large deposit up front, especially for cash with no receipt, is a warning sign. Tie final payment to inspection or completion and keep every receipt and the written quote."),
        ("What if the work needs a permit?", "Ask who pulls the permit and when the inspection happens before work starts. The permit is not extra paperwork for its own sake; it records what was done and allows an inspector to check the work. A provider who says no permit is needed for permit work is a red flag."),
    ],
    "cta_title": "Match the trade, then compare quotes",
    "cta_text": "Describe the problem in specific terms, confirm the license and insurance, and get two or three written quotes with the same scope. If a provider will not put the scope in writing, keep looking.",
    "related": [
        ("Hiring a Repair Service: Scope, Quotes, and Licenses", "page109_repair-service-repair-service-providers.html"),
        ("How to Repair a Water Heater: Complete Guide", "page56_hvac-water-heater-repair.html"),
        ("Home Maintenance: A Room-by-Room Plan for Knoxville Homes", "page113_maintenance-maintenance.html"),
        ("How to Fix a Leaky Faucet: Complete Guide", "page03-leaky-faucet.html"),
        ("How to Maintain an HRV (Heat Recovery Ventilator)", "page41_hvac-heat-recovery-ventilator.html"),
    ],
})

PAGES.append({
    "file": "page63_hvac-garage-repair.html",
    "url": "page63_hvac-garage-repair.html",
    "title": "Garage Heating: Heater Types, Sizing, and Safe Installation",
    "desc": "Compare space heaters, garage heaters, and attached-system options, size a unit for your garage, seal the door, and keep combustion and electrical work safe.",
    "h1": "Garage Heating: Heater Types, Sizing, and Safe Installation",
    "crumb": "Garage Heating",
    "img": "img-garage-heater.jpg",
    "alt": "A garage heater mounted above a workbench in an insulated garage",
    "answer": "A garage is not a house. It has more air, often little insulation, and a door that leaks heat, so a heater sized for a room will be undersized. Pick the heat source by how the garage is used and whether it is attached to the house. Keep combustion appliances venting correctly, keep combustibles clear of any heater, and treat electrical work as a job for a licensed electrician. Seal and insulate first when you can; it is often cheaper than a bigger heater.",
    "body": """
<h2>Why garages get cold</h2>
<p>A garage sits outside the building envelope, so it takes the full range of outdoor temperatures. If it is attached to the house, some heat can move through the shared wall, but that is usually a small fraction of what the space needs. Door leaks, unsealed vents, and a bare concrete floor pull more heat out than the heater adds.</p>
<p>How you use the garage changes the answer. A garage that stores tools and a car needs to stay above freezing in winter to protect the car and stored items. A workshop needs warmth while you work, which means a heat source that can be controlled and that does not put fumes in the space. A garage used for laundry or a workshop bench may need a different approach than one that only parks a car.</p>

<h2>Heating options for a garage</h2>
<p>A plug-in electric space heater is the simplest option for a small garage or occasional use. It needs a circuit that can carry the load, and it must be placed away from anything flammable. A 1,500-watt heater draws about 12.5 amps, which is most of a standard 15-amp circuit. Do not run it on the same circuit as other heavy loads, and do not use an extension cord as permanent wiring.</p>
<p>A dedicated garage heater, either wall-mounted or ceiling-mounted, is better for a space that needs warmth for hours. Gas units heat faster and cost less to run in some cases, but they need venting, a gas line, and a technician. Electric units with a dedicated circuit are easier to install in a home without gas. Choose based on the garage, the local code, and what you are comfortable maintaining.</p>
<p>An attached garage can sometimes use a system already in the house, such as a shared duct or a room to room transfer. That is a design decision, not a quick fix, and it needs an HVAC contractor to evaluate. Do not assume the house furnace can carry a garage load without checking the equipment.</p>

<h2>Sizing a heater for your garage</h2>
<p>Heater output is measured in British thermal units, or BTU. A rough starting point is about 30 to 45 BTU per square foot for a cold climate with moderate insulation, and more for a windy site or a bare slab. A two-car garage of 400 square feet can land in the 12,000 to 18,000 BTU range before adjustments. Those numbers are a starting point, not a guarantee.</p>
<p>Insulation and air sealing change the number more than the heater does. An uninsulated garage door can lose more heat than the walls. A door that does not seal at the bottom or sides lets a constant stream of cold air in. If the garage is damp or the door is old, fix the door before buying a larger heater.</p>
<p>Ask for the heater's output at the actual installation height and altitude, not just the nameplate. Some units lose output in cold air or at high elevation. A contractor can run a load calculation, which accounts for the garage size, insulation, air leakage, and the lowest winter temperature you expect.</p>

<h2>Installing a space heater safely</h2>
<p>Keep a heater at least three feet from anything that can burn, including curtains, bedding, paper, and stacked boxes. Do not cover a heater or block its vents. Place it on a hard, level surface, not on carpet or a rug, and keep it away from the path where people walk.</p>
<p>Use a heater with a tip-over shutoff and a thermostat, and plug it directly into a wall outlet. Check the cord and plug for warmth after the first hour of use; a hot cord means the circuit or cord is undersized. Do not use a heater with a damaged cord, and do not run it while you sleep unless the manufacturer says it is designed for that.</p>
<p>Gas heaters need clearance to combustibles and a working vent. Install the unit with a qualified technician, test the venting, and check for carbon monoxide. A CO alarm in or near the garage is cheap insurance, especially if the garage is attached to the house. Never use a grill, stove, or oven to heat a garage.</p>

<h2>Insulation and sealing the garage door</h2>
<p>The garage door is usually the biggest source of loss. Check the panels for insulation, the seal around the edges, and the bottom sweep. A door that is rattling in wind has gaps that let cold air in. Replace the weatherstrip rather than stuffing a towel in the gap.</p>
<p>Insulating the door helps most in a garage that stays open or is used regularly. A kit with foam or fiberglass panels is a simple upgrade, but follow the manufacturer's fastening instructions and keep the door balanced. If the door is old or the panels are delaminating, a new door may be the better spend.</p>
<p>Seal the gaps around the door frame and any vents. Weatherstrip the top and sides, and check the threshold. If the garage has a window, add a window kit or a vent cover. These small fixes reduce the load on the heater more than upgrading the heater alone.</p>

<h2>What garage heating costs</h2>
<table>
<thead><tr><th>Job</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Plug-in electric space heater</td><td>$30-$150</td></tr>
<tr><td>Dedicated electric garage heater, installed</td><td>$300-$900</td></tr>
<tr><td>Insulate a garage door</td><td>$100-$400</td></tr>
<tr><td>Weatherstrip and seal the garage door</td><td>$50-$200</td></tr>
<tr><td>Insulate garage walls and ceiling</td><td>$1,000-$3,000</td></tr>
<tr><td>Add a ventilation fan or exhaust vent</td><td>$100-$400</td></tr>
<tr><td>Separate enclosed room with a door</td><td>$1,500-$5,000</td></tr>
<tr><td>Professional heating load assessment</td><td>$100-$250</td></tr>
</tbody>
</table>
<p>Prices assume a standard attached garage and normal access. A gas install includes the line, vent, and permit, which can push the cost above the heater price. A new door or major insulation is a project, not a quick fix.</p>

<h2>When to call a professional</h2>
<p>Call a licensed electrician for any new circuit, a panel change, or a heater that needs a dedicated 240-volt supply. Call a gas technician for a gas line, venting, or a combustion appliance. Call an HVAC contractor to size a system or evaluate an existing one. Call a door service if the door is out of balance or the tracks are damaged before you add heat.</p>
<p>If you smell gas, hear unusual noise from a heater, or find soot or a backdraft at a vent, stop using the equipment and call a professional. Do not cover a vent or block a combustion air opening to make a heater quieter or to stop a draft.</p>
""",
    "before": "Confirm the circuit can carry the heater before you plug one in, and keep everything combustible at least three feet away. Do not install a gas heater or a new circuit without the required permits and a licensed trade.",
    "faqs": [
        ("How many BTU do I need for a two-car garage?", "A rough starting point is 30 to 45 BTU per square foot, so a 400-square-foot garage often lands around 12,000 to 18,000 BTU. Insulation, air leakage, and climate change the number. A load calculation is more reliable than a rule of thumb."),
        ("Can I use a household space heater in a garage?", "Yes, if it is plugged into a circuit that can carry the load, sits on a hard surface, and is kept clear of combustibles. A 1,500-watt heater uses most of a 15-amp circuit, so do not share it with other heavy loads."),
        ("Do I need a permit to install a garage heater?", "It depends on the type and local code. A plug-in heater usually does not, but a new circuit, a gas line, or a permanent vent often does. Ask the building department and the installer before work starts."),
        ("Why is my garage still cold with a heater running?", "Usually air leakage, an uninsulated door, or an undersized unit. Seal the door and gaps first, then check that the heater is sized for the space. A heater that is too small will run constantly and still not keep up."),
    ],
    "cta_title": "Seal and size first",
    "cta_text": "Check the door seal, the circuit, and the heater clearance before you buy a bigger unit. If the garage needs a new circuit, a gas line, or a load calculation, call the licensed trade and get the scope in writing.",
    "related": [
        ("Winterize Your Home: Pipes, Faucets, and Outdoor Systems", "page18-winterize.html"),
        ("How to Repair a Water Heater: Complete Guide", "page56_hvac-water-heater-repair.html"),
        ("Home Maintenance: A Room-by-Room Plan for Knoxville Homes", "page113_maintenance-maintenance.html"),
        ("How to Maintain an HRV (Heat Recovery Ventilator)", "page41_hvac-heat-recovery-ventilator.html"),
        ("How to Repair a Furnace: Complete Guide", "page36_hvac-furnace-repair.html"),
    ],
})

AI_WORDS = [
    "leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
    "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
    "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
    "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
    "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
    "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking",
]

srcs = set()
for line in open(os.path.join(CONTENT, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

for p in PAGES:
    h = render(p)
    assert "—" not in h, p["file"] + " has an em dash"
    low = h.lower()
    found = sorted({w for w in AI_WORDS if w in low})
    assert not found, p["file"] + " has AI words: " + str(found)
    assert "<li>h</li>" not in low and "what causes it" not in low, p["file"] + " has old blob pattern"
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t))
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d))
    assert h.count('class="faq"') == 4, p["file"] + " faq count"
    rel = re.findall(r'<li><a href="([^"]+)">', h)
    assert len(rel) == 5 and len(set(rel)) == 5, p["file"] + " related count"
    for u in rel:
        assert u not in srcs and os.path.exists(os.path.join(CONTENT, u)), p["file"] + " bad link " + u
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    assert words >= 550, p["file"] + " words " + str(words)
    assert "<table>" in h and "<th>Typical cost</th>" in h and h.count("<tr>") >= 9, p["file"] + " cost table"
    assert p["file"] not in srcs, p["file"] + " is a redirect source"
    assert p["file"] not in rel, p["file"] + " self-linked"
    assert 'alt="' in h and len(re.findall(r'alt="', h)) == 1, p["file"] + " alt"

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    body = re.sub(r"<[^>]+>", " ", h.split("<body>", 1)[1].split("</body>", 1)[0])
    print(f"wrote {p['file']}: {len(h)} bytes, {len(body.split())} body words")