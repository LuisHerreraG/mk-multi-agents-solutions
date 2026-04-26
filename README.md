# mk-multi-agents-solutions

A lightweight Python framework for building multi-agent workflows around reusable LLM wrappers and an XML-driven agent loop.

## What it includes

- A small `Llm` wrapper around the OpenAI-compatible client
- A library of preconfigured model/provider factories under `multi_agents_solution.llm_library`
- An `XmlAgent` that loops over structured XML-like tool calls
- Utility modules for control flow, formatting, and agent context handling
- A local TOML-based config layer for provider credentials and base URLs

## Project layout

```text
multi_agents_solution/
├── config_persistence/   # Shared TOML config loader
├── llm/                  # Base LLM client wrapper
├── llm_library/          # Preconfigured model/provider factories
├── xml_agent/            # XML-oriented agent loop and helpers
├── text_based_agent/     # Placeholder for text-first agent implementations
├── agents/               # Agent-related package namespace
├── clusters/             # Cluster-related package namespace
├── primitives/           # Shared primitives namespace
└── control_flow.py       # Flow control helpers
```

## Installation

```bash
uv sync
```

Or with pip:

```bash
pip install -e .
```

## Configuration

This project reads shared configuration from:

```text
~/.config/multi-agents-solutions/required.toml
```

Example configuration:

```toml
[auth]
openrouter_base_url = "https://openrouter.ai/api/v1"
openrouter_api_key = ""
chatgpt_plus_base_url = ""
nano_gpt_api_key = ""
```

A sample file is also included at `required.toml.example`.

Notes:

- `openrouter_*` values are used by the OpenRouter-backed model factories.
- `chatgpt_plus_base_url` is used by wrappers such as `Gpt5Standard` and `Gpt5Codex`.
- `nano_gpt_api_key` is used by wrappers that expose `nanogpt()` variants.
- `.env.example` is included only as an optional local reference; the library itself reads from the TOML config layer above.

## Quick start

```python
from multi_agents_solution.llm_library import DeepSeekR1Qwen32B

llm = DeepSeekR1Qwen32B.openrouter()
reply = llm.inference([
    {"role": "user", "content": "Say hello in one sentence."}
])

print(reply)
```

## XML agent example

```python
from string import Template

from multi_agents_solution.llm_library import Qwen3at32b
from multi_agents_solution.xml_agent import XmlAgent


def echo_tool(params):
    return {"echo": params}


agent = XmlAgent(
    llm=Qwen3at32b.openrouter(),
    system_prompt=Template("You are a structured assistant."),
    tools={
        "echo": echo_tool,
    },
)

conversation = agent({"task": "Reply using available tools when needed."})
print(conversation)
```

## Development notes

- Python `3.9+`
- Dependencies are managed in `pyproject.toml`
- `uv.lock` is included for reproducible environments

## Publishing checklist

Before open-sourcing, make sure you keep these out of commits:

- `.env`
- `.venv/`
- `.idea/`
- `build/`
- `dist/`
- `*.egg-info/`

## License

MIT. See `LICENSE`.
