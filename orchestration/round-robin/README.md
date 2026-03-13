# Round-Robin Orchestration

A poet and critic collaborate to refine a haiku. The orchestrator alternates turns between them until the critic approves the poem or the message limit is reached.

## How it works

```
poet → critic → poet → critic → ... → APPROVED (or max messages)
```

1. The **poet** agent writes a haiku based on a given topic
2. The **critic** agent reviews it and gives actionable feedback
3. The poet revises based on feedback
4. This repeats until the critic responds with `APPROVED` or 8 messages are exchanged

## Project structure

```
round-robin/
├── config.py         # LLM client setup (LM Studio endpoint)
├── agents.py         # Agent definitions (poet, critic)
├── orchestrator.py   # Round-robin orchestrator + termination conditions
└── main.py           # Test individual agents
```

## Usage

**Run the orchestrator (CLI):**
```bash
python3 orchestrator.py
```

**Run with Web UI:**
```bash
pip install uvicorn fastapi websockets  # first time only
python3 orchestrator.py --web
```

**Test agents individually:**
```bash
python3 main.py
```

## Configuration

Edit `config.py` to change the model or endpoint:

```python
llm_client = OpenAIChatCompletionClient(
    model="qwen3.5-2b",              # model loaded in LM Studio
    base_url="http://localhost:1234/v1",  # LM Studio default endpoint
    api_key="lm-studio",
)
```
