# Part H: the same change through three gates.

from assistant.evalset.gates import Gates
from assistant.evalset.rubric import Rubric

for name, passed in Gates(Rubric()).check():
    print(f"{name:26} {'pass' if passed else 'FAIL'}")
