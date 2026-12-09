"""Fill the last four live descriptions that were under 150 characters."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_batch72 import ROOT, set_description

DESC = {
    "page224_electronics-electronics-repair.html": "Fix common electronics problems at home without replacing the device. Clear steps for TVs, computers, audio gear, and small appliances, plus safety limits.",
    "page500-story-home-journey.html": "A homeowner's account of small repairs that added up over a year, what each fix cost, and what was worth doing yourself. A practical, plainspoken log.",
    "page501-story-home-fixes-planting.html": "A follow-up account of home repairs and planting in Knoxville, from leaky pipes to a greener lawn, with the lessons learned and the jobs worth hiring out.",
    "terms.html": "Read the terms for using Knox Demand's home repair guides, including acceptable use, accuracy limits, affiliate links, and responsibility for your own repairs.",
}

if __name__ == "__main__":
    for f, d in DESC.items():
        print(len(d), f)
        set_description(os.path.join(ROOT, f), d)
    print("done")