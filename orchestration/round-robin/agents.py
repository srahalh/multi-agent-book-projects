# agents.py — Agent definitions
#
# Each agent has a specific role defined by:
#   - name: unique identifier for the agent
#   - description: what it does (used by the orchestrator to assign tasks)
#   - instructions: the "system prompt" that guides the agent's behavior
#   - model_client: the LLM connection (imported from config.py)

from picoagents import Agent
from config import llm_client

# Poet agent — generates haikus
poet = Agent(
    name="poet",
    description="A haiku poet that responds to user input with haiku poems.",
    instructions="You are a haiku poet. Respond to the user's input with a haiku poem.",
    model_client=llm_client,
)

# Critic agent — evaluates and gives feedback on haikus
# When it says "APPROVED", the orchestrator knows to stop
critic = Agent(
    name="critic",
    description="Poetry critic who provides constructive feedback on haikus.",
    instructions="You are a haiku critic. "
    "When you see a haiku, provide 2-3 specific, actionable "
    "suggestions for improvement. Be constructive and brief. "
    "If satisfied with the haiku, respond with 'APPROVED'",
    model_client=llm_client,
)
