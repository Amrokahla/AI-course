# AI Course

A grounded assistant over the AI Stack Exchange corpus: it retrieves, answers only from what it retrieved, cites the passages it used, and declines when the corpus does not cover the question.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Put your Google AI Studio key in `.env` as `GOOGLE_API_KEY`. The files from earlier sessions are already in `data/`:

- `corpus.jsonl`
- `chunks.jsonl`
- `chunk_index.npz`
- `eval_set.jsonl`

Load the chunks and their vectors into ChromaDB once, then check:

```bash
python -m scripts.setup.build_store
python -m scripts.setup.check_setup
```

## Structure

```
assistant/
  core/         settings, Gemini client, data models
  data/         dataset files, ChromaDB chunk store, vectors
  retrieval/    shortlist, source block
  rerank/       judge prompts, reranker
  evaluation/   hit counts, recall@k, MRR, NDCG
  indexes/      HNSW, IVF and IVF-PQ measured against exact search
  patterns/     corrective RAG grading
  agent/        corpus tools, tool declarations, the agent loop
  trace/        step records, reading and pricing recorded runs
  cache/        response, semantic, embedding, retrieval, tool-result and session caches
  control/      step ceiling, budget, novelty check, deadline, cancel flag
  verify/       post-conditions, harness, judge, self-correction
  memory/       context budget, scratchpad, summaries, memory that outlives a run
  servers/      MCP tool servers: the corpus server, a client connection, design and untrusted examples
  multi/        one agent or many: task shapes and the cost of splitting a run
  unattended/   schedules, once-only actions, checkpoints, approvals, retry caps
  evalset/      hand-scored rubric read four ways, cheap output signals, regression gates
  observe/      runs as a population: success rate, cost per completion, spread, waste, alerts
  security/     injection results and significance, a scoped detector, the grant a run needed
server/         corpus-tools, the standalone MCP server (second portfolio artifact) and its README
tests/          launches the server as a process and calls every tool
scripts/
  setup/        build the ChromaDB store, check the data
  goals.py      the goal the agent scripts work on
  a_ … g_       one runnable step per part of this session
data/           corpus, chunks, index and evaluation set; runs/ holds recorded agent runs; eval/ the rubric and outputs; chroma/ is built locally
```

Run every script from the repo root with `python -m scripts.<name>`, e.g. `python -m scripts.d_replace_or_ride`, and `python -m tests.test_server`.

## Branches

Each session has its own branch, `session-11`, `session-12` and so on. Check out the branch for the session you are in: `assistant/` holds everything built so far, and `scripts/` holds that session's runnable steps.
