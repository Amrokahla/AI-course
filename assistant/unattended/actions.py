# Three classes of action, by what running them twice does: reads, additions, and charges that cannot be undone.


class Ledger:
    def __init__(self):
        self.reads, self.entries, self.charges = [], [], []

    def look_up(self, key):
        self.reads.append(key)                 # changes nothing

    def add_entry(self, text):
        self.entries.append(text)              # twice leaves two

    def charge(self, user, amount):
        self.charges.append((user, amount))    # a stand-in: cannot be undone


class OnceOnly:
    """Runs an action at most once per key, so a retried run cannot repeat it."""

    def __init__(self):
        self.done = set()

    def run(self, key, action, *args):
        if key in self.done:
            return False
        action(*args)
        self.done.add(key)
        return True
