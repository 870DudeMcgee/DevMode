# Attribution

DevMode is built on top of [Superpowers](https://github.com/obra/superpowers) by [Jesse Vincent](https://blog.fsck.com) and the team at [Prime Radiant](https://primeradiant.com).

## What comes from Superpowers

The following 16 skills were originally created by Jesse Vincent and the Superpowers community, released under the MIT License. DevMode adapts them with mode gating, token budget awareness, and Dev-Flow coordination:

- `brainstorming` — Design exploration before implementation
- `writing-plans` — Detailed implementation planning
- `executing-plans` — Plan execution with checkpoints
- `subagent-driven-development` — Subagent orchestration with two-stage review
- `dispatching-parallel-agents` — Concurrent subagent workflows
- `test-driven-development` — RED-GREEN-REFACTOR cycle
- `systematic-debugging` — 4-phase root cause analysis
- `verification-before-completion` — Evidence before claims
- `requesting-code-review` — Review dispatch
- `receiving-code-review` — Review reception
- `using-git-worktrees` — Workspace isolation via worktrees
- `finishing-a-development-branch` — Merge/PR decision workflow
- `grill-with-docs` — Challenge plans against documentation
- `improve-codebase-architecture` — Architecture analysis and deepening
- `writing-skills` — Meta-skill for creating new skills

The bootstrap pattern (`using-superpowers` → `using-devmode`) is also inspired by Superpowers.

## What DevMode adds

DevMode contributes 4 original skills and the master bootstrap:

- `using-devmode` — Master router with mode gating, token budget, Dev-Flow detection, silent work mode
- `token-budget` — Token optimization as an enforced discipline with Iron Law and rationalization prevention
- `workspace-isolation` — Worker boundary safety for multi-agent coordination
- `worker-handoff` — Structured handoff protocol with evidence requirements

DevMode also adds three cross-cutting layers to all inherited skills:

1. **Mode gating** — Read-only vs implementation classification before any action
2. **Token budget** — Search-first, targeted-read discipline integrated into every skill
3. **Silent work mode** — No narration, speak only for results, failures, and blocking questions

## License

Both Superpowers and DevMode are released under the MIT License.

## Supporting Superpowers

If Superpowers has helped you, consider [sponsoring Jesse's open source work](https://github.com/sponsors/obra).
