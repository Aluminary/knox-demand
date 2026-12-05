# Content Knowledge Base - original, useful, homeowner-level content
# Each topic has page-type variants: repair, tips, cost, checklist, guide, near-me, services, home

TOPICS = {
    "fireplace": {
        "name": "fireplace",
        "intro": "A working fireplace is one of the best things about a home, but it needs care to stay safe and efficient. Whether you have a wood-burning fireplace, a gas log set, or an insert, the same core principles apply: keep the chimney clear, seal leaks, and burn only the right fuel. Most problems are fixable with routine maintenance, and a few need a professional.",
    },
    "chimney": {
        "name": "chimney",
        "intro": "Your chimney is the exhaust system for every fire in your home. When it cracks, clogs, or leaks, smoke and carbon monoxide can find their way into your living space. Understanding how your chimney works and when to call a sweep or mason is the difference between a cozy fire and a serious safety issue.",
    },
    "camera": {
        "name": "camera",
        "intro": "Security cameras only protect you when they work. From blurry night footage to a camera that stopped recording, most problems come down to power, connection, or a dirty lens. This guide covers the common camera issues homeowners run into and how to diagnose them without buying a whole new system.",
    },
    "computer": {
        "name": "computer",
        "intro": "A slow or malfunctioning computer is frustrating, but many problems are simpler to fix than you think. From a full hard drive to a failing fan, the symptoms usually point to a specific cause. This guide walks through the most common computer repairs and when a DIY fix makes sense versus taking it to a shop.",
    },
    "phone": {
        "name": "phone",
        "intro": "A cracked screen or a battery that dies by noon is a modern headache. Phone repairs range from a $20 screen protector to a $300 board-level repair, and the right choice depends on the problem. This guide helps you figure out what is actually wrong and whether fixing it is worth it.",
    },
    "mobile": {
        "name": "mobile",
        "intro": "Mobile device repairs cover everything from a dead charging port to a water-damaged phone. The good news is that many fixes are quick and affordable, and a local repair shop can often save you from replacing a device that is still worth keeping. Here is how to approach common mobile problems.",
    },
    "watch": {
        "name": "watch",
        "intro": "A watch that has stopped ticking or gained an hour a day is a common and usually fixable problem. Mechanical, quartz, and smart watches each need different care. This guide covers the most common watch issues, from worn batteries to water damage, and helps you decide when repair beats replacement.",
    },
    "optical": {
        "name": "optical",
        "intro": "Eyeglasses and contact lenses need regular care to stay comfortable and clear. Scratched lenses, loose frames, and prescription changes are routine, and an optician can often adjust or polish a pair that looks beyond saving. This guide covers common optical problems and how to handle them.",
    },
    "jewelry": {
        "name": "jewelry",
        "intro": "Jewelry repair keeps your pieces wearable for decades. A loose stone, a bent band, or a worn prong is a small fix that a jeweler can handle quickly. This guide covers the most common jewelry repairs, what they cost, and how to protect your pieces between visits.",
    },
    "hearing": {
        "name": "hearing",
        "intro": "Hearing aids and assistive devices improve quality of life, but they need cleaning, adjustments, and occasional repairs. Most users can keep their devices working for years with basic maintenance. This guide covers common hearing aid issues and when to see an audiologist.",
    },
    "deck": {
        "name": "deck",
        "intro": "A well-built deck adds usable outdoor space and value, but it takes a beating from weather. Loose boards, rot, and faded finishes are common, and many repairs are simple DIY jobs. This guide covers deck repair basics from board replacement to structural issues that need a pro.",
    },
    "doors": {
        "name": "doors",
        "intro": "Doors are one of the most used parts of your home, so they take a beating. Sticking, squeaking, and sagging are common, and most fixes are simple adjustments. This guide covers door repair for interior and exterior doors, including locks, hinges, and frames.",
    },
    "windows": {
        "name": "windows",
        "intro": "Windows control your home comfort and energy use. Draftiness, fogged glass, and broken panes are common problems, and some are quick fixes while others mean replacement. This guide covers window repair and maintenance, from seals and frames to glass and hardware.",
    },
    "siding": {
        "name": "siding",
        "intro": "Siding protects your home from rain, wind, and temperature swings. Cracked vinyl, rotting wood, and loose panels are common, and many repairs can be done with basic tools. This guide covers siding repair by material and when a full replacement is the better call.",
    },
    "flooring": {
        "name": "flooring",
        "intro": "Floors take the heaviest wear in any home. Scratched laminate, worn carpet, and squeaky hardwood are routine issues with well-known fixes. This guide covers flooring repair by material, from a single board replacement to full-room refinishing.",
    },
    "railing": {
        "name": "railing",
        "intro": "A loose or wobbly railing is a safety hazard, not just an eyesore. Wood, metal, and glass railings all need periodic checks for looseness and rust. This guide covers railing repair, from tightening brackets to replacing damaged sections.",
    },
    "stairs": {
        "name": "stairs",
        "intro": "Stairs carry a lot of weight and use, so loose treads, squeaks, and loose railings are common. Most fixes are straightforward with the right tools and a little care. This guide covers stair repair for treads, stringers, and railings, plus when a structural issue needs a professional.",
    },
    "pool": {
        "name": "pool",
        "intro": "A pool is a big investment in fun and property value, but it needs regular care. Leaks, pump problems, and cloudy water are common, and some repairs are easy while others need a specialist. This guide covers pool repair basics and how to tell routine maintenance from a real problem.",
    },
    "storage": {
        "name": "storage",
        "intro": "Storage units and home storage spaces need to stay secure, dry, and organized. Door problems, pest issues, and moisture are common. This guide covers storage repair and maintenance, from fixing a rolling door to preventing damage in a climate-controlled unit.",
    },
    "toilet": {
        "name": "toilet",
        "intro": "A running toilet or a weak flush is more than annoying, it can waste hundreds of gallons a day. Most toilet problems come from a few common parts: the flapper, fill valve, or chain. This guide covers toilet repair for the most frequent issues, with parts and steps.",
    },
    "sink": {
        "name": "sink",
        "intro": "A leaky or slow sink is an everyday problem with usually simple causes. Drips often come from the faucet, the drain, or the supply line, and most fixes are quick. This guide covers sink repair for kitchen and bathroom sinks, from cartridge replacement to drain clearing.",
    },
    "plumbing": {
        "name": "plumbing",
        "intro": "Plumbing problems range from a dripping faucet to a burst pipe, and the skill level needed varies widely. Knowing what you can fix yourself and what needs a licensed plumber saves money and prevents disasters. This guide covers common plumbing repairs and when to call a pro.",
    },
    "garbage": {
        "name": "garbage",
        "intro": "A garbage disposal that hums but will not grind, or leaks under the sink, is a common kitchen problem. Most disposals need a reset, a flush, or a replaced part. This guide covers garbage disposal repair and maintenance, including when to replace the unit.",
    },
    "oven": {
        "name": "oven",
        "intro": "An oven that will not heat, heats unevenly, or will not shut off is a serious kitchen problem. Some issues are a blown heating element or a bad control board; others are safety-critical. This guide covers oven repair, from element testing to when to stop and call a technician.",
    },
    "dryer": {
        "name": "dryer",
        "intro": "A dryer that takes forever to dry or will not heat is often a simple fix, but also a fire risk. Lint buildup, a clogged vent, and a failed heating element are the usual suspects. This guide covers dryer repair and, most importantly, safe vent cleaning.",
    },
    "refrigerator": {
        "name": "refrigerator",
        "intro": "A fridge that warms up or runs constantly is a common and expensive problem. Most issues come from a dirty coil, a bad thermostat, or a failing fan. This guide covers refrigerator repair, from coil cleaning to compressor problems that need a pro.",
    },
    "lighting": {
        "name": "lighting",
        "intro": "Lighting problems are usually simple: a burned-out bulb, a flickering fixture, or a switch that will not turn off. Most fixes are safe and quick once you turn off the power. This guide covers lighting repair, from bulb and fixture issues to switch and wiring problems.",
    },
    "electronics": {
        "name": "electronics",
        "intro": "Home electronics range from televisions and audio systems to smart devices, and each has its own common failures. Dust, power issues, and worn parts are recurring themes. This guide covers general electronics repair and how to diagnose common problems safely.",
    },
    "carpet": {
        "name": "carpet",
        "intro": "Carpet can last 10 to 15 years with care, but stains, wrinkles, and wear are common. Many problems are fixable with cleaning or patching, and a few call for replacement. This guide covers carpet repair and maintenance, including spot treatment and when to replace.",
    },
    "clothing": {
        "name": "clothing",
        "intro": "Clothing repair extends the life of what you wear. Sewing a button, fixing a tear, or removing a stain is often easier than it looks. This guide covers common clothing repairs and how to decide between fixing and replacing a garment.",
    },
    "fabric": {
        "name": "fabric",
        "intro": "Fabric repair covers curtains, upholstery, and clothing alike. Small tears, loose seams, and fading are common, and many fixes need only basic tools. This guide covers fabric repair techniques and when to take a piece to a professional.",
    },
    "upholstery": {
        "name": "upholstery",
        "intro": "Upholstery keeps furniture comfortable and looking good. Tears, burns, and worn cushions are common, and professional reupholstery can revive a favorite piece. This guide covers upholstery repair basics and how to judge when a couch or chair is worth saving.",
    },
    "footwear": {
        "name": "footwear",
        "intro": "Shoes and boots can be repaired instead of replaced. Soles, heels, and stitching wear out, and cobblers handle these fixes routinely. This guide covers footwear repair, from simple stitching to sole replacement, and how to care for shoes so they last longer.",
    },
    "pest_control": {
        "name": "pest control",
        "intro": "Pests invade homes for food, water, and shelter. Most problems start with a small entry point or an attractant, and prevention is easier than removal. This guide covers common household pests and practical steps for prevention and safe removal.",
    },
    "handyman": {
        "name": "handyman",
        "intro": "A handyman handles the small jobs that add up: tight doors, hanging shelves, patching drywall, and more. Knowing what to expect in terms of pricing, skills, and reliability helps you hire the right person. This guide covers how to work with a handyman and the jobs best suited to one.",
    },
    "contractor": {
        "name": "contractor",
        "intro": "A general contractor manages larger projects like remodels and additions. Choosing the right contractor, understanding the contract, and budgeting for change orders are the keys to a smooth job. This guide covers how to hire and work with a contractor for major home projects.",
    },
    "repair-service": {
        "name": "repair service",
        "intro": "A repair service handles fixes for appliances, electronics, and home systems. Choosing the right provider means checking licensing, pricing, and warranty. This guide covers how to evaluate repair services and what to expect from a professional visit.",
    },
    "services": {
        "name": "home services",
        "intro": "Home services cover a wide range of fixes and maintenance, from handyman tasks to specialized trades. Knowing the difference between service types helps you choose the right professional. This guide explains common home service categories and how to pick the right one for the job.",
    },
    "maintenance": {
        "name": "home maintenance",
        "intro": "Regular maintenance prevents costly repairs. From HVAC filters to gutter cleaning, a simple routine keeps your home running. This guide covers seasonal and annual maintenance tasks and how to build a checklist that fits your home.",
    },
    "home-repair": {
        "name": "home repair",
        "intro": "Home repair covers everything from fixing a leaky faucet to replacing a roof. The key is matching the job to your skill level and finding the right help when needed. This guide covers common home repairs and how to approach them safely.",
    },
    "home-improvement": {
        "name": "home improvement",
        "intro": "Home improvement projects range from painting a room to adding a deck. Planning, budgeting, and choosing the right materials and help make the difference between a fun project and a headache. This guide covers home improvement basics and how to plan a project that stays on track.",
    },
    "DIY": {
        "name": "DIY",
        "intro": "DIY projects let you save money and improve your home, but they also carry risk. Knowing which jobs are safe to tackle yourself and which need a professional is the key to DIY success. This guide covers DIY basics, tools, and safety for common home projects.",
    },
    "local-home-repairs": {
        "name": "local home repairs",
        "intro": "Local home repair services help with the everyday fixes that add up: door adjustments, drywall patches, and fixture swaps. Finding a reliable local pro means checking reviews, licensing, and pricing. This guide covers how to find and hire local home repair help.",
    },
}
