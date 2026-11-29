# RepoSage

RepoSage answers questions about a codebase using source-aware retrieval. It parses supported languages into syntax-based chunks, indexes dense and BM25 sparse embeddings in Qdrant, and returns relevant file and line references. With an LLM key, it can generate cited answers. A FastAPI service and a small browser interface expose the same workflow.

The project was developed collaboratively. This repository is independently maintained by Sushant Tiwari.

## Features

- AST-aware chunking for Python, JavaScript, TypeScript, Java, Go, Rust, C/C++, Ruby, C#, and PHP, with text fallback for other files.
- Dense, sparse, or reciprocal-rank-fused hybrid retrieval.
- Cited answers through Gemini or Anthropic; retrieval remains available without an LLM key.
- Optional LangGraph loop for complex questions.
- Retrieval, chunking, and LLM-judged evaluation scripts.
- CLI, JSON API, and browser interface.

## Architecture and stack

`ingest` walks a repository → `chunking` splits source → `embeddings` creates dense and sparse vectors → `index` stores them in Qdrant → `retrieve` searches → `generate` or `agentic` produces an answer. `web` exposes the pipeline through FastAPI. Python 3.12, tree-sitter, FastEmbed, Qdrant, LangGraph, FastAPI, and Uvicorn are the principal dependencies. Qdrant's local disk mode is the default, so a separate database is optional.

## Install and configure

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set `GEMINI_API_KEY` in `.env` for generated answers. Alternatively, set `REPOSAGE_LLM_PROVIDER=anthropic` and `ANTHROPIC_API_KEY`. Leave both absent for retrieval-only use. `REPOSAGE_QDRANT_URL` connects to a Qdrant server; otherwise the local `qdrant_data/` directory is used. `REPOSAGE_INDEX_REPO` selects the repository indexed automatically by the web app. `REPOSAGE_SOURCE_BASE_URL` controls citation links; its default deployment value points to this repository. See `.env.example` for other model and chunking options. Never commit `.env`.

## Run

```bash
python -m reposage.cli index .
python -m reposage.cli stats
python -m reposage.cli ask "How does hybrid retrieval work?"
python -m reposage.cli ask "Compare chunking and retrieval" --agentic
REPOSAGE_INDEX_REPO=. uvicorn reposage.web:app --host 127.0.0.1 --port 8000
```

Open <http://127.0.0.1:8000>. The first query can take longer while embedding models download and the repository is indexed. Docker is another option: `docker build -t reposage .` followed by `docker run --rm -p 7860:7860 -e GEMINI_API_KEY=... reposage` (omit the key for retrieval-only use).

## API

`GET /api/health` returns service status, selected provider, and whether an LLM key is configured. `POST /api/ask` accepts `{"question":"How are chunks indexed?","agentic":false}` and returns `answer`, `sources`, `path`, and `llm_ready`. Each source includes a file path, line range, symbol, score, and optional URL. Interactive API docs are at `/docs`.

```bash
curl -s http://127.0.0.1:8000/api/health
curl -s http://127.0.0.1:8000/api/ask -H 'Content-Type: application/json' -d '{"question":"How are chunks indexed?"}'
```

## Tests and evaluation

```bash
python -m pytest tests
python -m reposage.eval.retrieval_eval
python -m reposage.eval.chunking_eval
python -m reposage.eval.answer_eval
```

Run `index .` before retrieval and answer evaluations. The chunking evaluation builds a separate fixed-size baseline index. The answer evaluation requires an LLM key and incurs provider API usage. Evaluation scores depend on the indexed code, selected models, and available provider quota; run the scripts to obtain current results.
