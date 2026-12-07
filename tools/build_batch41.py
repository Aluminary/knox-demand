"""Batch 41: home maintenance, repair service, and plumbing guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page113_maintenance-maintenance.html",
    "url": "page113_maintenance-maintenance.html",
    "title": "Home Maintenance: A Room-by-Room Plan for Knoxville Homes",
    "desc": "A seasonal home maintenance plan for Knoxville houses: what to check each month, each season, and each year, plus when a small job needs a licensed pro.",
    "h1": "Home Maintenance: What to Check Each Month, Season, and Year",
    "crumb": "Home Maintenance",
    "img": "img-home-maintenance.jpg",
    "alt": "A clean hallway in a Knoxville home with a homeowner checking a calendar and maintenance supplies",
    "answer": "Home maintenance works best as a schedule, not a pile of reminders. Check the obvious systems monthly, clear the yard and roof before storm season, and handle the big jobs in fall and spring. Use the plan to spot problems early, and call a licensed pro for gas, electrical panel work, roof structure, or anything that needs a permit.",
    "body": """
<h2>What home maintenance covers</h2>
<p>Home maintenance is the work that keeps the systems and structures of a house working: the roof and gutters, the heating and cooling, the plumbing and electrical, the doors and windows, the foundation and grading, and the exterior surfaces. It does not include a remodel, a new addition, or a repair that opens a wall. Those are projects with permits and trades. Maintenance is smaller and more frequent: a filter change, a caulk line, a sump pump test, a gutter clearing, a check of the seals around a door.</p>
<p>The plan changes with the house. A 1960s brick bungalow has different roof and foundation concerns than a 2010s complex with a new roof and original windows. The climate matters too. Knoxville gets humid summers, cold snaps, ice, and storm-driven rain, so a plan needs room for gutter cleaning, AC service, freeze protection, and drainage checks. A written schedule with dates is more useful than a memory of the last time you remembered.</p>

<h2>Start with a monthly walk-through</h2>
<p>Set aside twenty minutes once a month, ideally the same week each month. Walk the house room by room and look, listen, and smell. Look for water stains, soft wood, peeling paint, and new cracks. Listen for running water when no fixture is on, a fan that is louder than usual, or a door that has changed. Smell for mildew in the basement, attic, or closets, and for gas or solvent odors.</p>
<p>Test the smoke and carbon monoxide alarms. Press the test button on each alarm, and replace the batteries at least once a year even if the alarm has a sealed battery. Check that the alarms are on different circuits or are hardwired with a battery backup, and replace any unit that is more than ten years old. An alarm that chirps is telling you the battery is low or the unit is at the end of its life.</p>
<p>Check the HVAC filter. A filter that is loaded with dust reduces airflow, strains the blower, and can freeze the evaporator coil in cooling mode. Use the size listed in the manual, and write the date on the filter frame. Change it every one to three months depending on pets, dust, and how long the system runs. A filter that is clean but falling out is a separate problem: check the tabs and the frame.</p>
<p>Look under every sink and behind the dishwasher and washing machine. Dry paper towel around the supply connections, the drain fittings, and the shutoff valves. A slow leak can soak a cabinet floor for weeks before you see a stain. Check the washing machine hoses for bulges or cracks, and replace rubber hoses that are more than eight years old. Check the toilet for a faint water stain on the tank or a soft floor at the base.</p>
<p>Test the GFCI outlets in kitchens, baths, and outdoors. Press the test button, then reset it. If an outlet does not trip, it is not protecting you and should be replaced. Check the exterior outlets and the covers for cracks. Look at the ceiling and walls around the attic access, the chimney, and the plumbing stack for daylight or stains.</p>

