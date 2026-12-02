# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, just-in-time retrieval, compaction, structured notes and sub-agents. Use for: anything on what an agent keeps in context and how it manages it.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How a file-based agent memory works; the program runs the operations; security duties. Use for: designing notes saved between sessions.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic)](https://www.anthropic.com/news/context-management)
  Context editing and the memory tool, with the company's own test results. Use for: how to clear old tool results and save notes.
- [Paper: "Lost in the Middle: How Language Models Use Long Contexts" (Liu et al., TACL 2024)](https://aclanthology.org/2024.tacl-1.9/)
  Shows that recall depends on where relevant text sits in a long input (tested on 2023 models). Use for: why a longer context is not always better.

## Wisdom (Communities)

- [Hacker News discussion of the Anthropic context engineering post](https://news.ycombinator.com/item?id=45418251)
  Practitioners debate context trade-offs. Use for: seeing real objections and war stories.
- Local: your instructor or teaching assistant
  Use for: university rules on storing student data, before the design review.

## Gaps

- A beginner-friendly source on chunking and search quality for manuals; find one before the retrieval lesson.
