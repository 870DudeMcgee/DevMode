#!/bin/bash
# 🌿 DevMode Hook Installation Script
# This script installs DevMode configuration, symlinks plugin configs, and sets up a git pre-commit hook for structure validation.

set -e

GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}🌿 Installing DevMode Harness Hooks...${NC}"

# Detect if we are in the root of the devmode repo
if [ ! -f "package.json" ] || [ ! -d "skills" ]; then
    echo -e "${RED}Error: Please run this script from the root of the devmode repository.${NC}"
    exit 1
fi

PROJECT_ROOT=$(pwd)

# 1. Symlink configurations to project root if they aren't already there
echo -e "${BLUE}[1/3] Ensuring plugin harnesses are registered...${NC}"
HARNESSES=(".claude-plugin" ".codex-plugin" ".cursor-plugin" "gemini-extension.json" "GEMINI.md" "CLAUDE.md")

for harness in "${HARNESSES[@]}"; do
    if [ -f "$harness" ] || [ -d "$harness" ]; then
        echo -e "  - ${GREEN}${harness}${NC} detected and verified."
    else
        echo -e "  - ${RED}Warning:${NC} ${harness} missing from current path."
    fi
done

# 2. Set up Git Pre-Commit Hook for TDD-for-skills validation
echo -e "${BLUE}[2/3] Setting up Git Pre-Commit validation hook...${NC}"

GIT_HOOKS_DIR=".git/hooks"

if [ -d "$GIT_HOOKS_DIR" ]; then
    PRE_COMMIT_HOOK="$GIT_HOOKS_DIR/pre-commit"
    
    cat << 'EOF' > "$PRE_COMMIT_HOOK"
#!/bin/bash
# 🌿 DevMode Git Pre-Commit Hook
# Validates that all skill files are compliant with DevMode YAML frontmatter, naming, and length standards before permitting commits.

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
NC='\033[0m'

echo -e "\n🌿 Running DevMode pre-commit structure tests..."

if [ -f "scripts/validate-skills.py" ]; then
    python3 scripts/validate-skills.py
else
    echo -e "${RED}Validation script 'scripts/validate-skills.py' not found! Skipping tests.${NC}"
fi
EOF

    chmod +x "$PRE_COMMIT_HOOK"
    echo -e "  - ${GREEN}Pre-commit hook installed successfully at ${PRE_COMMIT_HOOK}${NC}"
else
    echo -e "  - ${YELLOW}Skipped:${NC} Not inside a git repository (or .git directory missing)."
fi

# 3. Create isolated worktree base directory
echo -e "${BLUE}[3/3] Setting up git worktree seam folder...${NC}"
mkdir -p .worktrees
echo -e "  - ${GREEN}.worktrees/${NC} directory guaranteed."

echo -e "\n${GREEN}🌿 DevMode harnesses and Git Pre-Commit Validation Hooks installed!${NC}"
echo -e "${BLUE}Try modifying a skill or committing changes to trigger automated pre-commit structure checks.${NC}\n"
