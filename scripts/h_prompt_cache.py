# Part H: Session 13's prompt growth, then forty documents sent prefix-first and question-first.

from assistant.core.client import Gemini
from assistant.core.settings import settings
from assistant.data.dataset import Dataset
from assistant.trace.runs import Runs

bad = Runs().load("bad_run")
previous = 0
for r in bad:
    print(f"step {r['step']}  sent {r['prompt']:>4}  repeated {previous:>4}  new {r['prompt'] - previous:>4}")
    previous = r["prompt"]
print()

docs = Dataset().read("corpus.jsonl")
PREFIX = ("You answer questions about the documents below. Cite the document id.\n\n" +
          "\n\n".join(f"[{d['id']}] {d['title']}\n{d['text']}" for d in docs[80:120]))
client = Gemini().client


def ask(question, prefix_first=True):
    if prefix_first:
        body = PREFIX + "\n\nQUESTION\n" + question
    else:
        body = "QUESTION\n" + question + "\n\n" + PREFIX
    r = client.models.generate_content(model=settings.chat_model, contents=body, config=settings.no_think)
    u = r.usage_metadata
    return u.prompt_token_count, u.cached_content_token_count or 0


asks = ["Which document discusses the Turing test?",
        "Which document mentions neural networks?",
        "Which document is about chess?"]
for first in (True, False):
    print("prefix first" if first else "question first")
    for q in asks:
        sent, cached = ask(q, first)
        print(f"  {sent} sent {cached:>6} cached {cached / sent:4.0%}")
