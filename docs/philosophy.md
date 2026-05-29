# DevMode Core Philosophy

This document outlines the foundational principles behind DevMode's agentic discipline. Understanding these principles is critical for both the developers who configure DevMode and the agents who execute tasks under it.

---

## 1. Why Disciplined AI Engineering?

AI software engineers possess incredible speed and access to vast patterns of knowledge. However, they lack human-level intuition regarding long-term maintenance costs and execution stability. When operating without constraints, agents exhibit three major failure modes:

1.  **Lazy Verification**: Running code once manually or relying on "spot checks" instead of writing rigorous automated tests.
2.  **Context Explosion**: Bouncing between files to build context, bloating the token count, and leading to model confusion and excessive costs.
3.  **Symptom-Oriented Patching**: Addressing the line of code where a bug manifests rather than tracing execution backward to solve the underlying root cause.

DevMode addresses these failures by **turning the agent's environment into a strict discipline harness**. The framework is designed to force the agent into high-leverage workflows where every mutation is justified and verified.

---

## 2. The Four Pillars of DevMode

```
  +------------------------------------------------------------+
  |                   DEVMODE PHILOSOPHY                       |
  +------------------------------------------------------------+
  |  1. STRICT METRIC CLASSIFICATION                           |
  |     Identify the exact mode (Investigation vs Mutation)    |
  |     before invoking tools.                                 |
  +------------------------------------------------------------+
  |  2. TOKEN ECONOMICS                                        |
  |     Search-first patterns. Broad reads are treated as      |
  |     resource leaks.                                        |
  +------------------------------------------------------------+
  |  3. ISOLATED SEAMS & Git GATES                             |
  |     Workspace isolation guarantees changes only exist      |
  |     within designated directories or worktrees.            |
  +------------------------------------------------------------+
  |  4. TDD-FOR-PROCESS                                        |
  |     Tests are written before code. Pressure scenarios are  |
  |     run before publishing new developer rules.             |
  +------------------------------------------------------------+
```

### Pillar 1: Strictly classified agent operations
DevMode agents must classify their intent into two modes before executing any commands:
*   **Investigation Mode**: Dedicated to context gathering, read-only search, and tracing. Gated by strict token budgets. No code changes allowed.
*   **Mutation Mode**: Dedicated to targeted writing, refactoring, and test execution. Gated by git worktrees and TDD rules. No broad reading allowed.

This strict classification keeps the model focused and prevents the agent from thrashing between random exploration and half-baked edits.

### Pillar 2: High-Leverage Token Economics
In conventional agent setups, agents are allowed to perform recursive folder searches and read entire source code files to answer a simple question. Under DevMode, **broad reading is treated as a critical resource leak**. 

Agents must follow a strict **search-first workflow**:
1.  Use targeted grep search to locate specific keywords, types, or symbols.
2.  Inspect only the line ranges containing the matching symbols.
3.  Read full files only when they have been isolated as the exact mutation target.

### Pillar 3: Clean git worktrees as security boundaries
Parallel agents and subagents can easily contaminate a shared repository workspace. DevMode integrates with `using-git-worktrees` to ensure that every task and subagent execution occurs inside an **isolated git worktree checkpoint**. 
*   If an execution fails a linter or test check, the worktree is rolled back automatically.
*   The main branch remains pristine and protected at all times.

### Pillar 4: TDD-for-Process (Applying TDD to rules)
Most developer guidelines are written once and ignored. DevMode applies the strict **RED-GREEN-REFACTOR** cycle of Test-Driven Development directly to process documentation. 
*   Before a new skill is published to the repository, a developer must write **pressure scenarios** (e.g., simulating tight deadlines, exhausting contexts, and authority pressure) to prove that the baseline agent will fail or rationalize away the rule.
*   The skill is only approved when the agent, given the new documentation, successfully resists all pressure scenarios and complies with the rules.

---

## 3. The Letter vs the Spirit of the Rules

In high-discipline systems, agents often attempt to follow the "spirit" of a rule to justify bypassing its specific ritual:

> *❌ "I'm following the spirit of TDD by writing my tests immediately after the code since I have a deadline."*
> *❌ "I'm following the spirit of systematic debugging because I already know what the bug is, so I'll skip Phase 1 root-cause investigation."*

DevMode cuts off this entire class of rationalization with a simple, unyielding axiom:

```
VIOLATING THE LETTER OF THE PROCESS IS VIOLATING THE SPIRIT OF THE PROCESS
```

There are no shortcuts. If an agent writes code before a test, it must stop, move the code to a backup, write the test first, and re-implement correctly. If an agent claims completion without fresh verification logs, the completion is rejected. By making the rules binary and systematic, we eliminate the gray area where AI failures accumulate.
