# DevMode Onboarding Guide

Welcome to DevMode! This quick-start guide is designed to help developer teams and their AI pair programmers integrate DevMode in their daily workflows.

---

## 🚀 Quick-Start Checklist

Follow these three steps to activate DevMode on a new or existing repository:

- [ ] **Step 1: Install DevMode** — Clone this repository or copy it into your workspace under a `.devmode` subdirectory.
- [ ] **Step 2: Link Bootstrap Files** — Create symbolic links for the configurations corresponding to the IDE harnesses your team uses (e.g., Claude Code, Gemini CLI, Cursor, or Codex).
- [ ] **Step 3: Test Integration** — Run a simple diagnostic task to verify the agent respects the four iron laws.

---

## 💻 Daily Workflow Patterns

Under DevMode, software engineering follows a highly structured three-phase pipeline:

```
+------------------+     +------------------+     +------------------+
| 1. BRAINSTORMING | --> |    2. PLANNING   | --> |   3. MUTATION    |
| - Propose options|     | - No placeholders|     | - TDD Test-first |
| - Spec self-check|     | - Check paths    |     | - Verify logs    |
| - Save Spec      |     | - Save Plan      |     | - Commit & Handoff|
+------------------+     +------------------+     +------------------+
```

### Phase 1: Brainstorming & Spec Gating
1.  **Trigger**: You ask the agent to add a feature or refactor code.
2.  **Process**: The agent invokes `devmode:brainstorming` to explore context (search-first), propose 2-3 approaches with trade-offs, and draft a specification.
3.  **Handoff**: The agent writes the spec to `docs/devmode/specs/`, conducts a self-review, and commits it. You review and approve the spec.

### Phase 2: Bite-Sized Planning
1.  **Trigger**: You approve the specification.
2.  **Process**: The agent invokes `devmode:writing-plans` to break the spec down into micro-tasks (2-5 minutes each) with exact file paths, explicit test commands, and no placeholders.
3.  **Handoff**: The agent writes the plan to `docs/devmode/plans/` and asks you to select either **Subagent-Driven** or **Inline Execution**.

### Phase 3: High-Discipline Mutation
1.  **Trigger**: You approve the execution plan.
2.  **Process**: The agent creates an isolated git worktree via `devmode:using-git-worktrees` and implements the tasks.
3.  **Rule**: The agent MUST use `devmode:test-driven-development` (TDD) for every code change, writing the failing test first, running it to verify it fails, writing the minimal code, and verifying it passes.
4.  **Verification**: The agent verifies the full test suite and runs linter/build scripts via `devmode:verification-before-completion` before requesting a code review or committing.

---

## 🚨 Troubleshooting & Loop Recovery

If your agent violates a discipline rule or enters an infinite loop, use these recovery commands:

*   **Lying about testing**: If the agent claims tests pass but provides no command output, ask:
    > *"Provide the exact shell execution output showing all tests passing. Remember the fourth iron law: no completion claims without fresh verification evidence."*
*   **Context/Token Bloat**: If the agent is reading file after file and exhausting its context window, run:
    > *"Pause. You are violating the second iron law. Trigger devmode:token-budget immediately, justify your next search query, and use grep instead of reading entire files."*
*   **Stuck on a failing fix**: If the agent has tried 3 different quick patches and tests are still failing, run:
    > *"Stop trying to patch. You have attempted 3+ fixes which is an architectural warning sign. Drop into devmode:systematic-debugging, trace the root cause, and let's discuss if the current pattern is fundamentally flawed."*
