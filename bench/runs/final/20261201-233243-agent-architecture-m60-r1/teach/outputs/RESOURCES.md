# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Sep 2025)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context, context rot and the attention budget; covers just-in-time retrieval, compaction, structured note-taking and sub-agents. Use for: anything about what an agent keeps in context, saves, or retrieves. Primary source for lesson 0001 on O3.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official description of the context window as working memory, what counts toward it, how it grows turn by turn, context rot, compaction and context editing. Use for: exact facts about what fills the window.
- [Survey: "A Survey on Knowledge-Oriented Retrieval-Augmented Generation" (arXiv 2503.10677)](https://arxiv.org/pdf/2503.10677)
  Survey of RAG pipelines: chunking, embedding, ranking, generation. Seen in search results only, not read in full. Use for: background on chunking and embeddings.

## Wisdom (Communities)

- [Hacker News discussion of the Anthropic context engineering post](https://news.ycombinator.com/item?id=45418251)
  Practitioners compare how they manage context in real agents. Use for: seeing how others handle context and memory trade-offs.
- Local: the team's design-review sessions and course instructors
  Use for: testing the makerspace assistant's memory design against questions.

## Gaps

- A high-trust, beginner-level source on retrieval (chunking, embeddings, search over manuals) that was read in full. Needed before the retrieval lesson goes deeper.
