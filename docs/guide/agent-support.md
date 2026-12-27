# Agent support

Keep shared rules for starting work, editing code, and verifying changes in
[AGENTS.md](../../AGENTS.md). Codex and Cursor read it directly. For other tools, supply that file
explicitly if necessary and ask the agent to summarize the rules before editing.

Claude Code imports the root policy, and Gemini's entry file directs contributors to it. Keep these
files focused on their integration. See [CLAUDE.md](../../CLAUDE.md), [GEMINI.md](../../GEMINI.md)
and the [agent integration details](development.md#agent-instructions).
