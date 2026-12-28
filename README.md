# my_crew

A small CrewAI project: a low-token research and chat assistant that answers a topic in a concise, plain-language summary.

The crew has one agent (`research_assistant`) and one task (`answer_topic_task`). Both are defined in YAML under `src/my_crew/config/`.

## Project layout

```
my_crew/
├── pyproject.toml            # dependencies and entry points
├── uv.lock                   # pinned dependency versions (commit this)
├── .env.example              # template for local configuration
├── knowledge/                # sample knowledge file (not used by the crew yet)
├── src/my_crew/
│   ├── main.py               # entry point: run()
│   ├── crew.py               # MyCrew: agent, task and crew definitions
│   ├── __init__.py           # loads .env and starts optional telemetry
│   ├── config/               # agents.yaml and tasks.yaml
│   └── tools/                # custom tools (custom_tool.py)
└── tests/                    # unit tests
```

## Prerequisites

- Python 3.10 to 3.13
- [uv](https://docs.astral.sh/uv/) for dependency management

## Setup

```powershell
uv sync --locked
Copy-Item .env.example .env
```

Edit `.env` and set `MODEL` and the matching API key, for example:

```
MODEL=gemini/gemini-3.5-flash-lite
GEMINI_API_KEY=<your key>
```

`.env` is git-ignored. Never commit real keys.

## Run

```powershell
uv run run_crew
```

The final answer is printed to the console. The topic is set in `src/my_crew/main.py`.

## Tests

```powershell
uv run python -m unittest discover -s tests -v
```

## Configuration

- **Model and provider:** set `MODEL` in `.env`. The prefix selects the provider (`gemini/`, `openai/`, `anthropic/`, `ollama/`).
- **Telemetry (optional):** set the `OTEL_*` variables in `.env` to send traces to an OpenTelemetry endpoint. Without them, nothing is exported.
- **Agent and task:** edit `src/my_crew/config/agents.yaml` and `tasks.yaml`.
- **Wiring:** edit `src/my_crew/crew.py` to add tools, change LLM settings, or add agents and tasks.

## Resources

- [CrewAI documentation](https://docs.crewai.com)
- [CrewAI GitHub](https://github.com/crewAIInc/crewAI)
