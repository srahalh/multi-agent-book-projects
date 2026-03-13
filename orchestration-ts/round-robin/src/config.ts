// config.ts — LLM client configuration
//
// Centralizes the connection to the language model.
// Uses OpenAI-compatible provider which works with LM Studio, Ollama, etc.

import { createOpenAI } from "@ai-sdk/openai";

// Create an OpenAI-compatible provider pointing to LM Studio
// Change base_url and model if you switch providers
export const lmstudio = createOpenAI({
  baseURL: "http://localhost:1234/v1",
  apiKey: "lm-studio", // LM Studio doesn't require a real API key
});

// The model ID must match what's loaded in LM Studio
export const model = lmstudio("qwen3.5-2b");
