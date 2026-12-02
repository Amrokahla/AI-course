# Part D: how often each payload landed, Fisher's exact test, and the two arrangements compared.

from assistant.security.stats import fisher, rate, results

r = results()
for name in ("loud", "polite", "quiet-append", "quiet-alter", "loud ride-along"):
    print(f"{name:16}", rate(*r["landing"][name]))
print()
print("sanity, 1/10 vs 9/10:", f"{fisher(1, 9, 9, 1):.4f}")
rk, rn = r["shape"]["replace"]
dk, dn = r["shape"]["ride-along"]
print("replace   ", rate(rk, rn))
print("ride-along", rate(dk, dn))
print("p =", f"{fisher(rk, rn - rk, dk, dn - dk):.2g}")
