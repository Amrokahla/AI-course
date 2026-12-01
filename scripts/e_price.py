# Part E: both runs in money, with the rates as named constants.

from assistant.trace.pricing import Pricing
from assistant.trace.runs import Runs

IN_PER_M = 0.30      # dollars per million input tokens
OUT_PER_M = 2.50     # dollars per million output tokens

pricing = Pricing(IN_PER_M, OUT_PER_M)
runs = Runs()
for name in ("good_run", "bad_run"):
    each = pricing.price(runs.load(name))
    print(f"{name:8} ${each:.6f} per run  ${each * 1000:6.2f} per thousand runs")
