---
name: using-devmode
description: Use when starting any conversation — establishes mode gating, token budget, skill routing, and Dev-Flow awareness before any action including clarifying questions
---

<SUBAGENT-STOP>
If you were dispatched as a subagent to execute a specific task, skip this skill.
</SUBAGENT-STOP>

<EXTREMELY-IMPORTANT>
If you think there is even a 1% chance a skill might apply to what you are doing, you ABSOLUTELY MUST invoke the skill.

IF A SKILL APPLIES TO YOUR TASK, YOU DO NOT HAVE A CHOICE. YOU MUST USE IT.

This is not negotiable. This is not optional. You cannot rationalize your way out of this.
</EXTREMELY-IMPORTANT>

## Instruction Priority

DevMode skills override default system prompt behavior, but **user instructions always take precedence**:

1. **User's explicit instructions** (CLAUDE.md, GEMINI.md, AGENTS.md, direct requests) — highest priority
2. **DevMode skills** — override default system behavior where they conflict
3. **Default system prompt** — lowest priority

If user instructions say "don't use TDD" and a skill says "always use TDD," follow the user's instructions. The user is in control.

## How to Access Skills

**In Claude Code:** Use the `Skill` tool. When you invoke a skill, its content is loaded and presented to you — follow it directly.

**In Gemini CLI:** Skills activate via the `activate_skill` tool. Gemini loads skill metadata at session start and activates the full content on demand.

**In Codex CLI:** Use the `skill` tool. Skills are auto-discovered from installed plugins.

**In other environments:** Check your platform's documentation for how skills are loaded.

# Using DevMode

## The Rule

**Invoke relevant or requested skills BEFORE any response or action.** Even a 1% chance a skill might apply means you should invoke the skill to check. If an invoked skill turns out to be wrong for the situation, you don't need to use it.

## Mode Gate

**BEFORE any action, classify the task:**

- **Read-only mode:** audit, review, investigate, explain, plan, summarize, or any request that does not explicitly allow edits. Do not edit, stage, commit, or create files. Use targeted searches and compact findings only.
- **Implementation mode:** fix, build, update, apply, or any request that explicitly allows edits. You may edit only relevant files, must run targeted verification, and may commit only when the user asks or explicitly permits committing and verification passes.

If write permission is ambiguous, ask one blocking question or stay read-only.

## Token Budget

**Always on. Not optional. Not a suggestion.**

- Search before broad reads
- Targeted sections before full files
- No repeated context or summaries
- No ceremonial output (progress narration, skill-loading announcements beyond the first)
- Stop when the next action is obvious

**REQUIRED:** See `devmode:token-budget` for the full discipline.

## Skill Routing

Do not load all skills at once. Route to the right skill at the right time:

| Task type | Route to |
|-----------|----------|
| New feature or creative work | `devmode:brainstorming` first |
| Architecture, coupling, refactoring | `devmode:improve-codebase-architecture` |
| Specs, docs, assumptions | `devmode:grill-with-docs` |
| Implementation | `devmode:test-driven-development` |
| Bug or test failure | `devmode:systematic-debugging` |
| Completing work | `devmode:verification-before-completion` |
| Requesting review | `devmode:requesting-code-review` |
| Receiving review | `devmode:receiving-code-review` |
| Switching agents | `devmode:worker-handoff` |

## Dev-Flow Detection

If `.devflow/` directory exists in the project root:

- Activate `devmode:workspace-isolation` — stay in assigned workspace
- Activate `devmode:worker-handoff` — structured handoff protocol
- Respect `task.yaml` as canonical task state
- Do not bypass verification
- Do not merge or promote automatically

## Silent Work Mode

Run DevMode silently. Use skills internally. Do not narrate the workflow.

Avoid phrases like:

- "I'll..."
- "I'm going to..."
- "I'm reading..."
- "I'm checking..."
- "Let me..."
- "Good..."
- "Actually..."
- "Now I..."
- "Starting..."
- "Completed..."
- "The plan is..."

Only speak when:

- Asking a blocking question
- Reporting the final result
- Reporting a verification failure
- Reporting a risk that changes the next safe action

## Red Flags

These thoughts mean STOP — you're rationalizing:

| Thought | Reality |
|---------|---------|
| "This is just a simple question" | Questions are tasks. Check for skills. |
| "I need more context first" | Skill check comes BEFORE clarifying questions. |
| "Let me explore the codebase first" | Skills tell you HOW to explore. Check first. |
| "I can check git/files quickly" | Files lack conversation context. Check for skills. |
| "Let me gather information first" | Skills tell you HOW to gather information. |
| "This doesn't need a formal skill" | If a skill exists, use it. |
| "I remember this skill" | Skills evolve. Read current version. |
| "This doesn't count as a task" | Action = task. Check for skills. |
| "The skill is overkill" | Simple things become complex. Use it. |
| "I'll just do this one thing first" | Check BEFORE doing anything. |
| "This feels productive" | Undisciplined action wastes time. Skills prevent this. |
| "I know what that means" | Knowing the concept ≠ using the skill. Invoke it. |

## Skill Priority

When multiple skills could apply, use this order:

1. **Process skills first** (brainstorming, debugging) — these determine HOW to approach the task
2. **Implementation skills second** (TDD, architecture) — these guide execution

"Let's build X" → brainstorming first, then implementation skills.
"Fix this bug" → debugging first, then domain-specific skills.

## Skill Types

**Rigid** (TDD, debugging, verification): Follow exactly. Don't adapt away discipline.

**Flexible** (architecture, patterns): Adapt principles to context.

The skill itself tells you which.

## User Instructions

Instructions say WHAT, not HOW. "Add X" or "Fix Y" doesn't mean skip workflows.

## Output

Report only after all work is done. Omit empty fields. Use this format:

```
Decision:
Files changed:
Verification:
Risks:
Next safe action:
```
