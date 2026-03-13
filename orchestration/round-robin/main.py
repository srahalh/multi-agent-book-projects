# main.py — Punto de entrada
#
# Este archivo solo se encarga de ejecutar las pruebas.
# Importa los agentes y el orquestador desde sus módulos respectivos.
#
# En Python, "if __name__ == '__main__'" asegura que el código
# solo se ejecute cuando corres este archivo directamente (python3 main.py),
# no cuando otro módulo lo importa.

import asyncio
from agents import poet, critic
from orchestrator import orchestrator


async def test_poet():
    """Prueba el agente poeta de forma individual."""
    response = await poet.run("Write a haiku about cherry blossoms in spring")
    print(f"Poet says: {response}")


async def test_critic():
    """Prueba el agente crítico de forma individual."""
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
