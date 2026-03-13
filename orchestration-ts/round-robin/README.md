# Round-Robin Orchestration (TypeScript / Mastra)

Same example as the Python version — a poet and critic collaborate to refine a haiku — but built with [Mastra](https://mastra.ai/) and the [Vercel AI SDK](https://sdk.vercel.ai/).

## How it works

```
poet → critic → poet → critic → ... → APPROVED (or max turns)
```

1. The **poet** agent writes a haiku based on a given topic
2. The **critic** agent reviews it and gives actionable feedback
3. The poet revises based on feedback
4. This repeats until the critic responds with `APPROVED` or 8 turns are reached

## Project structure

```
round-robin/
├── src/
│   ├── config.ts     # LLM client setup (LM Studio endpoint)
│   ├── agents.ts     # Agent definitions (poet, critic)
│   └── index.ts      # Round-robin orchestration loop
├── package.json
└── tsconfig.json
```

## Usage

```bash
npm install        # first time only
npm start          # run the orchestration
```

## Configuration

Edit `src/config.ts` to change the model or endpoint:

```typescript
export const lmstudio = createOpenAI({
  baseURL: "http://localhost:1234/v1",  // LM Studio default endpoint
  apiKey: "lm-studio",
});

export const model = lmstudio("qwen3.5-2b");  // model loaded in LM Studio
```
