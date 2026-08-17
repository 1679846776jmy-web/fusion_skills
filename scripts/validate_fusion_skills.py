#!/usr/bin/env python3
"""Validate the fusion-skills repository for integrity.

Checks every skill under <repo>/skills/ (except fusion-shared):
  1. SKILL.md exists and its frontmatter `name:` matches the directory name.
  2. manifest.yaml exists and its `name:` matches.
  3. No `../nature-shared/` references remain.
  4. Every `../fusion-shared/...` reference resolves to an existing file.
  5. Every path in manifest `always_load`, `axes.*.values`, and
     `references.on_demand[].path` resolves relative to the skill directory.

Run:  python scripts/validate_fusion_skills.py [repo_root]
"""
import os
import re
import sys

import yaml  # type: ignore

FUSION_SHARED = "fusion-shared"


def load_yaml(path):
    with open(path, "r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def skill_dirs(root):
    skills = os.path.join(root, "skills")
    out = []
    if not os.path.isdir(skills):
        return out
    for name in sorted(os.listdir(skills)):
        p = os.path.join(skills, name)
        if os.path.isdir(p):
            out.append((name, p))
    return out


def check_shared_refs(text):
    """Return ../fusion-shared/<path> references in prose/SKILL.md.

    Only real link targets (markdown `](...)` hrefs) and bare paths are
    captured; link-text (`[...]`) is ignored, and wildcard/placeholder
    strings (`*.md`, `<name>.md`) are dropped as non-paths. Trailing
    sentence punctuation is stripped from bare-path matches so prose like
    "...load ../fusion-shared/core/machine-database.md." resolves to the
    real file instead of a false "dangling" error.
    """
    refs = set()
    refs.update(re.findall(r"\]\(\.\./fusion-shared/([^\s)]+)", text))
    bare = re.sub(r"\[[^\]]*\]\([^)]*\)", "", text)
    for m in re.findall(r"\.\./fusion-shared/([^\s`\"')\]]+)", bare):
        refs.add(m.rstrip(".,;:!?。，；：！？"))
    return {r for r in refs if "*" not in r and "<" not in r and ">" not in r}


def shared_dir(root):
    return os.path.join(root, "skills", FUSION_SHARED)


def collect_manifest_paths(m):
    paths = []
    for p in (m or {}).get("always_load", []) or []:
        paths.append(p)
    for axis in (m or {}).get("axes", {}).values():
        for p in (axis or {}).get("values", {}).values() or []:
            paths.append(p)
    for ref in (m or {}).get("references", {}).get("on_demand", []) or []:
        paths.append(ref.get("path"))
    for ref in (m or {}).get("journal_formats", {}).get("on_demand", []) or []:
        paths.append(ref.get("path"))
    return [p for p in paths if p]


def main():
    if len(sys.argv) > 1:
        root = os.path.abspath(sys.argv[1])
    else:
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    errors = []

    dirs = skill_dirs(root)
    print(f"# validating {len(dirs)} skills under {os.path.join(root, 'skills')}\n")

    for name, d in dirs:
        if name == FUSION_SHARED:
            continue
        sk_path = os.path.join(d, "SKILL.md")
        man_path = os.path.join(d, "manifest.yaml")
        if not os.path.exists(sk_path):
            errors.append(f"{name}: missing SKILL.md")
            continue
        text = open(sk_path, encoding="utf-8").read()

        m = re.search(r"^name:\s*(\S+)", text, re.M)
        if m and m.group(1) != name:
            errors.append(f"{name}: SKILL.md frontmatter name={m.group(1)} != dir {name}")
        if "../nature-shared" in text:
            errors.append(f"{name}: SKILL.md still references ../nature-shared")
        for ref in check_shared_refs(text):
            if not os.path.exists(os.path.join(shared_dir(root), ref)):
                errors.append(f"{name}: dangling ../fusion-shared/{ref} in SKILL.md")

        if not os.path.exists(man_path):
            errors.append(f"{name}: missing manifest.yaml")
            continue
        man_text = open(man_path, encoding="utf-8").read()
        if "../nature-shared" in man_text:
            errors.append(f"{name}: manifest still references ../nature-shared")
        try:
            m = yaml.safe_load(man_text)
        except Exception as e:  # noqa
            errors.append(f"{name}: manifest yaml parse error: {e}")
            continue
        if m and m.get("name") != name:
            errors.append(f"{name}: manifest name={m.get('name')} != dir {name}")
        for p in collect_manifest_paths(m):
            resolved = os.path.normpath(os.path.join(d, p))
            if not os.path.exists(resolved):
                errors.append(f"{name}: manifest path missing -> {p}")
        for ref in check_shared_refs(man_text):
            if not os.path.exists(os.path.join(shared_dir(root), ref)):
                errors.append(f"{name}: dangling ../fusion-shared/{ref} in manifest")

    print(f"ERRORS: {len(errors)}")
    for e in errors:
        print("  [ERR] " + e)
    if errors:
        print("\nVALIDATION FAILED")
        sys.exit(1)
    print("\nVALIDATION PASSED")


if __name__ == "__main__":
    main()
