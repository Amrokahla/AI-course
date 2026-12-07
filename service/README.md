# corpus-agent service

The agent behind one HTTP endpoint: the third portfolio artifact.

## Run it locally

    uvicorn service.app:app --port 8000

## Run it in a container

    docker build -t corpus-agent .
    docker run -p 8000:8000 --env-file .env corpus-agent

## Endpoints

- `GET /health` — `{"ok": true}`
- `POST /ask` with `{"question": "..."}` — `answer`, `citations`, `cost_tokens`, `grounded`
  - `422` for an empty or oversized question
  - `429` when the request would cost more than the per-request budget

The agent in `service/agent_stub.py` is a declared stand-in so the service runs without a key; replace it with the
agent from `assistant/agent/` to serve the real thing.
