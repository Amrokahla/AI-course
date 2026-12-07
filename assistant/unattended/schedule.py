# A schedule that fires faster than a run finishes, and what overlapping runs look like.


class Schedule:
    def __init__(self, every, takes):
        self.every, self.takes = every, takes

    def overlaps(self, minutes=60):
        running = []
        for t in range(0, minutes, self.every):
            running = [r for r in running if r + self.takes > t]
            running.append(t)
            yield t, len(running)