<h2>Spring: roof, gutters, and the start of cooling season</h2>
<p>Clear the gutters and downspouts after the last heavy leaf fall, before spring rain. Standing water in the gutter can pull the gutter away from the fascia, and overflow can erode the soil at the foundation. Use a ladder that is stable, wear gloves, and keep your body between the ladder and the gutter. Do not lean out over the edge. If the gutters are more than two stories up or the roof is steep, hire a service.</p>
<p>Inspect the roof from the ground with binoculars, then from a safe vantage point if you can do so without going on the roof. Look for missing shingles, lifted tabs, dark streaks, and granules in the gutters. Check the flashing around the chimney, the vents, and the skylights. A small leak at a flashing joint can rot the decking for a season before it shows inside. If you see a problem that needs a repair above the second story, call a roofer.</p>
<p>Service the air conditioner before the first hot week. Replace the filter, clear the area around the outdoor unit, and rinse the condenser coil if it is dirty. Check the thermostat batteries and the mode. If the system has not run since fall, run it for ten minutes in cooling mode to move the refrigerant and check for odd noises. A technician can check the refrigerant charge, the capacitors, and the electrical connections.</p>
<p>Check the exterior grading and the foundation. Soil should slope away from the house, not toward it. Look for cracks in the foundation that are new or wider at the top than the bottom, and for bowing or leaning walls. A downspout that dumps water at the foundation is a common cause of basement dampness. Extend the discharge hose at least four feet from the wall, and check that it drains to a safe area.</p>

<h2>Summer: cooling, moisture, and exterior checks</h2>
<p>Keep the outdoor unit clear. Leave at least two feet of space around the cabinet, and remove leaves, grass clippings, and cottonwood fluff. Do not stack firewood or store anything against the side. Check the condensate drain line and the drain pan. A clogged line can overflow and water the ceiling below the unit. Algae in the line is common; a brief flush with a wet/dry vacuum at the exterior outlet can help, but a repeated clog needs a technician.</p>
<p>Watch for moisture problems after every heavy rain. Look at the attic for daylight, wet insulation, and stains on the decking. Check the roof edges and the drip edges. Look at the siding for soft spots, especially above windows and near the ground. Check the caulk and paint at the corners of windows and doors, and scrape and recaulk any cracked or missing line. Water gets in through a gap that looks small.</p>
<p>Test the sump pump before the rainy season. Pour a bucket of water into the pit and listen for the pump to start and the alarm to sound. Check the discharge line for ice damage or a disconnected elbow. If the pump does not run, the float or the switch may be stuck. A sump pump that runs continuously may have a footing drain problem or a bad check valve.</p>
<p>Check the deck, porch, and railings. Tighten loose bolts, replace rotted boards, and check the flashing where the deck meets the house. Look at the stairs for loose stringers or worn treads. Check the fence posts and the gate hinges for rust and movement. These are small jobs that become expensive if the wood rots through.</p>

<h2>Fall: heat, weatherization, and the winter plan</h2>
<p>Have the heating system checked before the first cold night. A furnace or heat pump tune-up includes the burner or reversing valve, the heat exchanger, the blower, the condensate line, and the controls. Replace the filter again. If you have a gas appliance, a technician should check the venting and the combustion air. A cracked heat exchanger is a safety issue, not a comfort issue.</p>
<p>Weatherize the doors and windows. Replace worn weatherstripping, lubricate squeaky hinges, and check the door sweeps. Caulk the gaps around window frames where the exterior caulk has cracked. Do not caulk over a hole that needs a patch. Pull the rain gutters clear before the first freeze so water can drain. Disconnect and drain the garden hoses, and shut off and drain the outdoor faucets if the manual calls for it.</p>
<p>Check the attic. Make sure the insulation is not crushed or blocked over the eaves, and that the vents are open. Look for signs of rodents: droppings, nesting material, and gnawed wires. Check the chimney cap and the flue for a loose cap or a cracked crown. If you have a wood stove or fireplace, have the chimney swept and inspected before you light the first fire.</p>
<p>Plan the winter before the first freeze. Know where the main water shutoff is, and make sure it turns. Wrap or insulate exposed pipes in the attic, crawlspace, or garage. If you will be away, leave the heat on at a low setting and shut off the water to the appliances. Know how to shut off the water to the washing machine, the ice maker, and the outdoor spigots.</p>

