# main.py — Entry point
#
# This file runs individual agent tests.
# It imports agents and the orchestrator from their respective modules.
#
# In Python, "if __name__ == '__main__'" ensures the code only runs
# when you execute this file directly (python3 main.py),
# not when another module imports it.

import asyncio
from agents import poet, critic
from orchestrator import orchestrator


async def test_poet():
    """Test the poet agent individually."""
    response = await poet.run("Write a haiku about cherry blossoms in spring")
    print(f"Poet says: {response}")


async def test_critic():
    """Test the critic agent individually."""
    haiku = (
        "Cherry blossoms fall\n"
        "Petals dancing in spring breeze\n"
        "Nature's gentle song"
    )
    response = await critic.run(f"Please critique this haiku: {haiku}")
    print(f"Critic says: {response}")


if __name__ == "__main__":
    asyncio.run(test_poet())
    asyncio.run(test_critic())
