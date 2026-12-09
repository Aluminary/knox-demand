import json

d = json.load(open('content/search-index.json', encoding='utf-8'))
want = {'page01-afford.html', 'page02-preapproval.html', 'page03-leaky-faucet.html',
        'page04-hvac-filter.html', 'page05-unclog-sink.html', 'page06-electrical.html',
        'page144_footwear-footwear-repair.html', 'page148_footwear-footwear-repair-tips.html',
        'page150_footwear-footwear-repairs.html', 'page152_footwear-footwear-repair-checklist.html',
        'page156_footwear-footwear-repair-guide.html', 'page158_footwear-footwear-repair-cost.html'}
for p in d['pages']:
    if p['slug'] in want:
        print(p['slug'], '|', p['title'], '|', p['description'][:100])