<h2>Winter: freeze protection and indoor checks</h2>
<p>When a hard freeze is coming, open the cabinet doors under the sinks on exterior walls, and let a thin trickle run at the fixture farthest from the main. A moving line is less likely to freeze. If a pipe does freeze, shut off the main water and thaw it with a hair dryer or a heat lamp, not with an open flame. Do not use a torch or a stove. If the pipe bursts, shut off the main and call a plumber.</p>
<p>Keep the house warm enough to protect the pipes, even when you travel. A thermostat set very low can let a pipe freeze overnight. Check the thermostat and the backup heat. Test the carbon monoxide alarms, and replace the detector if it is past its date. Make sure the fireplace or stove has a clean chimney and a working cap.</p>
<p>Watch the roof for ice dams. Warm air leaking into the attic can melt snow on the roof, and the meltwater refreezes at the cold edge. A dam can push water under the shingles and into the house. Improve the attic insulation and ventilation, and keep the gutters clear. If ice dams are a repeated problem, a roofer can evaluate the ventilation and the insulation.</p>

<h2>What not to do yourself</h2>
<p>Leave gas work to a licensed technician. Do not loosen a gas fitting, replace a gas valve, or bypass a gas safety switch. Leave the electrical panel and anything that requires a breaker to be removed to a licensed electrician. Do not repair a roof that is steep, wet, or higher than you can safely reach. Do not cut into a wall or ceiling without checking for wiring, plumbing, and ducts. Do not add a prefab chimney or a vent that the manufacturer did not approve.</p>
<p>If a job needs a permit, call the building department and ask what the permit covers. A permit is not a formality. It tells the inspector what was done, and it can matter when you sell the house. If you are not sure whether a task is maintenance or a repair, take a photo and call a local technician. A short consultation is cheaper than a failed repair.</p>

<h2>What home maintenance costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>HVAC filter replacement</td><td>$15-$60</td></tr>
<tr><td>Gutter and downspout cleaning</td><td>$100-$300</td></tr>
<tr><td>Roof inspection and minor repair</td><td>$150-$400</td></tr>
<tr><td>Furnace or heat pump tune-up</td><td>$100-$300</td></tr>
<tr><td>Plumbing leak repair</td><td>$150-$600</td></tr>
<tr><td>Electrical outlet or breaker repair</td><td>$150-$500</td></tr>
<tr><td>Garage door tune-up</td><td>$100-$250</td></tr>
<tr><td>Caulking and weatherstripping</td><td>$100-$400</td></tr>
</table>
<p>Prices vary with the size of the house, the access, and whether the work is a swap or a full repair. A filter is cheap. A roof or a main plumbing line is a different decision. Ask for the scope in writing, and ask what happens if the repair needs more material or more time.</p>

<h2>When to stop and call a professional</h2>
<p>Stop at gas, the electrical panel, a structural crack, a roof above safe reach, or a leak that returns after a repair. Stop if you see a bulging wall, a door that has suddenly stuck, or water coming through the ceiling. Stop if you smell gas, if a carbon monoxide alarm sounds, or if you are unsure what you are looking at. A professional can test the system and tell you whether the problem is a seal, a component, or a bigger issue.</p>
""",
    "before": "Do the walk-through with the house calm and the lights on. Shut off the water to a fixture before you loosen a supply line, and turn off the breaker before you test a circuit. If you smell gas or a carbon monoxide alarm sounds, leave the house and call the gas utility or the fire department from outside.",
    "faqs": [
        ("How often should I change my HVAC filter?", "Every one to three months, depending on pets, dust, and how long the system runs. Write the date on the filter frame and change it sooner if it looks loaded with dust."),
        ("When should I clean the gutters?", "After the last heavy leaf fall and again in late spring if the trees are busy. Clear them before heavy rain, and extend the downspout discharge at least four feet from the foundation."),
        ("What is the difference between maintenance and a repair?", "Maintenance is routine work that prevents failure, like a filter change, a gutter clearing, or a caulk line. A repair fixes something that has already failed, like a broken valve or a missing shingle."),
        ("How much does a home maintenance visit cost?", "Routine tasks are often $100-$300 for a tune-up or a cleaning, while a roof inspection or a plumbing leak repair runs $150-$600. The price depends on the house, the access, and the scope."),
    ],
    "cta_title": "Keep the house on a schedule",
    "cta_text": "Pick one month to start the walk-through, add the seasonal dates to a calendar, and write down what you find. If a job needs gas, the panel, or a permit, stop and call a licensed technician before you buy tools.",
    "related": [
        ("Home Maintenance Checklist: What to Inspect Before You Start", "page15-checklist.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Home Improvement: Plan the Job Before You Buy Anything", "page134_home-improvement-home-improvement.html"),
        ("Winterize Your Home: Pipes, Faucets, and Outdoor Systems", "page18-winterize.html"),
        ("HVAC Maintenance: Filters, Coils, Drain Line, and Tune-Ups", "page29_hvac-hvac-maintenance.html"),
    ],
})

PAGES.append({
    "file": "page109_repair-service-repair-service-providers.html",
    "url": "page109_repair-service-repair-service-providers.html",
    "title": "Repair Service: How to Hire Someone for a Home Repair",
    "desc": "A practical guide to hiring a repair service: define the job, ask for a written quote, check insurance and licenses, and avoid scope creep on the invoice.",
    "h1": "How to Hire a Repair Service: Scope, Quotes, and Red Flags",
    "crumb": "Repair Service",
    "img": "img-repair-service.jpg",
    "alt": "A handyman measuring a doorway with a tape measure while reviewing a written repair quote",
    "answer": "A good repair starts with a clear scope and a written quote. Describe what is broken, show photos, measure the space, and ask what the price includes. Check licenses, insurance, and recent work, then confirm the start date, the payment schedule, and what happens if the job runs long.",
    "body": """
