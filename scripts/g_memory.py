# Part G: two facts written down on purpose, then checked for age before they are trusted.

import datetime

from assistant.memory.store import MemoryStore

memory = MemoryStore("data/memory/memory.jsonl")
memory.clear()
written = datetime.date(2026, 9, 17)
memory.remember("corpus", "ai-stackexchange", "the run was asked to answer from it", written)
memory.remember("seif_doc", "ai-se-8048", "the only document the failing run ever read", written)

today = datetime.date(2026, 11, 1)
for row in memory.rows():
    age = memory.age(row, today)
    print(f"{row['key']:10} {age:3} days old  ->", "re-check" if age > 30 else "trust")
