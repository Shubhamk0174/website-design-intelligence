#!/usr/bin/env python3
"""Validate integrity of the website-design-intelligence skill package.

Checks:
1. Required directories and core files exist.
2. SKILL.md YAML frontmatter (name, description) and progressive-disclosure length.
3. Workspace .agents/skills.json registration (when present).
4. Relative Markdown links across all .md files (ignoring code blocks & URLs).
5. Library element frontmatter, ID format/uniqueness, epistemic tags, and index sync.
6. Reference registry table counts vs. Status Summary vs. current-state.md vs. pending-work.md.
7. Anti-fabrication check: zero 'observed' library elements if zero sites researched.

Usage:
    python scripts/validate_skill.py [--root <skill-dir>]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

CATEGORY_PREFIX: Dict[str, str] = {
    "layouts": "LAY",
    "components": "CMP",
    "interactions": "INT",
    "typography": "TYP",
    "visual-treatments": "VIS",
    "ux-patterns": "UXP",
}

VALID_EPISTEMIC = {"observed", "derived", "adaptation"}
VALID_CONFIDENCE = {"high", "medium", "low"}
VALID_COMPLEXITY = {"low", "medium", "high"}
VALID_REF_STATUS = {"pending", "partial", "complete", "blocked"}

REQUIRED_DIRS = [
    "workflows",
    "knowledge",
    "references",
    "references/websites",
    "library",
    "library/layouts",
    "library/components",
    "library/interactions",
    "library/typography",
    "library/visual-treatments",
    "library/ux-patterns",
    "projects",
    "progress",
    "progress/syntheses",
    "templates",
    "scripts",
]

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "workflows/research-workflow.md",
    "workflows/two-level-analysis-and-synthesis.md",
    "workflows/website-creation-workflow.md",
    "workflows/quality-evaluation.md",
    "knowledge/index.md",
    "knowledge/common-principles.md",
    "knowledge/differentiators.md",
    "knowledge/design-patterns.md",
    "knowledge/interaction-patterns.md",
    "knowledge/ux-patterns.md",
    "knowledge/typography.md",
    "knowledge/visual-design.md",
    "knowledge/context-matrix.md",
    "knowledge/anti-patterns.md",
    "references/index.md",
    "library/index.md",
    "projects/index.md",
    "progress/current-state.md",
    "progress/research-log.md",
    "progress/changelog.md",
    "progress/pending-work.md",
    "templates/website-analysis.md",
    "templates/element-extraction.md",
    "templates/batch-synthesis.md",
    "templates/subagent-research-brief.md",
    "templates/project-design-brief.md",
    "templates/project-selected-patterns.md",
    "templates/quality-audit.md",
]

REQUIRED_ELEMENT_FIELDS = [
    "id",
    "name",
    "category",
    "epistemic_type",
    "confidence",
    "complexity",
    "sources",
    "last_updated",
]

FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
ID_RE = re.compile(r"^WDI-(LAY|CMP|INT|TYP|VIS|UXP)-(\d{3})$")


def parse_frontmatter(text: str) -> Tuple[Optional[Dict[str, object]], str]:
    """Minimal pure-stdlib YAML frontmatter parser for simple key/scalar/list/block scalars."""
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None, text
    lines = text.splitlines()
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, text

    data: Dict[str, object] = {}
    i = 1
    while i < end_idx:
        raw = lines[i]
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if ":" not in raw:
            i += 1
            continue
        key, val = raw.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val in (">-", ">", "|-", "|"):
            block: List[str] = []
            i += 1
            while i < end_idx and (lines[i].startswith("  ") or lines[i].strip() == ""):
                block.append(lines[i].strip())
                i += 1
            data[key] = " ".join(part for part in block if part).strip()
            continue
        if val == "":
            items: List[str] = []
            j = i + 1
            while j < end_idx and lines[j].lstrip().startswith("- "):
                items.append(lines[j].lstrip()[2:].strip().strip("\"'"))
                j += 1
            if items:
                data[key] = items
                i = j
                continue
            data[key] = ""
            i += 1
            continue
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            data[key] = [x.strip().strip("\"'") for x in inner.split(",") if x.strip()] if inner else []
            i += 1
            continue
        data[key] = val.strip("\"'")
        i += 1

    body = "\n".join(lines[end_idx + 1 :])
    return data, body


def strip_code(text: str) -> str:
    text = FENCED_CODE_RE.sub("", text)
    return INLINE_CODE_RE.sub("", text)


def check_links(root: Path, errors: List[str], warnings: List[str]) -> int:
    checked = 0
    for md_file in sorted(root.rglob("*.md")):
        # Templates intentionally contain example placeholders like <slug> or {{...}}
        is_template = "templates" in md_file.relative_to(root).parts
        content = strip_code(md_file.read_text(encoding="utf-8"))
        for match in MD_LINK_RE.finditer(content):
            raw_target = match.group(1).strip()
            if not raw_target:
                continue
            # Drop optional link title
            target = raw_target.split()[0].strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "tel:", "#", "file://")):
                continue
            if "{{" in target or "<" in target or ">" in target:
                if not is_template:
                    warnings.append(f"Placeholder link in {md_file.relative_to(root)}: {target}")
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (md_file.parent / path_part).resolve()
            checked += 1
            if not resolved.exists():
                errors.append(
                    f"Broken link in {md_file.relative_to(root)}: '{target}' -> {resolved}"
                )
    return checked


def check_skill_md(root: Path, errors: List[str], warnings: List[str]) -> None:
    skill_path = root / "SKILL.md"
    if not skill_path.exists():
        return
    text = skill_path.read_text(encoding="utf-8")
    fm, _ = parse_frontmatter(text)
    if fm is None:
        errors.append("SKILL.md is missing valid YAML frontmatter delimited by '---'.")
        return
    name = str(fm.get("name", "")).strip()
    desc = str(fm.get("description", "")).strip()
    if not name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        errors.append(f"SKILL.md frontmatter 'name' must be lowercase-hyphenated, got: {name!r}")
    if name and root.name != name:
        warnings.append(f"SKILL.md name '{name}' differs from folder name '{root.name}'.")
    if len(desc) < 40:
        errors.append(f"SKILL.md frontmatter 'description' is too short ({len(desc)} chars).")
    line_count = len(text.splitlines())
    if line_count > 220:
        warnings.append(
            f"SKILL.md has {line_count} lines (>220). Consider moving detail into workflows/."
        )
    return line_count


def check_workspace_skills_json(root: Path, errors: List[str], warnings: List[str]) -> None:
    skills_json = root.parent / ".agents" / "skills.json"
    if not skills_json.exists():
        warnings.append(f"No workspace registration found at {skills_json} (optional).")
        return
    try:
        data = json.loads(skills_json.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"Invalid JSON in {skills_json}: {exc}")
        return
    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        errors.append(f"{skills_json} must contain a non-empty 'entries' array.")
        return
    found = False
    for entry in entries:
        path_val = entry.get("path")
        include_only = entry.get("include_only")
        if path_val == "." and (include_only is None or root.name in include_only):
            found = True
    if not found:
        warnings.append(f"{skills_json} does not obviously register '{root.name}'.")


def check_library(root: Path, errors: List[str]) -> Dict[str, int]:
    counts = {"total": 0, "observed": 0, "derived": 0, "adaptation": 0}
    cat_counts: Dict[str, int] = {cat: 0 for cat in CATEGORY_PREFIX}
    seen_ids: Dict[str, Path] = {}
    lib_index_text = (root / "library" / "index.md").read_text(encoding="utf-8")

    for category, prefix in CATEGORY_PREFIX.items():
        cat_dir = root / "library" / category
        for md_file in sorted(cat_dir.glob("WDI-*.md")):
            counts["total"] += 1
            cat_counts[category] += 1
            text = md_file.read_text(encoding="utf-8")
            fm, _ = parse_frontmatter(text)
            rel = md_file.relative_to(root)
            if fm is None:
                errors.append(f"Library element missing frontmatter: {rel}")
                continue
            for field in REQUIRED_ELEMENT_FIELDS:
                val = fm.get(field)
                if val is None or val == "" or val == []:
                    errors.append(f"{rel} missing required frontmatter field '{field}'.")
            elem_id = str(fm.get("id", "")).strip()
            m = ID_RE.match(elem_id)
            if not m:
                errors.append(f"{rel} invalid ID format: {elem_id!r}")
            else:
                if m.group(1) != prefix:
                    errors.append(f"{rel} ID prefix {m.group(1)} does not match category prefix {prefix}.")
                if elem_id in seen_ids:
                    errors.append(f"Duplicate library ID {elem_id}: {seen_ids[elem_id]} and {rel}")
                seen_ids[elem_id] = rel
            if str(fm.get("category", "")) != category:
                errors.append(f"{rel} frontmatter category '{fm.get('category')}' != folder '{category}'.")
            epi = str(fm.get("epistemic_type", "")).strip()
            if epi not in VALID_EPISTEMIC:
                errors.append(f"{rel} invalid epistemic_type: {epi!r}")
            else:
                counts[epi] += 1
            conf = str(fm.get("confidence", "")).strip()
            if conf not in VALID_CONFIDENCE:
                errors.append(f"{rel} invalid confidence: {conf!r}")
            comp = str(fm.get("complexity", "")).strip()
            if comp not in VALID_COMPLEXITY:
                errors.append(f"{rel} invalid complexity: {comp!r}")
            if elem_id and elem_id not in lib_index_text:
                errors.append(f"Library element {elem_id} ({rel}) is missing from library/index.md.")
            if "{{" in text and "}}" in text:
                errors.append(f"{rel} still contains unresolved '{{{{...}}}}' template placeholders.")

    # Verify library/index.md category counts & total count match actual files
    for category, prefix in CATEGORY_PREFIX.items():
        m = re.search(rf"\|\s*`WDI-{prefix}-`\s*\|[^|]+\|\s*(\d+)\s*\|", lib_index_text)
        if m and int(m.group(1)) != cat_counts[category]:
            errors.append(
                f"library/index.md count mismatch for '{category}': table={m.group(1)} vs files={cat_counts[category]}"
            )
    m_tot = re.search(r"\|\s*\*\*Total\*\*\s*\|\s*\|\s*\|\s*\*\*(\d+)\*\*\s*\|", lib_index_text)
    if m_tot and int(m_tot.group(1)) != counts["total"]:
        errors.append(
            f"library/index.md total mismatch: table={m_tot.group(1)} vs files={counts['total']}"
        )
    return counts


def parse_ref_registry(ref_index: Path, errors: List[str]) -> Tuple[Dict[str, int], Dict[str, int]]:
    text = ref_index.read_text(encoding="utf-8")
    summary: Dict[str, int] = {}
    for label, key in [
        ("Total Registered", "total"),
        ("Complete", "complete"),
        ("Partial", "partial"),
        ("Blocked", "blocked"),
        ("Pending", "pending"),
    ]:
        m = re.search(rf"\*\*{re.escape(label)}:\*\*\s*(\d+)", text)
        if m:
            summary[key] = int(m.group(1))
        else:
            errors.append(f"references/index.md missing Status Summary line for '{label}'.")

    rows = {"total": 0, "complete": 0, "partial": 0, "blocked": 0, "pending": 0}
    seen_slugs = set()
    for line in text.splitlines():
        if not re.match(r"^\|\s*\d+\s*\|", line):
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cols) < 7:
            continue
        slug = cols[1].strip("`")
        status = cols[6].strip().lower()
        if slug in seen_slugs:
            errors.append(f"Duplicate slug in references/index.md: {slug}")
        seen_slugs.add(slug)
        rows["total"] += 1
        if status in VALID_REF_STATUS:
            rows[status] += 1
        else:
            errors.append(f"Invalid status '{status}' for slug '{slug}' in references/index.md.")
    for k in rows:
        if k in summary and summary[k] != rows[k]:
            errors.append(
                f"references/index.md mismatch for '{k}': summary={summary[k]} vs table_rows={rows[k]}"
            )
    return summary, rows


def check_progress_sync(
    root: Path, ref_rows: Dict[str, int], lib_counts: Dict[str, int], errors: List[str]
) -> None:
    cs_text = (root / "progress" / "current-state.md").read_text(encoding="utf-8")
    checks = [
        ("Websites registered", ref_rows["total"]),
        ("Websites researched (`complete`)", ref_rows["complete"]),
        ("Websites partially researched (`partial`)", ref_rows["partial"]),
        ("Websites blocked (`blocked`)", ref_rows["blocked"]),
        ("Websites pending (`pending`)", ref_rows["pending"]),
    ]
    for label, expected in checks:
        m = re.search(rf"\|\s*{re.escape(label)}\s*\|\s*(\d+)\s*\|", cs_text)
        if not m:
            errors.append(f"current-state.md missing Snapshot Metrics row for '{label}'.")
        elif int(m.group(1)) != expected:
            errors.append(
                f"current-state.md mismatch for '{label}': {m.group(1)} vs references/index.md={expected}"
            )

    pw_text = (root / "progress" / "pending-work.md").read_text(encoding="utf-8")
    unchecked_sites = re.findall(r"^- \[ \] `[^`]+` — ", pw_text, re.MULTILINE)
    if len(unchecked_sites) != ref_rows["pending"]:
        errors.append(
            f"pending-work.md unchecked site count ({len(unchecked_sites)}) "
            f"!= references/index.md pending count ({ref_rows['pending']})."
        )

    # Anti-fabrication guard: cannot hold 'observed' library entries with 0 researched sites.
    if ref_rows["complete"] == 0 and ref_rows["partial"] == 0 and lib_counts["observed"] > 0:
        errors.append(
            f"Integrity failure: {lib_counts['observed']} 'observed' library elements exist "
            "while 0 sites are researched."
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Path to the website-design-intelligence skill directory.",
    )
    args = parser.parse_args()
    root = args.root.resolve()

    errors: List[str] = []
    warnings: List[str] = []

    if not root.exists():
        print(f"ERROR: Root directory does not exist: {root}", file=sys.stderr)
        return 1

    for rel_dir in REQUIRED_DIRS:
        if not (root / rel_dir).is_dir():
            errors.append(f"Missing required directory: {rel_dir}")

    for rel_file in REQUIRED_FILES:
        if not (root / rel_file).is_file():
            errors.append(f"Missing required file: {rel_file}")

    skill_lines = check_skill_md(root, errors, warnings)
    check_workspace_skills_json(root, errors, warnings)
    links_checked = check_links(root, errors, warnings)

    if (root / "library" / "index.md").is_file():
        lib_counts = check_library(root, errors)
    else:
        lib_counts = {"total": 0, "observed": 0, "derived": 0, "adaptation": 0}

    ref_index = root / "references" / "index.md"
    if ref_index.is_file() and (root / "progress" / "current-state.md").is_file() and (root / "progress" / "pending-work.md").is_file():
        _, ref_rows = parse_ref_registry(ref_index, errors)
        check_progress_sync(root, ref_rows, lib_counts, errors)
    else:
        ref_rows = {"total": 0, "complete": 0, "partial": 0, "blocked": 0, "pending": 0}

    print(f"Validated skill root: {root}")
    print(f"  SKILL.md lines         : {skill_lines}")
    print(f"  Markdown links checked : {links_checked}")
    print(
        f"  References             : {ref_rows['total']} total "
        f"({ref_rows['complete']} complete, {ref_rows['partial']} partial, "
        f"{ref_rows['blocked']} blocked, {ref_rows['pending']} pending)"
    )
    print(
        f"  Library elements       : {lib_counts['total']} total "
        f"({lib_counts['observed']} observed, {lib_counts['derived']} derived, "
        f"{lib_counts['adaptation']} adaptation)"
    )

    if warnings:
        print(f"\nWarnings ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")

    if errors:
        print(f"\nErrors ({len(errors)}):")
        for e in errors:
            print(f"  [FAIL] {e}")
        return 1

    print("\nValidation PASSED (0 errors).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
