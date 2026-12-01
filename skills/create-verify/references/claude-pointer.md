# Claude Code pointer

Claude Code reads project skills only from `.claude/skills/`. Write this as `.claude/skills/verify-<app>/SKILL.md`, with the name and description copied exactly from the real skill:

```markdown
---
name: verify-<app>
description: <the same description as .agents/skills/verify-<app>/SKILL.md>
---

This skill lives in `.agents/skills/verify-<app>/`. Read `.agents/skills/verify-<app>/SKILL.md` from the repository root and follow it, resolving its paths from that folder.
```

When the real skill's description changes, change this copy in the same commit.
