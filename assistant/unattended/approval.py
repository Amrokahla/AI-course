# Actions someone else would see are held for a person; everything else runs now.


class ApprovalQueue:
    VISIBLE = ("send", "post", "delete")

    def __init__(self):
        self.pending = []

    def submit(self, action):
        if action in self.VISIBLE:
            self.pending.append(action)
            return "held for a person"
        return "did it now"
