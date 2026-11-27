#!/usr/bin/env python3
"""Minimal structural validation for the Paper Reader Agent Skill.

Uses only Python's standard library. It does not validate LLM output quality.
"""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    'SKILL.md',
    'agents/openai.yaml',
    'references/01-first-pass.md',
    'references/02-second-pass.md',
    'references/03-third-pass.md',
    'references/04-research-ideas.md',
]


def main() -> int:
    errors = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f'Missing required file: {rel}')
    if errors:
        for error in errors:
            print(f'[ERROR] {error}')
        return 1

    skill = (ROOT / 'SKILL.md').read_text(encoding='utf-8-sig')
    if not skill.startswith('---\n'):
        errors.append('SKILL.md must start with YAML front matter')
    else:
        parts = skill.split('---\n', 2)
        if len(parts) < 3:
            errors.append('SKILL.md front matter is not closed')
        else:
            front = parts[1]
            if not re.search(r'^name:\s*paper-reader\s*$', front, re.MULTILINE):
                errors.append('SKILL.md name must be paper-reader')
            if not re.search(r'^description:\s*\S', front, re.MULTILINE):
                errors.append('SKILL.md description missing')

    for ref in REQUIRED[2:]:
        if ref not in skill:
            errors.append(f'SKILL.md does not mention: {ref}')
        ref_content = (ROOT / ref).read_text(encoding='utf-8-sig')
        if len(ref_content.strip()) < 100:
            errors.append(f'Reference unexpectedly short: {ref}')

    meta = (ROOT / 'agents/openai.yaml').read_text(encoding='utf-8-sig')
    if not re.search(r'^interface:\s*$', meta, re.MULTILINE):
        errors.append('agents/openai.yaml missing interface')
    for field in ('display_name', 'short_description', 'default_prompt'):
        if not re.search(r'^  ' + field + r':\s*\S', meta, re.MULTILINE):
            errors.append(f'agents/openai.yaml missing {field}')
    if not re.search(r'^  allow_implicit_invocation:\s*(true|false)\s*$', meta, re.MULTILINE):
        errors.append('agents/openai.yaml invalid allow_implicit_invocation')

    if errors:
        for error in errors:
            print(f'[ERROR] {error}')
        return 1

    print('[OK] Paper Reader Skill structure, metadata, and references verified.')
    print('[NOTE] This does not verify real PDF reading, model behavior, or external compatibility.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
