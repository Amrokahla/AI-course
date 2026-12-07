# Part B: the set Session 08 left you — cases, variants, outputs, criteria.

from assistant.data.dataset import Dataset
from assistant.evalset.outputs import Outputs
from assistant.evalset.rubric import Rubric

cases = Dataset().read("eval_set.jsonl")
outputs, rubric = Outputs(), Rubric()
print(len(cases), "cases,", len(outputs.kinds), "variants,", len(outputs.rows), "outputs")
print(len(rubric.criteria), "criteria,", rubric.scale)
