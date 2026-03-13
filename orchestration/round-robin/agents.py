# agents.py — Definición de agentes
#
# Cada agente tiene un rol específico definido por:
#   - name: identificador único del agente
#   - description: qué hace (usado por el orquestador para decidir a quién asignar tareas)
#   - instructions: el "system prompt" que guía el comportamiento del agente
#   - model_client: la conexión al LLM (importada desde config.py)

from picoagents import Agent
from config import llm_client

# Agente poeta — genera haikus
poet = Agent(
    name="poet",
    description="A haiku poet that responds to user input with haiku poems.",
    instructions="You are a haiku poet. Respond to the user's input with a haiku poem.",
    model_client=llm_client,
)

# Agente crítico — evalúa y da feedback sobre haikus
# Cuando dice "APPROVED", el orquestador sabe que debe detenerse
critic = Agent(
    name="critic",
    description="Poetry critic who provides constructive feedback on haikus.",
    instructions="You are a haiku critic. "
    "When you see a haiku, provide 2-3 specific, actionable "
    "suggestions for improvement. Be constructive and brief. "
    "If satisfied with the haiku, respond with 'APPROVED'",
    model_client=llm_client,
)
