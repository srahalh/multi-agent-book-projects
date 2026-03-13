# config.py — Configuración del cliente LLM
#
# Este módulo centraliza la conexión al modelo de lenguaje.
# Al tenerlo separado, si cambias de modelo o de proveedor (Ollama, OpenAI, etc.)
# solo modificas este archivo y el resto del proyecto sigue funcionando.

from picoagents.llm import OpenAIChatCompletionClient

# OpenAIChatCompletionClient funciona con cualquier API compatible con OpenAI.
# LM Studio, Ollama y vLLM exponen este mismo formato de API,
# así que solo necesitas cambiar base_url y model.
llm_client = OpenAIChatCompletionClient(
    model="qwen3.5-2b",
    base_url="http://localhost:1234/v1",
    api_key="lm-studio",  # LM Studio no requiere API key real
)
