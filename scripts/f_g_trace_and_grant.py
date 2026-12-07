# Parts F and G: what a recorded step stores verbatim, and the grant the run actually needed.

from assistant.security.grants import stored, used
from assistant.trace.runs import Runs

trace = Runs().load("bad_run")
counts, verbatim, with_args = stored(trace)
print("stored as counts   :", counts)
print("stored verbatim    :", verbatim)
print("steps carrying args:", with_args)
print()
tools, keys = used(trace)
print("tools actually called:", tools)
print("argument keys used   :", keys)
print("everything else is a grant nothing used")
