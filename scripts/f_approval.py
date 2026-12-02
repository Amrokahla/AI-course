# Part F: what runs now and what waits for a person.

from assistant.unattended.approval import ApprovalQueue

queue = ApprovalQueue()
for action in ("read", "draft", "send", "delete"):
    print(f"{queue.submit(action):18}: {action}")
print("waiting:", queue.pending)
