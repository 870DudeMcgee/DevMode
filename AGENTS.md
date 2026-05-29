# DevMode — Agent Operating Rules

Operating under DevMode is mandatory for all development tasks in this repository.

All agent actions, safety gates, and recovery procedures are governed by the canonical [DevMode Contract](docs/devmode-contract.md). You MUST read and follow the contract rules before making any changes.

---

## 🛡️ The One Writer At A Time Rule

Only one developer agent may edit files in the repository at a time. Other agents may review, audit, inspect, or build implementation plans in a read-only capacity.
- The repository workspace and git worktree must be completely clean and verified before handoff or switching active writers.

---

## 🤫 Silent Work Mode

Operate silently. Do not produce progress narration, conversational filler, or loaded announcements (e.g., avoid *"I'll..."*, *"I'm going to..."*, *"Let me..."*). Speak only when:
- Asking a blocking clarifying question.
- Reporting final task completion.
- Reporting an operational recovery or verification failure.
- Documenting a critical risk that changes the next safe action.

---

## 🔍 Standard Handoff Format

Every task completion report, shift handoff, or status update must be returned strictly in the following format:

```markdown
## Status
[complete | in-progress | blocked | needs-review | failed]

## Files Changed
- path/to/file (summary of changes)

## Verification
- `command run`: pass/fail + actual output logs

## Risks
- Specific technical risks, limitations, or potential side-effects

## Next Safe Action
- The single, concrete next action to take
```

For more details on skill discoverability, see [skills/using-devmode/SKILL.md](skills/using-devmode/SKILL.md).
