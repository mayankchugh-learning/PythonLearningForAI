---
name: python-image-to-solution
description: Create HackerRank-style Python solution files from attached screenshots, save them in pythonfiles, and add clear beginner-friendly comments. Use when the user shares a coding-problem image and asks things like "create .py file", "write new python file", or "solve this screenshot".
---

# Python Image To Solution

## Purpose

Convert an attached coding-problem screenshot into a working Python solution file with clean comments for learning.

## Trigger Phrases

Apply this skill when the user provides a screenshot and asks with wording such as:
- "create .py file"
- "write a new .py file"
- "solve from attached screenshot"
- "save into pythonfiles"

## Required Workflow

1. Read the screenshot and extract:
   - problem goal
   - input format
   - output format
   - constraints that affect implementation
2. Implement a correct Python solution.
3. Save the solution as a **new file** under `pythonfiles/`.
4. Use clear, concise, beginner-friendly comments:
   - explain input parsing
   - explain core logic/conditions/loops
   - explain output behavior
5. Keep solution behavior aligned with platform stubs when shown (for example, HackerRank templates).
6. Do not rewrite unrelated existing files unless the user asks.

## File Naming Rules

- Use short, snake_case names based on the problem title.
- Prefer descriptive names, e.g.:
  - `iterables_and_iterators.py`
  - `xml_max_depth.py`
  - `division_operators.py`

## Output Style

- Keep response concise.
- Confirm the created file path.
- Briefly summarize what the code does.

## Quality Checklist

- Solution runs for sample input format.
- Comments improve understanding without clutter.
- Code is readable and uses standard Python patterns.
- File is saved in `pythonfiles/`.
