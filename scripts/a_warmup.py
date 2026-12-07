# Part A: the three warm-up snippets.

reg = {}


def tool(f):
    reg[f.__name__] = f
    return f


@tool
def hello():
    return "hi"


print(list(reg))


def f(q: str, n: int = 3):
    pass


print(list(f.__annotations__))
print(f.__defaults__)

res = {"ok": False, "text": "boom"}
print(res["text"] if res["ok"] else "check the flag")