<h2>What a repair service covers</h2>
<p>A repair service is a broad label. It can mean a handyman who fixes drywall, doors, fences, and small plumbing jobs, or a licensed trade company that handles electrical, gas, or structural work. The label tells you little. The job tells you what license and insurance the person needs. A door adjustment is a different job from a panel change, and a fence repair is different from a gas line. Ask what the person has done that is like your job, and ask to see the license for the trade that your job requires.</p>
<p>Some jobs are not repair work at all. Adding a circuit, moving a gas line, changing the roof deck, or opening a wall that supports the structure usually needs a permit and a licensed contractor. A handyman can often do the prep and the cleanup, but the permit work belongs to the right trade. When a quote sounds too cheap for the scope, the first question is not the price. It is whether the person is licensed and insured for the specific work.</p>

<h2>Define the job before you call</h2>
<p>Write a short description before you call anyone. Say what is broken or missing, where it is, and how you noticed it. Take photos with something for scale, and measure the opening, the door, the fence section, or the wall if the number matters. Mention the age of the house, the material, and any previous repairs. If the job is a leak, say where the water is coming from and whether it is active.</p>
<p>Separate the problem from the solution. "The cabinet door is sagging and the hinge is loose" is a problem. "The cabinet needs new hinges and a shim" is a solution. If you are not sure what the solution is, describe the problem and let the technician diagnose it. A quote that starts with a solution before the diagnosis is a guess.</p>
<p>Make a list of what you want included: the parts, the labor, the disposal of old material, the cleanup, and the warranty. If you want a specific brand or a specific type of fastener, say so. If you want the work done in one visit, say that too. A clear brief saves a second trip and a second quote.</p>

<h2>Questions to ask on the phone</h2>
<p>Ask how long the person has been doing this work and how often they do this type of job. Ask for a license number and the license type, and check it with the state or local agency. Ask whether the business carries general liability insurance and workers compensation, and ask for a certificate of insurance. A legitimate business can send one before the work starts. Ask about the warranty on the labor and the parts, and how long it lasts.</p>
<p>Ask for a written quote that lists the scope, the material, the labor, the permit fee if there is one, and the payment schedule. Ask whether the price is fixed or an estimate, and what triggers a change order. Ask when the work can start and how long it should take. Ask who will be on site, whether the person is an employee or a subcontractor, and what happens if the person is sick or the job needs an extra hand.</p>
<p>Ask for two or three references from jobs that are similar to yours, ideally within the last year. Call them and ask how the estimate compared with the final bill, whether the cleanup was included, and whether the work held up. A reference who is not easy to reach is information too. If the person refuses to give a license number or a certificate of insurance, treat that as a red flag, not a quirk.</p>

