import os
import unittest

class TestCopilotDocs(unittest.TestCase):
    def setUp(self):
        # We find the root of the DevMode clone relative to this test file.
        # This test file is under scratch/DevMode/tests/test_copilot_docs.py
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def test_files_exist(self):
        expected_files = [
            os.path.join(".github", "copilot-instructions.md"),
            os.path.join(".github", "instructions", "devmode.instructions.md"),
            os.path.join(".github", "prompts", "devmode-plan.prompt.md"),
            os.path.join(".github", "prompts", "devmode-review.prompt.md"),
            os.path.join("docs", "vscode-copilot.md"),
            os.path.join("docs", "harness-compatibility.md"),
            os.path.join("docs", "devmode-contract.md"),
            "README.md",
            "AGENTS.md"
        ]
        for f in expected_files:
            full_path = os.path.join(self.base_dir, f)
            self.assertTrue(os.path.isfile(full_path), f"File {f} does not exist at {full_path}")

    def test_readme_links_to_contract(self):
        readme_path = os.path.join(self.base_dir, "README.md")
        with open(readme_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("docs/devmode-contract.md", content, "README.md does not link to docs/devmode-contract.md")

    def test_agents_links_to_contract(self):
        agents_path = os.path.join(self.base_dir, "AGENTS.md")
        with open(agents_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("docs/devmode-contract.md", content, "AGENTS.md does not link to docs/devmode-contract.md")

    def test_contract_mentions_four_gates(self):
        contract_path = os.path.join(self.base_dir, "docs", "devmode-contract.md")
        with open(contract_path, "r", encoding="utf-8") as f:
            content = f.read()
        gates = ["Mode Gate", "Context Gate", "Change Gate", "Verification Gate"]
        for gate in gates:
            self.assertIn(gate, content, f"docs/devmode-contract.md does not mention {gate}")

    def test_unsafe_phrases_absent(self):
        unsafe_phrases = [
            "delete the non-compliant work",
            "apologize",
            "start over",
            "immutable laws",
            "you do not have a choice"
        ]
        target_files = ["README.md", "AGENTS.md"]
        for f in target_files:
            full_path = os.path.join(self.base_dir, f)
            with open(full_path, "r", encoding="utf-8") as file_obj:
                content = file_obj.read().lower()
            for phrase in unsafe_phrases:
                self.assertNotIn(phrase, content, f"Unsafe phrase '{phrase}' found in {f}")

    def test_handoff_headings_exist_in_agents(self):
        agents_path = os.path.join(self.base_dir, "AGENTS.md")
        with open(agents_path, "r", encoding="utf-8") as f:
            content = f.read()
        headings = [
            "## Status",
            "## Files Changed",
            "## Verification",
            "## Risks",
            "## Next Safe Action"
        ]
        for heading in headings:
            self.assertIn(heading, content, f"AGENTS.md is missing handoff heading: {heading}")

    def test_readme_mentions_vscode_copilot(self):
        readme_path = os.path.join(self.base_dir, "README.md")
        with open(readme_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("docs/vscode-copilot.md", content, "README.md does not mention docs/vscode-copilot.md")

    def test_harness_compatibility_mentions_vscode_or_copilot(self):
        compat_path = os.path.join(self.base_dir, "docs", "harness-compatibility.md")
        with open(compat_path, "r", encoding="utf-8") as f:
            content = f.read()
        has_mention = "VS Code" in content or "GitHub Copilot" in content or "Copilot" in content
        self.assertTrue(has_mention, "docs/harness-compatibility.md does not mention VS Code or GitHub Copilot")

    def test_copilot_instructions_mentions_agents(self):
        instructions_path = os.path.join(self.base_dir, ".github", "copilot-instructions.md")
        with open(instructions_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("AGENTS.md", content, ".github/copilot-instructions.md does not mention AGENTS.md")

    def test_copilot_instructions_mentions_skills_using_devmode(self):
        instructions_path = os.path.join(self.base_dir, ".github", "copilot-instructions.md")
        with open(instructions_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("skills/using-devmode/SKILL.md", content, ".github/copilot-instructions.md does not mention skills/using-devmode/SKILL.md")

    def test_copilot_instructions_mentions_verification(self):
        instructions_path = os.path.join(self.base_dir, ".github", "copilot-instructions.md")
        with open(instructions_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertTrue("verify" in content.lower() or "verification" in content.lower(), 
                        ".github/copilot-instructions.md does not mention verification")

    def test_copilot_instructions_mentions_instruction_priority(self):
        instructions_path = os.path.join(self.base_dir, ".github", "copilot-instructions.md")
        with open(instructions_path, "r", encoding="utf-8") as f:
            content = f.read()
        has_priority_mention = "priority" in content.lower() or "outrank" in content.lower()
        self.assertTrue(has_priority_mention, 
                        ".github/copilot-instructions.md does not mention instruction priority or outranking")

if __name__ == "__main__":
    unittest.main()
