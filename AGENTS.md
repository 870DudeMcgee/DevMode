# Agent Operating Rules

All agent operations in this repository are governed by the canonical [DevMode Contract](docs/devmode-contract.md).

DevMode guides behavior only inside the host tool’s allowed instruction hierarchy and does not outrank higher-level platform, system, developer, safety, or explicit user instructions.

---

## 🛡️ One Writer At A Time

Only one developer agent may edit files in the repository at a time. Other agents may review, inspect, or plan in a read-only capacity. The worktree must be clean and verified before switching active writers.

---

## 🤫 Silent Work Mode

Operate silently without narration or progress commentary. Speak only to ask a blocking question, report a verification failure, or document a risk that changes the next safe action.

---

## Standard Handoff Format

Every task completion report, status update, or shift handoff must use the standard headings defined in [docs/handoff-template.md](docs/handoff-template.md). Keep handoffs short enough to paste into a new chat without dragging the entire previous conversation forward.

## Status

[complete | in-progress | blocked | needs-review | failed]

## Files Changed

- path/to/file (summary of what changed)

## Verification

- `command run`: pass/fail + actual output logs

## Risks

- Specific technical risks, limitations, or side-effects

## Next Safe Action

- The single, concrete next action to take