<h2>What a written quote should include</h2>
<p>A usable quote is specific. It names the job, the location, the size, and the material. It separates labor from parts, and it states whether sales tax, permit fees, and disposal are included. It gives a total and a range if the price is not fixed. It says when the work starts, how long it should take, and who is responsible for each part. It includes the warranty in writing, not just a verbal promise.</p>
<p>Be careful with a very low number. A quote that is far below the others may be missing a permit, a dispatch fee, a disposal charge, or the cost of a better part. It may also mean the person does not carry insurance. Compare the scope, not just the total. A quote that is slightly higher and complete is often the better deal.</p>
<p>If the work needs a permit, the quote should say who pulls it and who pays the fee. The homeowner should not sign a permit to a contractor who is not licensed to pull it. Keep a copy of the signed contract, the quote, the change orders, and the final invoice. If the job is large, pay by a schedule that is tied to milestones, not to a large deposit up front.</p>

<h2>Comparing quotes without playing them against each other</h2>
<p>Line up the quotes side by side and compare the same items. A lower price on a smaller scope is not a lower price for the job. Check whether the quote includes the same material, the same cleanup, and the same warranty. Ask each bidder what is not included. The item that is missing is often the difference between a cheap quote and an expensive change order.</p>
<p>Ask for the bid in writing and set a deadline for the work. If two bidders are close, ask a follow-up question about the specific risk: a hidden rot, a structural issue, a code problem, or a permit. The bidder who answers the question with a clear plan is often the one to hire. The bidder who lowers the price to win the job may be the one who comes back later.</p>

<h2>Schedule, payment, and change orders</h2>
<p>Agree on a start date and a completion window before work begins. Put the payment schedule in the contract. A common pattern is a small deposit, a payment at the midpoint, and the final payment after inspection and cleanup. Avoid a large cash deposit before the work starts, especially if the person is a sole proprietor with no business history. Use a check or a card when you can, so there is a record.</p>
<p>A change order is a written change to the scope or the price. If the technician finds hidden rot or a code problem, stop and ask for a written change order before the work continues. If the person says the cost will go up later, ask for the new number in writing. If you do not agree, you can choose a different bidder for the remaining work. A verbal "it will be about the same" is not a change order.</p>
<p>At the end, inspect the work before the final payment. Test the door, the fence, the fixture, or the repair in use. Check the cleanup and the disposal of old material. Ask for the warranty document and the license information on the invoice. If something is wrong, put it in writing and set a date for the return. Keep the contract and the invoice with your home records.</p>

<h2>What repair service work costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Handyman consultation or visit</td><td>$75-$150 per hour</td></tr>
<tr><td>Minor fixture or door repair</td><td>$150-$400</td></tr>
<tr><td>Drywall patch and paint</td><td>$250-$600</td></tr>
<tr><td>Fence repair or replacement</td><td>$300-$1,200</td></tr>
<tr><td>Caulking and sealing a room or perimeter</td><td>$200-$600</td></tr>
<tr><td>Electrical outlet or switch replacement</td><td>$150-$450</td></tr>
<tr><td>Garage door adjustment or repair</td><td>$150-$500</td></tr>
<tr><td>Full handyman visit with materials</td><td>$300-$900</td></tr>
</table>
<p>Prices vary with the region, the access, the material, and whether the work is a repair or a replacement. These are ranges, not a quote. A local business will give a number after it sees the job. Ask what is included and what is not, and treat the lowest number as a question until the scope is clear.</p>

