# DevMode System Architecture

This document describes the technical relationship between DevMode harnesses, bootstrap configs, hooks, and skills.

---

## 1. System Map

DevMode operates as a modular middleware layer between the host AI coding harness and the local filesystem workspace.

```
+-----------------------------------------------------------------------+
|                       DEVELOPER WORKSPACE (IDE)                       |
|   (Gemini CLI / Claude Code / Cursor / Codex / OpenCode / VSCode)     |
+-----------------------------------------------------------------------+
                                   |
                                   v  Loads Config Hook
+-----------------------------------------------------------------------+
|                     MULTI-HARNESS CONFIG LAYERS                       |
|   - gemini-extension.json          - .claude-plugin/plugin.json       |
|   - .codex-plugin/plugin.json      - .cursor-plugin/plugin.json       |
+-----------------------------------------------------------------------+
                                   |
                                   v  Executes Bootstrap
+-----------------------------------------------------------------------+
|                    BOOTSTRAP ENTRYPOINT (GEMINI.md)                   |
|   Enforces the initial mode classification gate and loads:             |
|   @./skills/using-devmode/SKILL.md                                    |
+-----------------------------------------------------------------------+
                                   |
                                   v  Routes to Specialized Skills
+-----------------------------------------------------------------------+
|                            DEVMODE SKILLS                             |
|                                                                       |
|   [INVESTIGATION MODE]                      [MUTATION MODE]           |
|   - token-budget                            - test-driven-dev         |
|   - workspace-isolation                     - systematic-debugging    |
|   - brainstorming                           - verification-before-... |
|                                                                       |
+-----------------------------------------------------------------------+
                                   |
                                   v  Saves Artifacts
+-----------------------------------------------------------------------+
|                           LOCAL WORKSPACE                             |
|   - docs/devmode/specs/          - docs/devmode/plans/                |
|   - docs/devmode/adrs/           - .git/worktrees/                    |
+-----------------------------------------------------------------------+
```

---

## 2. Config & Bootstrap Entrypoints

Every IDE or CLI harness has a custom bootstrap loading mechanism. DevMode provides dedicated configurations for each, all converging on the master skill `using-devmode`:

*   **`GEMINI.md` / `CLAUDE.md`**: These files are placed at the root of the workspace. Harnesses that support local markdown context injection automatically load these files as the initial system prompt addition. They contain a single link: `@./skills/using-devmode/SKILL.md`, immediately routing the agent to the core bootstrap.
*   **`.claude-plugin/plugin.json`**: Standard JSON definition that declares the `devmode` plugin namespace, registers its author, and binds custom skills to Claude Code's shell execution.
*   **`.codex-plugin/plugin.json`**: Declares UI metadata and skill mapping for the Codex editor harness.
*   **`gemini-extension.json`**: Configures the Gemini CLI tool, specifying that `GEMINI.md` should be injected as the primary boot context.

---

## 3. The Mode-Routing Gating Lifecycle

Once the bootstrap skill `using-devmode` is loaded, it establishes a state machine that governs the entire agent session:

```
        [Session Start]
               |
               v
    [Read Master Bootstrap]
               |
               v
     [Analyze Current Goal]
               |
               +--- Is it research/exploratory? ---> [INVESTIGATION MODE]
               |                                     - Enforce token budget
               |                                     - Search-first grep query
               |                                     - No file writes
               |
               +--- Is it code/feature/bugfix? ---> [MUTATION MODE]
                                                     - Verify clean git state
                                                     - Provision worktree seam
                                                     - Force TDD test-first
                                                     - Gated verification evidence
```

This gating prevents agents from writing half-formed code while researching, and conversely, prevents agents from wasting extensive context searching while they are in the middle of executing a structured task checklist.

---

## 4. Workspace Seams & File Conventions

All artifacts produced by DevMode agents are structured into specific repository subdirectories:

1.  **Designs and Specs**: Saved in `docs/devmode/specs/YYYY-MM-DD-<topic>-design.md`. This represents the output of a visual brainstorming session.
2.  **Implementation Plans**: Saved in `docs/devmode/plans/YYYY-MM-DD-<feature-name>.md`. Written in bite-sized tasks, with zero placeholders, and detailed test cases.
3.  **Architectural Decision Records (ADRs)**: Saved in `docs/devmode/adrs/ADR-XXXX-<title>.md`. Used to document highly load-bearing design choices during grilling loops.
4.  **Local Workspace Boundaries**: Managed via git worktrees in `.worktrees/` or using strict `.gitignore` rules to keep temporary files outside the git stage.
