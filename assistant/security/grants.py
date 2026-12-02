# The grant a run actually needed: the tools it called and the argument keys it used, read off its trace.


def used(trace):
    tools = sorted({s["tool"] for s in trace if s.get("tool")})
    keys = sorted({k for s in trace for k in (s.get("args") or {})})
    return tools, keys


def stored(trace):
    first = trace[0]
    counts = [k for k in first if str(first[k]).isdigit()]
    verbatim = [k for k in ("args", "got") if k in first]
    return counts, verbatim, sum(1 for s in trace if s.get("args"))
