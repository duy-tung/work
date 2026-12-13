# Releasing a skill set

Treat a skill set other people install like software.

- **A page per skill, for people.** What it does: its one-sentence job and the one constraint that makes it behave differently from the obvious default. When to reach for it: typed by a person or reached by the agent, and the boundary with its nearest sibling. Common questions: only questions people actually ask. It's working if: signals a user can check without opening SKILL.md. Where it fits: its neighbours and the router.
- **A changelog line and a version bump for every change.** Keep the package version, plugin version and matching marketplace entry in sync. Check all three before tagging.
- **One source, many builds.** One tree of skills; every harness's manifest points at it. CI checks that each manifest lists every skill and nothing else, that invocation flags agree across harnesses, and that every link resolves.
- **Renames leave a trail.** A renamed or removed skill gets a changelog entry naming its replacement.
