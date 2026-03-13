# orchestrator.py — Multi-agent orchestration
#
# The orchestrator coordinates communication between agents.
# RoundRobinOrchestrator alternates turns: poet -> critic -> poet -> critic...
#
# Termination defines when to stop:
#   - MaxMessageTermination: maximum message limit (prevents infinite loops)
#   - TextMentionTermination: stops when the critic says "APPROVED"
#   - The "|" operator means OR: stops when EITHER condition is met

import argparse
import asyncio

from picoagents.orchestration import RoundRobinOrchestrator
from picoagents.termination import MaxMessageTermination, TextMentionTermination
from agents import poet, critic

# Termination conditions combined with OR (|)
termination = MaxMessageTermination(max_messages=8) | TextMentionTermination(
    text="APPROVED"
)

# The orchestrator receives agents in the order they participate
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