<h2>Red flags and when to stop</h2>
<p>Walk away from a request for full payment before the work starts, a quote with no license or insurance, a price that is far below the others, or a person who will not put the scope in writing. Walk away if the work needs a permit and the person says the permit is not necessary, or if the person asks you to sign a permit in your name. Stop if the work is not cleaned up, if the warranty is verbal only, or if the final bill is higher than the written quote without a change order.</p>
<p>If a job involves gas, the electrical panel, a structural wall, or a roof, check the license for that trade before you hire anyone. If the work is dangerous or you are unsure, call the building department or a licensed contractor for a second opinion. A second visit costs money, but it is cheaper than a fire, a leak, or a failed inspection.</p>
""",
    "before": "Get the license number and a certificate of insurance in writing before any work starts. Put the scope, the price, the start date, and the payment schedule in the contract. Do not hand over a large cash deposit, and do not let the work begin on a verbal agreement.",
    "faqs": [
        ("Do I need a licensed contractor for a small repair?", "Not every small job requires a license, but the rule depends on the trade and the local code. Electrical, gas, and structural work usually do. Ask the building department what your job requires."),
        ("What should I ask for before hiring a repair service?", "Ask for a license number, a certificate of insurance, two or three recent references, a written quote, and the warranty terms. A legitimate business can provide all of them."),
        ("How much should a handyman cost?", "Many handymen charge $75-$150 per hour, and small fixture or door repairs often run $150-$400. The total depends on the scope, the material, and the access."),
        ("What is a change order?", "A written change to the scope or the price after work begins. If the technician finds hidden rot or a code problem, stop and get the new price in writing before the work continues."),
    ],
    "cta_title": "Hire with a clear scope",
    "cta_text": "Write the problem down, ask for a written quote, and check the license and insurance before the first visit. If the scope is vague or the price is far below the others, get a second bid before you sign anything.",
    "related": [
        ("Handyman Services Near Me: What to Ask and How to Hire", "page116_handyman-services-handyman-near-me.html"),
        ("Handyman: What They Do, What They Won't, and How to Hire", "page133_handyman-handyman.html"),
        ("Contractor: Licensing, Scope, and How to Get a Fair Bid", "page140_contractors-contractors.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("DIY Home Projects: Plan the Job and Know When to Stop", "page153_DIY-diy.html"),
    ],
})

PAGES.append({
    "file": "page53_service-plumbing-service.html",
    "url": "page53_service-plumbing-service.html",
    "title": "Plumbing: Fix Leaks, Clogs, and Water Damage at Home",
    "desc": "A practical plumbing guide for Knoxville homeowners: stop leaks, clear slow drains, replace fixtures, and know when a job needs a local licensed plumber.",
    "h1": "Plumbing Repair: Fix Leaks, Clogs, and Water Damage at Home",
    "crumb": "Plumbing",
    "img": "img-plumbing.jpg",
    "alt": "A kitchen sink with the cabinet open, a bucket under the drain, and a wrench resting on the counter",
    "answer": "Most household plumbing jobs start with the source: a leak, a clog, or a running tank. Shut the water, dry the area, and test one repair at a time. Simple fixture seals and drain clears are often DIY; slab leaks, gas lines, main line breaks, and repeated clogs need a licensed plumber.",
    "body": """
<h2>What plumbing repair covers</h2>
<p>Plumbing repair covers the water supply, the drains, the fixtures, and the equipment that moves water. That includes supply lines, shutoff valves, faucets, sinks, tubs, toilets, water heaters, sump pumps, and the waste lines inside the walls. It does not include a new slab, a whole repipe, or a sewer line that needs excavation. Those are larger projects with different trades and costs.</p>
<p>Most plumbing problems are local. A dripping faucet, a slow drain, a running toilet, or a leaking supply line is a small repair. A problem that returns in the same place, or water that appears without a visible source, is a different job. The distinction matters because a small repair can mask a bigger issue. Fixing the drip without finding the leak can leave the damage going.</p>

<h2>Find the source before you open anything</h2>
<p>Shut off the water if a leak is active. The main shutoff is usually near the water meter, in a basement or utility room, or at the street. Know where it is before you need it. Close the fixture shutoff if there is one, and open a faucet to drain the pressure. Put a bucket under the leak and dry the area with paper towel.</p>
<p>Trace the leak from the source outward. Look at the supply connections, the shutoff valves, the drain fittings, the toilet base, and the water heater fittings. A leak that appears only when a fixture runs is usually a drain or a supply line under pressure. A leak that appears at all times may be a supply line, a toilet flapper, or a water heater relief valve. Dry everything, then run the fixture and watch.</p>
<p>Check the water meter if you suspect a hidden leak. Turn off all fixtures and the ice maker, and note the meter reading. Wait twenty to thirty minutes without using water, then check the meter again. If the reading moves, water is escaping somewhere. A plumber can use a meter test, listening equipment, or a pressure test to find the location.</p>

<h2>Stop a supply leak</h2>
<p>Turn the shutoff valve clockwise until it stops. If the valve is old and will not turn, do not force it. Close the main instead and call a plumber. If the valve turns but leaks at the stem, the packing or the valve may need replacement. Wrap the connection with a thread sealant or a new washer, and tighten it by hand plus a small turn with a wrench. Do not overtighten a plastic fitting.</p>
<p>For a compression fitting, tighten the nut until the pipe is held, then a quarter to a half turn. For a push-to-connect or a solder joint, follow the manufacturer's method. If the leak is at a repair coupling, cut out the damaged section and install a new coupling with the right fittings. If the pipe is corroded through, replace the section, not just the fitting. If the pipe is galvanized and brittle, stop and call a plumber.</p>
<p>Dry the area and watch it for an hour. A leak that seems fixed can reappear when the water pressure changes. Check the connection again after the first use and after the next full cycle of the fixture. If it returns, the repair is not done. Do not cover the leak with caulk and walk away.</p>

