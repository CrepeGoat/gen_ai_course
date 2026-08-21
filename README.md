# Comprehensive Generative AI Course

A practical, local-first course covering Retrieval-Augmented Generation, AI Agents, Evaluation, and Deployment & Monitoring through **15 interactive Jupyter notebooks**.

The whole course runs on a laptop, no GPU. Every notebook ships with a deterministic mock LLM so it works without API keys; set `ANTHROPIC_API_KEY` or `OPENAI_API_KEY` to get real responses.

## Course Map

### Module 1 — Building Retrieval Agents
1. `01_document_parsing_and_chunking.ipynb` — load text/Markdown/PDF; fixed, recursive, sentence-window, and Markdown-aware chunkers
2. `02_vector_search_for_retrieval.ipynb` — local embeddings, ChromaDB, hybrid dense+BM25 search, MMR re-ranking, Recall@k benchmark
3. `03_building_and_logging_retrieval_agents.ipynb` — RAG pipeline with citations, full MLflow tracking, low-confidence guard

### Module 2 — Building Single-Agent Applications
4. `04_foundations_of_agents.ipynb` — perceive→think→act→observe loop, ReAct agent in 60 lines, failure modes
5. `05_building_single_agents.ipynb` — typed `ToolRegistry`, `Agent` class with loop guards, Pydantic structured output, memory
6. `06_reproducible_agents.ipynb` — `AgentConfig` with content hashing, deterministic seeding, injectable clock, replayable traces
7. `07_production_ready_agents.ipynb` — retries with backoff, token-bucket rate limiter, content-addressed cache, cost accounting, guardrails

### Module 3 — Agent Evaluation
8. `08_ai_agent_evaluation_fundamentals.ipynb` — test set design, exact match / contains / token F1 / ROUGE-1, Recall@k / MRR / nDCG
9. `09_built_in_and_guideline_judges.ipynb` — relevance, faithfulness, completeness, safety, correctness judges, guideline checklists
10. `10_custom_judges_and_human_feedback.ipynb` — hybrid heuristic+LLM judge, JSONL feedback store, Cohen's kappa, calibration

### Module 4 — Deployment and Monitoring
11. `11_model_deployment_fundamentals.ipynb` — `ModelBundle` registry, shadow / canary / A-B routers
12. `12_batch_deployment.ipynb` — idempotent + checkpointed + parallel batch pipeline with summary JSON
13. `13_real_time_deployment.ipynb` — FastAPI service with probes, SSE streaming, middleware, timeouts, load test
14. `14_ai_system_monitoring.ipynb` — golden signals, structured logging, PSI drift, online quality monitor, alert engine
15. `15_llmops_concepts.ipynb` — prompt registry, eval-gated promotion, emergency rollback, cost ledger, incident playbook

## Setup

### 1. Virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

Everything is pure-Python or CPU-friendly. The biggest single download is `sentence-transformers`' default model (`all-MiniLM-L6-v2`, ~80 MB), fetched once into `~/.cache/huggingface` when notebook 2 first runs.

### 3. (Optional) Real LLM responses

Without keys: every notebook runs against a deterministic `MockLLM` baked into `utils/llm.py`. The plumbing works end-to-end; output text is plausible-looking but generic.

With a key: set one of the following before launching Jupyter, and `utils/llm.py` autodetects:

```bash
export ANTHROPIC_API_KEY=...
export OPENAI_API_KEY=...
```

### 4. Launch

```bash
jupyter lab
```

Open notebooks in order (01 → 15). Each is self-contained — you can skip directly to a specific topic.

## Project Layout

```
gen_ai_course/
├── README.md
├── requirements.txt
├── notebooks/
│   ├── 01_document_parsing_and_chunking.ipynb
│   ├── 02_vector_search_for_retrieval.ipynb
│   ├── 03_building_and_logging_retrieval_agents.ipynb
│   ├── 04_foundations_of_agents.ipynb
│   ├── 05_building_single_agents.ipynb
│   ├── 06_reproducible_agents.ipynb
│   ├── 07_production_ready_agents.ipynb
│   ├── 08_ai_agent_evaluation_fundamentals.ipynb
│   ├── 09_built_in_and_guideline_judges.ipynb
│   ├── 10_custom_judges_and_human_feedback.ipynb
│   ├── 11_model_deployment_fundamentals.ipynb
│   ├── 12_batch_deployment.ipynb
│   ├── 13_real_time_deployment.ipynb
│   ├── 14_ai_system_monitoring.ipynb
│   └── 15_llmops_concepts.ipynb
├── utils/
│   ├── __init__.py
│   ├── llm.py            # Unified LLM client (real or deterministic mock)
│   └── sample_data.py    # Generates the sample corpus on first run
└── data/                 # Created at runtime; safe to delete
```

## Inspecting MLflow Runs (notebook 3)

After notebook 3 you have an experiment on disk:

```bash
mlflow ui --backend-store-uri ./data/mlruns
```

then visit http://127.0.0.1:5000 to compare runs side by side.

## Hardware

Pure CPU. Total footprint after running every notebook is ~500 MB including the sentence-transformer model cache.

## Verified

Every code cell of every notebook executes without errors or warnings under a fresh Python 3.12 interpreter — see `TEST_REPORT.md` (or rerun yourself).

## How to Use This Course

Each notebook follows the same shape:

1. **Learning objectives** — what you can do after.
2. **Concepts** — terse theory.
3. **Hands-on code** — runnable cells, no hidden state.
4. **Exercises** — short prompts to extend the code.
5. **Summary** — what comes next.

Run cells top to bottom. A fresh-kernel `Restart & Run All` should always work.

Happy building.
