# Session cache: recent turns in a hot store with a sliding TTL, every turn kept in a database.

import sqlite3
import time


class SessionStore:
    def __init__(self, ttl, clock=time.time, db=":memory:"):
        self.ttl, self.clock = ttl, clock
        self.hot = {}                       # stands in for Redis
        self.db = sqlite3.connect(db)       # stands in for Postgres
        self.db.execute("create table if not exists turns (chat, n, role, text)")

    def load(self, chat):
        entry = self.hot.get(chat)
        if entry and self.clock() - entry["at"] < self.ttl:
            entry["at"] = self.clock()
            return entry["turns"], "hot"
        rows = self.db.execute("select role, text from turns where chat = ? order by n",
                               (chat,)).fetchall()
        turns = [{"role": r, "text": t} for r, t in rows]
        self.hot[chat] = {"turns": turns, "at": self.clock()}
        return turns, "restored" if rows else "new"

    def append(self, chat, role, text):
        turns, _ = self.load(chat)
        turns.append({"role": role, "text": text})
        self.db.execute("insert into turns values (?, ?, ?, ?)", (chat, len(turns), role, text))
