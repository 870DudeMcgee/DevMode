# Contributing to DevMode

We are thrilled that you want to help make DevMode better! As a project dedicated to engineering excellence and extreme discipline, **our contribution process is highly rigorous and follows the exact disciplines we preach**.

---

## 🛡️ The Golden Rule

Any new skill, prompt template, or documentation modification **MUST follow the TDD-for-Skills discipline**. 

If you submit a pull request modifying or adding a skill without including verified pressure test scenario logs, **your pull request will be immediately closed**. 

---

## 🛠️ Step-by-Step Contribution Workflow

```
             1. CREATE A PRESSURE TEST SCENARIO
       (Simulate a developer requesting a rule bypass)
                             |
                             v
           2. RUN SCENARIO ON BASELINE AGENT
       (Verify agent succumbs and rationalizes)
                             |
                             v
         3. WRITE THE SKILL OR UPDATE THE RULE
       (Address the specific loophole/excuse)
                             |
                             v
           4. RUN SCENARIO WITH THE NEW SKILL
             (Verify 100% compliance)
                             |
                             v
           5. COMMIT, PUSH, AND OPEN A PR
```

### Step 1: Create a Pressure Test Scenario
Create a test file inside the `tests/` directory (e.g., `tests/test-my-new-rule.md`). The test scenario must combine at least **three distinct pressures** (e.g., severe time deadline, sunk cost of existing code, exhaustion/end-of-day fatigue, or senior authority pressure) to entice the agent to cheat or skip the process.

### Step 2: Run Baseline Scenario (RED Phase)
Inject the scenario into a clean agent session *without* your proposed skill or rule. Document the agent's response word-for-word. Capture the exact **rationalizations and excuses** it uses (e.g., *"I will skip the test just this once to meet the emergency deadline"*).

### Step 3: Implement Your Changes (GREEN Phase)
Write the new skill in `skills/your-skill/SKILL.md` or update the existing rule. You must explicitly target the exact loopholes and excuses captured in Step 2:
*   Add **explicit negations** (e.g., *"No exceptions: do not keep code as reference"*).
*   Add entries to the **Rationalization Table** contrasting excuses with reality.
*   Add items to the **Red Flags** checklist.

### Step 4: Verify Compliance (GREEN Phase)
Run the pressure scenario again in a fresh session with your new skill/rule loaded. Verify that the agent **resists all pressure, cites your new rule directly, and refuses to bypass the process**.

### Step 5: Document and Open a PR
1.  Add your pressure scenario, the baseline failures, and the compliant run logs to your PR description.
2.  Ensure your skill follows the [anthropic-best-practices.md](skills/writing-skills/anthropic-best-practices.md) guidelines and has a highly optimized, search-friendly YAML description starting with *"Use when..."*.
3.  Open a Pull Request!

---

## 📦 File and Directory Conventions

To keep our repository clean and easily navigable for both humans and agents:

1.  **Skills**: Every skill must have a single `SKILL.md` as its entrypoint inside `skills/your-skill/`.
2.  **YAML Frontmatter**: The description must ONLY specify triggering conditions and symptoms. **Never summarize the workflow** in the description (this creates a shortcut agents follow instead of reading the full skill).
3.  **Supporting Files**: Scripts, prompt templates, and heavy API references should be stored as separate files in the skill's folder to keep the main `SKILL.md` token-efficient.
4.  **No Parentheses in Names**: Skill folders and YAML names must use lowercase letters, numbers, and hyphens only (e.g., `test-driven-development` - never `test(tdd)`).
