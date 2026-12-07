# Part C: ten FAQ requests through a response cache, then four ways to ask one question.

from assistant.cache.response import ResponseCache
from assistant.core.client import Gemini

faq = ResponseCache(Gemini())
traffic = ["What is overfitting?", "What is a learning rate?",
           "What is overfitting?", "What is an epoch?",
           "What is overfitting?", "What is a learning rate?",
           "What is overfitting?", "What is an epoch?",
           "What is overfitting?", "What is a learning rate?"]

for q in traffic:
    faq.ask(q + " Answer in one sentence.")

print("requests     ", len(traffic))
print("model calls  ", faq.misses, "  cache hits", faq.hits)
print("tokens paid  ", faq.paid, " tokens saved", faq.saved)
print()

variants = ["What is overfitting?", "what is overfitting?",
            "What is  overfitting?", "What's overfitting?"]
for q in variants:
    before = faq.misses
    faq.ask(q + " Answer in one sentence.")
    how = "hit" if faq.misses == before else "MISS, paid again"
    print(f"{q!r:25} {how}")

def normal(q):
    return " ".join(q.lower().split())

print("distinct keys, raw:", len({faq.key(q) for q in variants}),
      " normalised:", len({faq.key(normal(q)) for q in variants}))
