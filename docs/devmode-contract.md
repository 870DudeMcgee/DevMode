# The DevMode Contract

DevMode is a disciplined development baseline designed to ensure precision, token-efficiency, and workspace safety. All agent operations are governed by four structural gates and a strict operational recovery protocol.

---

## Instruction Priority

DevMode provides repo-level operational constraints, but **higher-level guidance always takes precedence**:
1. **Platform and System Rules** (safety limits, tool constraints, model parameters)
2. **Developer / User Rules** (direct instructions, project settings, explicit overrides)
3. **Repository Rules** (such as this contract, `AGENTS.md`, and specific skills)

If the user explicitly overrides a DevMode guideline, follow the user's instructions.

---

## The Four Gates of DevMode

### 1. Mode Gate
**Classify the task before acting.**
- Identify whether the current request is an **Investigation** (read-only audit, context gathering, planning) or a **Mutation** (editing code, writing tests, applying bug fixes).
- Maintain strict boundaries: do not make edits during investigative phases, and do not perform broad context scans during implementation phases.

### 2. Context Gate
**Search before broad reads.**
- Treat full-file reads as resource leaks.
- Always use targeted search (grep/ripgrep) to locate specific symbols, functions, or lines before opening a file.
- Inspect only the minimum necessary line ranges required for the task.

### 3. Change Gate
**Isolate edits and choose the right workflow.**
- Keep all modifications minimal, focused, and isolated to a single vertical slice.
- Choose the correct workflow or skill before editing:
  - Use TDD (`skills/test-driven-development/`) for implementation and bug fixes.
  - Use planning workflows (`skills/writing-plans/`) for multi-step tasks.
  - Never make changes directly in a shared environment without a clean, isolated worktree or branch boundary.

### 4. Verification Gate
**Provide fresh evidence before claiming done.**
- Never assert success without running the actual verification commands (e.g., tests, linters, builds).
- Capture and report the actual outputs/logs as concrete evidence.

---

## Violation Recovery Protocol

If you realize a rule, gate, or discipline has been violated (e.g., code written before a test, or a file opened without a prior search), execute the following **Operational Recovery Protocol** immediately:

1. **Stop**: Halt current execution immediately. Do not commit or push the non-compliant state.
2. **Preserve Worktree / Evidence**: Do not destructively delete files or wipe state to recover from confusion. Keep all evidence and git history intact.
3. **Report Violation**: Verbally document and report the specific deviation in the chat.
4. **Identify Safest Next Action**: Determine the safest, non-destructive way to return to compliance (such as moving untested code to a backup file, writing the missing tests, and re-implementing).
5. **Continue Only with Verification**: Do not proceed until you have verified the recovery action or received explicit direction from the user.
