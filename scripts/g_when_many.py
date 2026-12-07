# Part G: the cases worth splitting for, and the ones that are not reasons.

reasons = [("genuinely parallel", "two searches that do not depend on each other"),
           ("different permissions", "one part may write, the rest must not"),
           ("different tools", "one part needs a server the others should not reach"),
           ("separately testable", "a part you want to run and check on its own")]
for name, why in reasons:
    print(f"{name:22} {why}")
print()
for r in ["it feels more capable", "the diagram looks better", "everyone else uses orchestrators"]:
    print("not a reason:", r)
