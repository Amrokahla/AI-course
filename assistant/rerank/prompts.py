# Judge prompts for the reranker: the 0-2 scale and the 0-10 scale.

JUDGE = """Score how well each passage helps answer the question.

Use this scale:
2 - directly answers it
1 - related and useful, but does not answer it
0 - not useful

Reply with one line per passage, "number: score", and nothing else.

QUESTION
{q}

PASSAGES
{p}"""

FINE = """Rate how well each passage helps answer the question, from 0 to 10.

10 means it contains the answer. 5 means it is on the topic but does
not answer it. 0 means it is unrelated. Use the whole range; passages
that differ in usefulness must get different numbers.

Reply with one line per passage, "number: rating", and nothing else.

QUESTION
{q}

PASSAGES
{p}"""
