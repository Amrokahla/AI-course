# Part E: where each field of one reply came from in the course.

provenance = {
    "citations":    "session 11 — grounded in the corpus",
    "grounded":     "session 15 — a post-condition",
    "cost_tokens":  "session 22 — cost per task",
    "429 refusal":  "session 15 — a budget limit",
    "trace id":     "session 13 — the trace",
    "scoped tools": "session 23 — least privilege"}

for field, origin in provenance.items():
    print(f"{field:13} {origin}")
