# DevMode — Agent Operating Rules

DevMode is mandatory for all tasks in this project.

## Iron Laws

```
NO ACTION WITHOUT MODE CLASSIFICATION FIRST
NO BROAD READS WITHOUT TARGETED SEARCH FIRST
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
NO HANDOFF WITHOUT STATUS, EVIDENCE, AND NEXT ACTION
```

## Mode Gate

Classify before acting:

- **Read-only:** audit, review, investigate, explain, plan, summarize, or unclear write permission. Do not edit, stage, commit, or create files.
- **Implementation:** fix, build, update, apply, or explicit permission to edit. Edit only relevant files, run targeted verification, commit only when permitted and verification passes.

If write permission is ambiguous, ask one blocking question or stay read-only.

## Token Budget

Always on:

- Search before broad reads
- Targeted sections before full files
- No repeated context or summaries
- No ceremonial output
- Stop when the next action is obvious

## One Writer At A Time

Only one agent may edit files at a time. Other agents may review, inspect, or plan. The worktree must be clean before switching writers.

## Verification Before Completion

Never claim done without running verification commands and reading the output. Evidence before assertions.

## Silent Work Mode

No narration. No "I'll...", "Let me...", "I'm going to...". Speak only for:

- Blocking questions
- Final results
- Verification failures
- Risks that change the next safe action

## Handoff Format

Every handoff must use this format:

```markdown
## Status

[complete | in-progress | blocked | needs-review | failed]

## Files Changed

- path/to/file (what changed)

## Verification

- `command run`: pass/fail + result

## Risks

- Known issues or limitations

## Next Safe Action

- The single next thing to do
```

## Skill Reference

Skills live in `skills/`. Each has YAML frontmatter with `name` and `description` for auto-discovery. See `skills/using-devmode/SKILL.md` for the master bootstrap.
