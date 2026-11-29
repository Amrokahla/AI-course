# AI Course

A grounded assistant over the AI Stack Exchange corpus: it retrieves, answers only from what it retrieved, cites the passages it used, and declines when the corpus does not cover the question.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Put your Google AI Studio key in `.env` as `GOOGLE_API_KEY`, and copy the files from earlier sessions into `data/`:

- `corpus.jsonl`
- `chunks.jsonl`
- `chunk_index.npz`
- `eval_set.jsonl`

Load the chunks and their vectors into ChromaDB once, then check:

```bash
python -m scripts.build_store
python -m scripts.check_setup
```

## Structure

```
assistant/   settings, models, Gemini client, ChromaDB chunk store, dataset, sources
scripts/     one runnable step per part of the session
data/        corpus, chunks, index, evaluation set and chroma/ (not committed)
```

Run every script from the repo root with `python -m scripts.<name>`.
