import csv
rows = list(csv.reader(open('C:/Users/Nathans first comput/knox/audit_output.csv', encoding='utf-8')))
data = rows[1:]
ids = ['page03-leaky-faucet.html','page10-roof-gut.html','page11-lawn.html','page02-preapproval.html','page06-electrical.html','page15-checklist.html','page05-unclog-sink.html','page09-hvac-system.html','page14-paint.html','page13-safety.html','page16-pipe.html','page07-toilet.html','page01-afford.html','page12-pests.html','page17-bathroom-sink.html']
for r in data:
    if r[0] in ids:
        print(f"{r[0]} | {r[1]} | {r[2][:45]} | {r[3][:30]} | {r[4][:40]} | {'Y' if r[5] else 'N'}")
