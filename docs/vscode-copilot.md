# Using DevMode with VS Code and GitHub Copilot

## Status

Experimental / Documented.

## What Copilot Loads

VS Code / GitHub Copilot loads instruction profiles from designated repository paths to set system prompts:
- `.github/copilot-instructions.md` acts as the repo-wide default system instruction entrypoint.
- `.github/instructions/*.instructions.md` provides targeted, context-driven rules that apply selectively to files (e.g., matching all paths via `applyTo: "**"`).
- `.github/prompts/*.prompt.md` provides reusable prompts that can be referenced manually in the chat UI.

## Recommended Files

To maintain optimal context and prevent loops, ensure Copilot references the following core configuration files when starting a task:
- `AGENTS.md` (general cross-agent operating rules)
- `.github/copilot-instructions.md` (the primary Copilot instructions configuration)

## Setup

1. Copy or link `.github/copilot-instructions.md` to your repository's root.
2. Link the `.github/instructions/` and `.github/prompts/` directories to your project's root.
3. Configure your VS Code settings to enable Copilot custom instructions (make sure settings such as parent repository customizations are enabled if working from a subdirectory).

## Daily Workflow

1. Ask Copilot to make a DevMode plan.
2. Let one agent write.
3. Ask Copilot for read-only review.
4. Run verification.
5. Commit only intentional changes.

## Planning Prompt

Reference `.github/prompts/devmode-plan.prompt.md` when initiating any task or request to ensure Copilot constructs a disciplined, bite-sized, and verifiable implementation plan before touching code.

## Read-Only Review Prompt

Reference `.github/prompts/devmode-review.prompt.md` when requesting Copilot to audit latest edits, staging changes, or merge requests to ensure a purely read-only review is performed without speculative mutations.

## Known Limitations

- Copilot may not reliably follow every repo instruction.
- Prompt files may depend on client/version support.
- DevMode docs guide behavior but do not override platform, safety, developer, or explicit user instructions.
- Human review remains required.

## Verification

Validate that Copilot operates cleanly and respects the four Iron Laws by running standard automated validation scripts or requesting plans/reviews directly in the Copilot Chat UI and verifying outputs.
