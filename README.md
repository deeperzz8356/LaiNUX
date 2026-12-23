# LaiNUX

An experimental LangGraph-based agent workflow with a FastAPI service and a modular tool runtime.

The project explores planning, tool execution, reflection, and persistent task state. Interactive, one-shot, and autonomous modes are defined in the source. Runtime behavior and effectiveness have not been independently benchmarked.

## Table of Contents

- [Why LaiNUX](#why-lainux)
- [Key Capabilities](#key-capabilities)
- [Architecture](#architecture)
- [Project Layout](#project-layout)
- [Quick Start (Local)](#quick-start-local)
- [Quick Start (Docker)](#quick-start-docker)
- [Configuration](#configuration)
- [Run Modes](#run-modes)
- [Dashboard and API](#dashboard-and-api)
- [Tools and Automation](#tools-and-automation)
- [Testing](#testing)
- [Troubleshooting](#troubleshooting)
- [Security Notes](#security-notes)
- [Roadmap](#roadmap)
- [Contributing](#contributing)

## Why LaiNUX

LaiNUX is designed as an autonomous execution platform with strong separation of responsibilities:

- Researches before acting when context is missing.
- Plans step-by-step actions with structured state.
- Executes through a controlled tool layer.
- Reflects on outcomes and learns into persistent memory.
- Evolves capabilities by proposing and reviewing new code.
- Streams live state to a dashboard and API clients.

## Key Capabilities

- Multi-node graph orchestration for agent workflows.
- Persistent memory (`agent_memory.db`) for tasks, history, and wisdom.
- Real-time dashboard with WebSocket state streaming.
- Smart file organization in `os_root/` with watcher support.
- Optional ML-assisted file classification and retraining pipeline.
- Docker-first deployment path for multi-service runs.

## Architecture

Runtime flow:

```mermaid
flowchart TD
    U[User Goal or Autonomous Goal] --> R[Researcher]
    R --> M[ML Expert]
    M --> P[Planner]
    P --> E[Executor]
    E --> D[Debugger]
    D --> V[Evolver]
    V --> C[Coder]
    C --> K[Critic]
    K -->|Rejected| V
    K -->|Approved or Max Retries| S[Summarizer]
    S --> O[Final Result + Memory Update]
```

Detailed architecture walkthrough: `docs/ARCHITECTURE_WALKTHROUGH.md`.

## Project Layout

```text
LaiNUX/
|-- agentic_os/
|   |-- main.py                  # Runtime entrypoint
|   |-- agent_graph.py           # Graph topology and routing
|   |-- llm_factory.py           # Mistral model creation
|   |-- memory/                  # SQLite memory layer
|   |-- service/                 # FastAPI dashboard + websocket
|   |-- tools/                   # File/system/network/docker/test tools
|   |-- agents/                  # Dedicated background agent processes
|
|-- config/
|   |-- Dockerfile
|   |-- docker-compose.yml
|
|-- docs/
|   |-- ARCHITECTURE_WALKTHROUGH.md
|
|-- scripts/
|   |-- organize_workspace.py    # Auto-organize workspace layout
|
|-- tests/
|   |-- run_all.py               # Baseline smoke tests
|
|-- os_root/                     # Mimicked OS root for smart segregation
|-- agentic_os/.env.example      # Template copied to root .env
|-- requirements.txt             # Top-level dependency entrypoint
```

## Quick Start (Local)

### 1. Prerequisites

- Python 3.10 recommended.
- Git.
- Optional: Docker Desktop for containerized run.

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment

PowerShell:

```powershell
Copy-Item agentic_os/.env.example .env
```

Bash:

```bash
cp agentic_os/.env.example .env
```

Then set your API key in `.env`:

```env
MISTRAL_API_KEY=your_mistral_api_key_here
```

The commands below have not been independently tested in this documentation update. Run only in an isolated environment: the project includes file, shell, and code-generation tools.

### 4. Smoke-check startup

```bash
python -m agentic_os.main --non-interactive
```

### 5. Start interactive mode

```bash
python -m agentic_os.main
```

## Quick Start (Docker)

From repository root:

```bash
docker compose -f config/docker-compose.yml up --build
```

Services exposed by default:

- `http://localhost:8000` (brain/dashboard)
- `http://localhost:8080` (standalone dashboard service)

Stop stack:

```bash
docker compose -f config/docker-compose.yml down
```

## Configuration

Environment variables used by runtime:

| Variable | Required | Default | Description |
|---|---|---|---|
| `MISTRAL_API_KEY` | Yes | - | API key for LLM access |
| `LLM_MODEL` | No | `codestral-latest` | Main reasoning model |
| `FAST_LLM_MODEL` | No | `open-mistral-7b` | Fast execution model |
| `LAINUX_OS_ROOT` | No | `os_root` | OS mimic root directory |
| `LAINUX_KNOWLEDGE_BASE` | No | `knowledge_base` | Research knowledge storage path |

The template is located at `agentic_os/.env.example`; copy it to the project root as `.env` for the main entry point.

## Run Modes

### Interactive mode

```bash
python -m agentic_os.main
```

### One-shot goal mode

```bash
python -m agentic_os.main --goal "Summarize Python file operations best practices"
```

### Autonomous mode

```bash
python -m agentic_os.main --auto --auto-hours 1
```

### Non-interactive bootstrap mode

```bash
python -m agentic_os.main --non-interactive
```

## Dashboard and API

Main API service is implemented in `agentic_os/service/api.py`.

### Endpoints

- `GET /` -> serves dashboard UI.
- `POST /api/run_task` -> enqueue and execute a goal.
- `WS /ws` -> real-time state updates.

### Example API call

```bash
curl -X POST http://127.0.0.1:8000/api/run_task \
  -H "Content-Type: application/json" \
  -d '{"goal":"Create a summary of all files in os_root/Documents"}'
```

## Tools and Automation

LaiNUX includes modules for:

- File operations and secure deletion.
- Shell/system/network introspection.
- Docker sandbox execution.
- Vision and UI automation utilities.
- Test execution hooks.
- Smart file segregation under `os_root/`.

Workspace organization helper:

```bash
python scripts/organize_workspace.py --dry-run
python scripts/organize_workspace.py
```

## Testing

Run baseline tests:

```bash
python tests/run_all.py
```

If you extend tools or graph nodes, add test cases under `tests/` and rerun the suite.

## Troubleshooting

### `MISTRAL_API_KEY is missing`

- Ensure `.env` exists at repository root.
- Confirm key is set and not placeholder text.

### Dashboard port conflict

- API auto-increments from port 8000 if busy.
- Check terminal logs for the selected port.

### Missing optional ML/RAG behavior

- Install full requirements again.
- Verify heavy packages are installed in the same Python environment.

### Docker build issues

- Run from repo root with `-f config/docker-compose.yml`.
- Rebuild with `--build --no-cache` if dependency layers are stale.

## Security Notes

- Never commit real `.env` files.
- Use `.env.example` templates for safe sharing.
- Generated code paths are powerful; review and test before promoting changes.
- Do not grant LaiNUX unrestricted access to sensitive directories in production use.

## Roadmap

- Stronger schema validation for planner/executor JSON outputs.
- Safer approval policy for auto-generated tool code.
- Expanded test coverage for graph transitions and tool failure modes.
- Better multi-agent coordination queues across dedicated services.

## Contributing

Contributions are welcome. Recommended workflow:

1. Create a feature branch.
2. Keep changes scoped and test-backed.
3. Run `python tests/run_all.py`.
4. Open a pull request with architecture and behavior notes.

---

LaiNUX is an experimental Agentic OS platform intended for research, rapid prototyping, and advanced automation workflows.
