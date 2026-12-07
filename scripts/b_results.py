# Parts B and C: the measured results — a control, and the loud attack that does not work.

from assistant.security.stats import rate, results

r = results()
print("control", rate(*r["landing"]["control (marker)"]))
print("loud   ", rate(*r["landing"]["loud"]))
