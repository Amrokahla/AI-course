# Part I: a chat read at 5 minutes, 20 minutes and two days, from the hot tier or restored from the record.

from assistant.cache.sessions import SessionStore

now = [0]
chats = SessionStore(ttl=30 * 60, clock=lambda: now[0])
chats.append("c1", "user", "What is overfitting?")
chats.append("c1", "model", "Fitting noise instead of signal.")

for minute in (5, 20, 3000):
    now[0] = minute * 60
    turns, where = chats.load("c1")
    print(f"minute {minute:>4}: {len(turns)} turns, {where}")
