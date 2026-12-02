# Part A: the three warm-up snippets.


def f(q: str) -> str:
    """Find things."""
    return q


print(f.__doc__)


class Known(Exception):
    pass


try:
    raise Known("say why")
except Known as e:
    print("handled:", e)


def tool(n: int) -> int:
    return n * 2


for n in (1, 5):
    print(n, tool(n))