<h2>Clear a drain safely</h2>
<p>Start with the simplest method. Remove the stopper, pull out the hair, and use a plunger with a good seal. For a sink, fill the basin with a little water and plunge. For a tub or a toilet, use a flange plunger. If the plunger does not move the clog, try a drain snake or a hand auger. Feed the cable gently, and turn it as it meets resistance. Do not force it, and do not use a chemical drain cleaner before a snake if the pipe is old.</p>
<p>Chemical drain cleaners can damage old pipes and can splash back. They also do not clear a clog that is beyond the trap. If you use one, follow the label, wear gloves and eye protection, and keep children and pets away. Never mix a drain cleaner with another product. If the drain is still slow after a snake, the clog may be in the main line or the vent.</p>
<p>Check the vent. A blocked vent can make a drain gurgle or fill slowly even when the trap is clear. The vent stack is usually on the roof. Do not climb to the roof unless you can do it safely. A plumber can clear the vent or the main line with a powered auger. If multiple drains are slow, the problem is likely the main line or the vent, not one fixture.</p>

<h2>Fix a running toilet</h2>
<p>A running toilet is usually the flapper, the chain, the fill valve, or the overflow tube. Shut off the water at the fixture valve, flush to drain the tank, and lift the lid off carefully. Look at the flapper. If it is warped, cracked, or has mineral buildup, replace it. The flapper must match the seat and the overflow tube. Check the chain for slack and for a hook that is caught.</p>
<p>If the flapper is fine, check the fill valve. The water should stop about an inch below the top of the overflow tube. Adjust the float or the refill rod, and replace the valve if it does not shut off. A fill valve that runs constantly can waste water and may be leaking into the tank. If the water is seeping into the bowl, the flapper is not sealing.</p>
<p>If the toilet rocks, tighten the mounting bolts at the base. If the floor is soft or the bolts will not tighten, the wax ring may have failed. Shut off the water, drain the tank, and remove the toilet to inspect the flange. A new wax ring is a modest repair, but the floor and the flange may need attention. If the leak is under the floor or in the wall, call a plumber.</p>

<h2>Replace a faucet or shower head</h2>
<p>Shut off the water at the fixture valves or the main. Open the faucet to drain the line. Put a bucket under the sink, and protect the drain so you do not lose small parts. For a faucet, remove the handle, the retaining nut, and the cartridge or the stem. Take the old part to the hardware store if the model is not marked. Match the fins, the size, and the seat.</p>
<p>Install the new cartridge or stem with the new seal, and wrap the threads of the supply connections with plumber's tape if the manufacturer calls for it. Do not use tape on compression fittings or on galvanized threads. Connect the supply lines, turn the water on slowly, and check for leaks at the connections. Run the faucet for a minute and flush the aerator.</p>
<p>For a shower head, unscrew the old head and clean the threads. Apply new tape to the male threads of the arm, not the head, and screw on the new head by hand. If the arm is corroded, replace it. Check the diverter and the valve if the water does not switch between the shower and the tub. A worn diverter is a small part, but it needs the right model.</p>

<h2>Water heater basics and limits</h2>
<p>A water heater has a tank, a drain valve, a temperature and pressure relief valve, an anode rod, and a gas or electric heating element. A small leak at the drain valve or the T and P valve can be a fitting or a valve problem. A leak from the tank itself usually means the tank is failing. A T and P valve that drips may be relieved by expanding water, or it may be a failed valve. Do not plug the relief valve.</p>
<p>Flush the tank once a year if the water is hard or the manufacturer recommends it. Turn the power or the gas off, shut the cold inlet, and drain the tank through the drain valve into a bucket or a hose. Check the anode rod and replace it if it is heavily consumed. Set the temperature to 120 degrees Fahrenheit unless the manufacturer says otherwise. A higher setting increases the risk of scalding and energy use.</p>
<p>A water heater replacement is a licensed job in many places, especially if it involves gas or a new vent. A tankless unit needs proper gas sizing, venting, and electrical service. If the unit is at the end of its life, compare the repair cost with a new unit. Ask for a written quote that includes the permit, the disposal, and the venting.</p>

