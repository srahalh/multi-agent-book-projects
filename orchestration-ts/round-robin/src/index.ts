// index.ts — Entry point
//
// Round-robin orchestration: poet writes a haiku, critic reviews it,
// they go back and forth until the critic says "APPROVED" or max turns reached.
//
// This manually implements the round-robin pattern to match the Python example.
// Mastra agents use .generate() for single responses and .stream() for streaming.

import { poet, critic } from "./agents.js";

const MAX_TURNS = 8;

async function main() {
  const task = "Write a haiku about cherry blossoms in spring";
  console.log(`Task: ${task}`);
  console.log("Poet and Critic collaboration:\n");

  // Track the conversation history
  let lastMessage = task;
  const agents = [poet, critic];

  for (let turn = 0; turn < MAX_TURNS; turn++) {
    const currentAgent = agents[turn % agents.length];
    const response = await currentAgent.generate(lastMessage);
    const text = response.text;

    console.log(`========`);
    console.log(`${currentAgent.name}: ${text}\n`);

    // Stop if the critic approves
    if (text.includes("APPROVED")) {
      console.log("Haiku approved! Collaboration complete.");
      break;
    }

    lastMessage = text;
  }
}

main().catch(console.error);
