# Turns token counts into money, with the rates written down where you can see and date them.


class Pricing:
    def __init__(self, in_per_m, out_per_m):
        self.in_per_m, self.out_per_m = in_per_m, out_per_m

    def price(self, steps):
        sent = sum(r["prompt"] for r in steps)
        back = sum(r["reply"] for r in steps)
        return sent / 1e6 * self.in_per_m + back / 1e6 * self.out_per_m
