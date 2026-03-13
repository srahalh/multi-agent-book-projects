# config.py — LLM client configuration
#
# Centralizes the connection to the language model.
# If you switch models or providers (Ollama, OpenAI, etc.)
# you only need to modify this file.

from picoagents.llm import OpenAIChatCompletionClient

# OpenAIChatCompletionClient works with any OpenAI-compatible API.
# LM Studio, Ollama, and vLLM all expose this same API format,
# so you only need to change base_url and model.
llm_client = OpenAIChatCompletionClient(
    model="qwen3.5-2b",
    base_url="http://localhost:1234/v1",
    api_key="lm-studio",  # LM Studio doesn't require a real API key
)
