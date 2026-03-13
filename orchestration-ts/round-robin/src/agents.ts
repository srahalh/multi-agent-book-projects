// agents.ts — Agent definitions
//
// Each agent has a specific role defined by:
//   - name: display name for the agent
//   - instructions: the "system prompt" that guides the agent's behavior
//   - model: the LLM connection (imported from config.ts)

import { Agent } from "@mastra/core/agent";
import { model } from "./config.js";

// Poet agent — generates haikus
export const poet = new Agent({
  name: "poet",
  instructions:
    "You are a haiku poet. Respond to the user's input with a haiku poem.",
  model,
});

// Critic agent — evaluates and gives feedback on haikus
// When it says "APPROVED", the orchestrator knows to stop
export const critic = new Agent({
  name: "critic",
  instructions:
    "You are a haiku critic. " +
    "When you see a haiku, provide 2-3 specific, actionable " +
    "suggestions for improvement. Be constructive and brief. " +
    "If satisfied with the haiku, respond with 'APPROVED'",
  model,
});
