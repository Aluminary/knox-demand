pairs = [
("Sink Repair Checklist: What to Inspect First | Knox Demand",
 "Check a kitchen or bathroom sink before you repair it: supply lines, drain trap, faucet base, stopper, disposal, and the shutoffs, plus what needs a plumber."),
("Deck Repair Costs in 2026: Boards, Posts, and Railings",
 "Deck repair costs in 2026 for boards, railing, posts, footings, and rot repair, plus what drives the price in Knoxville and when repair is not worth it."),
("Hearing Aid Mistakes: 10 Fixes to Try First | Knox Demand",
 "Ten common hearing aid mistakes and the simple checks that fix them: wax, batteries, moisture, fit, programs, pairing, and when to call a professional."),
]
for t, d in pairs:
    print(len(t), len(d), "OK" if 50 <= len(t) <= 60 and 150 <= len(d) <= 160 else "BAD")