# Part A: the three warm-up snippets.

steps = 0
while steps < 3:
    steps += 1
    print("step", steps)

call = {"name": "add", "args": {"a": 2, "b": 3}}
f = {"add": lambda a, b: a + b}
print(f[call["name"]](**call["args"]))

out = {"results": ["a", "b"]}
print("results" in out)
print(len(out["results"]))
