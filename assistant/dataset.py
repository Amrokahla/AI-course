import json

from assistant.models import Question


class Dataset:
    def __init__(self, settings):
        self.data_dir = settings.data_dir

    def read(self, name):
        with open(f"{self.data_dir}/{name}", encoding="utf-8") as handle:
            return [json.loads(line) for line in handle]

    def write(self, name, rows):
        with open(f"{self.data_dir}/{name}", "w", encoding="utf-8") as handle:
            for row in rows:
                handle.write(json.dumps(row, ensure_ascii=False) + "\n")

    def questions(self):
        return [Question(id=q["id"], title=q["title"], own=f"ai-se-{q['id']}")
                for q in self.read("eval_set.jsonl")]
