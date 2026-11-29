# Reads and writes the JSONL files in data/ and loads the evaluation questions.

import json

from assistant.core.settings import settings
from assistant.core.models import Question


class Dataset:
    def read(self, name):
        with open(f"{settings.data_dir}/{name}", encoding="utf-8") as handle:
            return [json.loads(line) for line in handle]

    def write(self, name, rows):
        with open(f"{settings.data_dir}/{name}", "w", encoding="utf-8") as handle:
            for row in rows:
                handle.write(json.dumps(row, ensure_ascii=False) + "\n")

    def questions(self):
        return [Question(id=q["id"], title=q["title"], doc_id=f"ai-se-{q['id']}")
                for q in self.read("eval_set.jsonl")]
