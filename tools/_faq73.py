import json
import os

path = "content/page12-pests.html"
t = open(path, encoding="utf-8").read()

faqs = [
    ("How do I keep ants out of the kitchen?",
     "Wipe up crumbs and sweet spills, seal gaps around pipes and baseboards, and use gel bait along the trail rather than a broadcast spray. Bait kills the colony; spray often just scatters the ants."),
    ("What should I do about bedbugs?",
     "Do not move bedding or furniture to other rooms, which can spread them. Book a professional inspection and treatment, and follow the prep instructions about laundry and vacuuming."),
    ("Are termites a do-it-yourself problem?",
     "No. Termite treatment usually involves licensed products and equipment. Get an inspection, and ask about a written treatment plan and warranty."),
    ("How do I prevent pests all year?",
     "Seal cracks and gaps, fix leaks, store food in sealed containers, keep vegetation trimmed away from the house, and store firewood off the ground and away from the walls."),
]

section = ['<h2>Frequently asked questions</h2>']
for q, a in faqs:
    section.append(
        '<div style="border-top:1px solid #e3e7ea;padding:14px 0;">'
        f'<h3 style="margin:0 0 6px;font-size:16px;color:#1f4e79;">{q}</h3>'
        f'<p style="margin:0;font-size:15px;">{a}</p></div>'
    )
section = "\n".join(section)

needle = '<div class="cta">'
assert t.count(needle) == 1
t = t.replace(needle, section + "\n" + needle, 1)

faq_json = json.dumps(
    {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in faqs
        ],
    },
    indent=2,
)

assert t.count("</head>") == 1
t = t.replace("</head>", f'<script type="application/ld+json">\n{faq_json}\n</script>\n</head>', 1)
open(path, "w", encoding="utf-8").write(t)
print("faqs inserted", len(faqs))