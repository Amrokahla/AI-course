# One record per agent step: which step, what kind, the tool and arguments, and the tokens it cost.


class StepRecorder:
    def __init__(self):
        self.steps = []

    def record(self, step, reply, tool=None, args=None, got=None, text=None):
        u = reply.usage_metadata
        self.steps.append({"step": step,
                           "kind": "call" if tool else "answer",
                           "tool": tool, "args": args, "got": got,
                           "prompt": u.prompt_token_count,
                           "reply": u.candidates_token_count,
                           "total": u.total_token_count,
                           "text": text})
