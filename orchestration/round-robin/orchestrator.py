# orchestrator.py — Orquestación multi-agente
#
# El orquestador coordina la comunicación entre agentes.
# RoundRobinOrchestrator alterna turnos: poeta → crítico → poeta → crítico...
#
# La terminación define cuándo parar:
#   - MaxMessageTermination: límite máximo de mensajes (evita loops infinitos)
#   - TextMentionTermination: para cuando el crítico dice "APPROVED"
#   - El operador "|" significa OR: se detiene cuando CUALQUIERA se cumple

import argparse
import asyncio

from picoagents.orchestration import RoundRobinOrchestrator
from picoagents.termination import MaxMessageTermination, TextMentionTermination
from agents import poet, critic

# Condiciones de terminación combinadas con OR (|)
termination = MaxMessageTermination(max_messages=8) | TextMentionTermination(
    text="APPROVED"
)

# El orquestador recibe la lista de agentes en el orden en que participan
orchestrator = RoundRobinOrchestrator(
    agents=[poet, critic],
    termination=termination,
    max_iterations=4,
)


async def main():
    task = "Write a haiku about cherry blossoms in spring"
    print(f"Task: {task}")
    print("Poet and Critic collaboration:\n")

    stream = orchestrator.run_stream(task)
    async for message in stream:
        print(f"========\n{message}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Round-robin orchestration example")
    parser.add_argument("--web", action="store_true", help="Launch Web UI instead of CLI")
    parser.add_argument("--port", type=int, default=8070, help="Port for Web UI (default: 8070)")
    args = parser.parse_args()

    if args.web:
        from picoagents.webui import serve

        serve(entities=[orchestrator], port=args.port, auto_open=True)
    else:
        asyncio.run(main())
