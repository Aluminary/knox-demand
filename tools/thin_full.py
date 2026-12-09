import re, glob, os

def words(s):
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\u2019\-]*", t))

names = ["page500-story-home-journey", "page264_mobile-mobile-repair", "page54_pool-pool-repair",
         "page27_hvac-boiler-repair", "page284_phone-phone-repair", "page56_hvac-water-heater-repair",
         "page40_hvac-ac-repair", "page160_footwear-footwear-repair-services", "page242_toilet-toilet-repair"]
for n in names:
    hits = glob.glob('content/' + n + '*.html')
    for f in hits:
        s = open(f, encoding='utf-8').read()
        print(words(s), os.path.basename(f))