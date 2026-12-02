# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, 29 Sep 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context, context rot and the attention budget; covers just-in-time retrieval, compaction, note-taking and sub-agents. Use for: anything on what an agent keeps in context and what it saves outside it. Primary source for lesson O3.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How the window grows turn by turn, what counts toward it (system prompt, messages, tool results, tool definitions), context rot, compaction and context editing. Use for: exact facts about the window.
- [Docs: "Token counting" (Claude Platform Docs)](https://platform.claude.com/docs/build-with-claude/token-counting)
  Counting the tokens of a request before sending it. Use for: cost and budget checks.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Retrieval over long documents: chunks, embeddings, BM25 keyword search, adding context to each chunk, reported failure-rate drops. Use for: finding the right page in a long manual.
- [Paper: "Lost in the Middle: How Language Models Use Long Contexts" (Liu et al., TACL 2024)](https://aclanthology.org/2024.tacl-1.9/)
  Models use facts at the start and end of a long input better than facts in the middle. Use for: why a bigger window is not a free fix.

## Wisdom (Communities)

- [r/ClaudeAI, described on The Hive Index](https://thehiveindex.com/communities/r-claudeai/)
  Large, unofficial, unmoderated-by-the-vendor community of people building with Claude. Use for: asking how others handle memory and long context. Quality varies; check claims against the docs above.

## Gaps

- No source yet for a student-project-scale agent with a small budget; look for cost-focused case studies.
