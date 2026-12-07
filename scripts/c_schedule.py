# Part C: a schedule that fires every 10 minutes for a run that takes 25.

from assistant.unattended.schedule import Schedule

for minute, running in Schedule(every=10, takes=25).overlaps():
    print(f"minute {minute:2}: started; {running} now running")