<h2>What plumbing repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Faucet repair or replacement</td><td>$150-$600</td></tr>
<tr><td>Toilet flapper or fill valve</td><td>$15-$250</td></tr>
<tr><td>Wax ring replacement</td><td>$200-$600</td></tr>
<tr><td>Drain snake or auger service</td><td>$150-$400</td></tr>
<tr><td>Main line leak repair</td><td>$500-$2,500</td></tr>
<tr><td>Water heater replacement</td><td>$1,200-$2,500</td></tr>
<tr><td>Solder or press fitting repair</td><td>$250-$800</td></tr>
<tr><td>Sump pump replacement</td><td>$300-$1,200</td></tr>
</table>
<p>Prices vary with the access, the material, the age of the pipe, and whether the work is a repair or a replacement. A shutoff valve in a crawlspace is cheaper than a slab leak. Ask for the diagnosis in writing, including the test result or the location of the leak. A quote that says only plumbing repair is not specific enough to compare.</p>

<h2>When to call a licensed plumber</h2>
<p>Call a plumber for a main line leak, a slab leak, a gas line, a water heater that leaks from the tank, a sewer backup, or a clog that returns after snaking. Call if you cannot shut off the water, if a valve breaks, or if you open a wall and find a problem you did not expect. Stop if you smell gas, if you see a bubble or a crack in the foundation, or if the water is contaminated. A licensed plumber can test the line, locate the leak, and tell you whether the repair is worth the cost.</p>
""",
    "before": "Shut off the water at the fixture valve or the main before you loosen a supply line, and open a faucet to drain the pressure. Keep a bucket and a towel under the work, and do not use a torch or an open flame near a gas leak. If you smell gas, leave the house and call the gas utility from outside.",
    "faqs": [
        ("What should I do if water is leaking right now?", "Shut off the fixture valve or the main water, open a faucet to drain pressure, and put a bucket under the leak. If you smell gas or cannot find the shutoff, leave the house and call the gas utility or a plumber."),
        ("Can I clear a drain with a chemical cleaner?", "Sometimes, but old pipes and partial clogs can be damaged or splash back. Try a plunger or a hand snake first, follow the label if you use a cleaner, and never mix products."),
        ("How much does it cost to replace a toilet wax ring?", "A wax ring replacement often runs $200-$600 with labor, depending on the access and whether the flange or floor needs repair. A toilet itself can cost more."),
        ("When should I call a plumber instead of trying DIY?", "Call for a main line leak, a slab leak, a gas line, a tank water heater leak, a sewer backup, or a clog that returns after snaking. If you cannot shut off the water, stop."),
    ],
    "cta_title": "Stop the leak, then fix the cause",
    "cta_text": "Shut off the water, dry the area, and test one repair at a time. If the leak returns, the pipe is brittle, or the water heater is leaking from the tank, call a licensed plumber and ask for a written diagnosis.",
    "related": [
        ("How to Fix a Leaky Faucet: Complete Guide", "page03-leaky-faucet.html"),
        ("How to Unclog a Sink: Complete Guide", "page05-unclog-sink.html"),
        ("How to Fix a Bathroom Sink Leak: Step-by-Step", "page17-bathroom-sink.html"),
        ("How to Repair a Toilet: Complete Guide", "page242_toilet-toilet-repair.html"),
        ("How to Repair a Water Heater: Complete Guide", "page56_hvac-water-heater-repair.html"),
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
    assert "<table>" in h and "<th>Typical cost</th>" in h and h.count("<tr>") >= 7, p["file"] + " cost table"
    assert p["file"] not in srcs, p["file"] + " is a redirect source"
    assert p["file"] not in rel, p["file"] + " self-linked"

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    body = re.sub(r"<[^>]+>", " ", h.split("<body>", 1)[1].split("</body>", 1)[0])
    print(f"wrote {p['file']}: {len(h)} bytes, {len(body.split())} body words")