# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context, context rot, just-in-time retrieval, compaction, note-taking and sub-agents. Use for: anything about what goes into an agent's context and how to keep it small.
- [Docs: Memory tool (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Official description of a file-based memory the application stores and the model reads and writes through tool calls. Use for: how memory between sessions works in practice.
- [Article: "Managing context on the Claude Developer Platform" (Claude blog)](https://claude.com/blog/context-management)
  Context editing (clearing stale tool results) and the memory tool, with reported results. Use for: cost and long-run behaviour of agents.
- [Paper: "Seven Failure Points When Engineering a Retrieval Augmented Generation System"](https://arxiv.org/pdf/2401.05856)
  Peer-shared case-study paper on where retrieval systems fail. Use for: retrieval pitfalls in the manuals search.

## Wisdom (Communities)

- [r/LocalLLaMA](https://www.reddit.com/r/LocalLLaMA/)
  Active builders discussing context length, retrieval and memory in practice. Use for: asking how others chunk long manuals.
- Local: your senior design course staff and sponsor
  Use for: design-review critique of what the assistant stores per student.

## Gaps

- No source yet for token counting and per-token cost; needed for the budget lesson.
