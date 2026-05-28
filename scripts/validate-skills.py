#!/usr/bin/env python3
# 🌿 DevMode Skills Validator
# Enforces strict directory structure, YAML frontmatter syntax, character count rules,
# and naming conventions across the skill pack.

import os
import sys
import re

GREEN = '\033[0;32m'
RED = '\033[0;31m'
YELLOW = '\033[1;33m'
BLUE = '\033[0;34m'
NC = '\033[0m'

def print_success(msg):
    print(f"  {GREEN}✓{NC} {msg}")

def print_error(msg):
    print(f"  {RED}✗{NC} {msg}")

def print_warning(msg):
    print(f"  {YELLOW}⚠{NC} {msg}")

def validate_skill_frontmatter(skill_dir, skill_file):
    errors = []
    
    with open(skill_file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Check frontmatter bounds
    match = re.match(r'^---\n(.*?)\n---\n', content, re.DOTALL)
    if not match:
        errors.append("Missing YAML frontmatter fence delimiters (---)")
        return errors
        
    frontmatter_raw = match.group(1)
    frontmatter_len = len(frontmatter_raw)
    
    if frontmatter_len > 1024:
        errors.append(f"YAML frontmatter exceeds 1024 character limit (current: {frontmatter_len})")
        
    # Simple YAML key/value extraction
    lines = frontmatter_raw.split('\n')
    fm_dict = {}
    for line in lines:
        if not line.strip() or line.strip().startswith('#'):
            continue
        if ':' in line:
            key, val = line.split(':', 1)
            fm_dict[key.strip()] = val.strip().strip('"').strip("'")
            
    # Validate required keys
    if 'name' not in fm_dict:
        errors.append("Missing required frontmatter field: 'name'")
    else:
        name = fm_dict['name']
        expected_name = os.path.basename(skill_dir)
        if name != expected_name:
            errors.append(f"Skill name '{name}' does not match directory name '{expected_name}'")
            
        if not re.match(r'^[a-z0-9\-]+$', name):
            errors.append(f"Skill name '{name}' contains illegal characters (must be lowercase, numeric, hyphens only)")

    if 'description' not in fm_dict:
        errors.append("Missing required frontmatter field: 'description'")
    else:
        desc = fm_dict['description']
        desc_len = len(desc)
        if desc_len > 500:
            errors.append(f"Description exceeds 500 character limit (current: {desc_len})")
            
        if not desc.startswith("Use when"):
            errors.append("Description must start with the trigger phrase 'Use when...'")
            
        # Check if description summarizes workflow (anti-pattern)
        workflow_triggers = ["implements", "dispatches", "performs", "runs", "stages", "checks", "verifies"]
        found_triggers = [t for t in workflow_triggers if t in desc.lower()]
        # If we see multiple procedural verbs, warn about workflow summaries
        if len(found_triggers) >= 2:
            print_warning(f"In {expected_name}: Description might summarize workflow. Description should focus purely on triggering symptoms.")

    # Check for forbidden `@` loader links which burn token budget in harness search
    # These look like @skills/... or @./skills/...
    illegal_links = re.findall(r'@\S*skills/\S*', content)
    if illegal_links:
        errors.append(f"Found forbidden '@' symbol links which trigger instant loaded bloat: {illegal_links}. Use 'devmode:<skill-name>' references instead.")

    return errors

def main():
    print(f"\n{BLUE}🌿 Starting DevMode Structure & Validation Pipeline...{NC}")
    
    skills_base_dir = "skills"
    if not os.path.isdir(skills_base_dir):
        print(f"{RED}Error: 'skills' directory not found. Validate must run from project root.{NC}")
        sys.exit(1)
        
    failed = False
    skills_count = 0
    
    for item in sorted(os.listdir(skills_base_dir)):
        item_path = os.path.join(skills_base_dir, item)
        if not os.path.isdir(item_path):
            continue
            
        skills_count += 1
        print(f"\nAnalyzing skill: {BLUE}{item}{NC}")
        
        # Check folder naming syntax
        if not re.match(r'^[a-z0-9\-]+$', item):
            print_error(f"Directory '{item}' violates lowercase-alphanumeric-hyphen rule")
            failed = True
            continue
            
        skill_file = os.path.join(item_path, "SKILL.md")
        if not os.path.isfile(skill_file):
            print_error(f"Missing mandatory SKILL.md entrypoint in {item_path}")
            failed = True
            continue
            
        # Parse and validate SKILL.md contents
        errors = validate_skill_frontmatter(item_path, skill_file)
        if errors:
            failed = True
            for err in errors:
                print_error(err)
        else:
            print_success("Structure and YAML frontmatter fully compliant")

    print(f"\n{BLUE}🌿 Validation Pipeline Complete.{NC}")
    if failed:
        print(f"{RED}Status: FAIL. Please fix the reported errors before committing.{NC}\n")
        sys.exit(1)
    else:
        print(f"{GREEN}Status: PASS. Checked {skills_count} skills. Fully compliant.{NC}\n")
        sys.exit(0)

if __name__ == "__main__":
    main()
