#!/usr/bin/env python3
"""Scaffold new reference analyses, library elements, or project folders from templates.

Never overwrites existing files. Supports --dry-run and --root for safe simulations.

Examples:
    python scripts/scaffold.py reference example-saas --name "Example SaaS" --url "https://example.com/" --batch "Batch 1" --category "Product, SaaS & Developer Tools"
    python scripts/scaffold.py element layouts asymmetric-editorial-split --name "Asymmetric Editorial Split" --epistemic observed --url "https://example.com/"
    python scripts/scaffold.py project atlas-docs --name "Atlas Docs"
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path
from typing import Dict

CATEGORY_PREFIX: Dict[str, str] = {
    "layouts": "LAY",
    "components": "CMP",
    "interactions": "INT",
    "typography": "TYP",
    "visual-treatments": "VIS",
    "ux-patterns": "UXP",
}

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def render(template: str, mapping: Dict[str, str]) -> str:
    out = template
    for key, val in mapping.items():
        out = out.replace("{{" + key + "}}", val)
    return out


def next_element_id(root: Path, category: str) -> str:
    prefix = CATEGORY_PREFIX[category]
    max_num = 0
    pattern = re.compile(rf"WDI-{prefix}-(\d{{3}})")

    cat_dir = root / "library" / category
    if cat_dir.is_dir():
        for path in cat_dir.glob(f"WDI-{prefix}-*.md"):
            m = pattern.search(path.name)
            if m:
                max_num = max(max_num, int(m.group(1)))

    # Also inspect library/index.md so retired/merged IDs are never reused
    lib_index = root / "library" / "index.md"
    if lib_index.is_file():
        for m in pattern.finditer(lib_index.read_text(encoding="utf-8")):
            max_num = max(max_num, int(m.group(1)))

    return f"WDI-{prefix}-{max_num + 1:03d}"


def write_safe(path: Path, content: str, dry_run: bool) -> None:
    if path.exists():
        raise FileExistsError(f"Refusing to overwrite existing file: {path}")
    if dry_run:
        print(f"[DRY-RUN] Would create: {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"Created: {path}")


def scaffold_reference(root: Path, args: argparse.Namespace) -> int:
    slug = args.slug
    if not SLUG_RE.match(slug):
        print(f"ERROR: slug must be lowercase kebab-case, got {slug!r}", file=sys.stderr)
        return 1
    today = dt.date.today().isoformat()
    tpl = (root / "templates" / "website-analysis.md").read_text(encoding="utf-8")
    analysis = render(
        tpl,
        {
            "NAME": args.name,
            "SLUG": slug,
            "URL": args.url,
            "FINAL_URL": args.url,
            "CATEGORY": args.category,
            "BATCH": args.batch,
            "DATE": today,
        },
    )
    extracted = f"""# Extracted Candidate Elements: {args.name}

- **Source URL:** {args.url}
- **Inspection Date:** {today}
- **Analysis:** [analysis.md](./analysis.md)

> Only log elements with genuine design, UX, or technical value — skip trivial
> defaults. Run `python scripts/library_search.py` before promoting any entry
> into `library/` to prevent duplicates.

| Candidate Slug | Category | Epistemic (`observed`/`derived`) | Problem Solved | Promote Action (`new` / `enrich WDI-...` / `skip`) |
| :--- | :--- | :--- | :--- | :--- |
| | | | | |
"""
    base = root / "references" / "websites" / slug
    write_safe(base / "analysis.md", analysis, args.dry_run)
    write_safe(base / "extracted-elements.md", extracted, args.dry_run)
    if args.dry_run:
        print(f"[DRY-RUN] Would ensure directory: {base / 'screenshots'}")
    else:
        (base / "screenshots").mkdir(parents=True, exist_ok=True)
        print(f"Ensured: {base / 'screenshots'}")
    return 0


def scaffold_element(root: Path, args: argparse.Namespace) -> int:
    if not SLUG_RE.match(args.slug):
        print(f"ERROR: slug must be lowercase kebab-case, got {args.slug!r}", file=sys.stderr)
        return 1
    elem_id = args.id or next_element_id(root, args.category)
    today = dt.date.today().isoformat()
    tpl = (root / "templates" / "element-extraction.md").read_text(encoding="utf-8")
    content = render(
        tpl,
        {
            "ID": elem_id,
            "NAME": args.name,
            "CATEGORY": args.category,
            "EPISTEMIC": args.epistemic,
            "CONFIDENCE": args.confidence,
            "COMPLEXITY": args.complexity,
            "SOURCE_URL": args.url or "TBD",
            "DATE": today,
        },
    )
    out = root / "library" / args.category / f"{elem_id}-{args.slug}.md"
    write_safe(out, content, args.dry_run)
    print(f"Reminder: add {elem_id} to library/index.md and run scripts/validate_skill.py.")
    return 0


def scaffold_project(root: Path, args: argparse.Namespace) -> int:
    if not SLUG_RE.match(args.slug):
        print(f"ERROR: slug must be lowercase kebab-case, got {args.slug!r}", file=sys.stderr)
        return 1
    today = dt.date.today().isoformat()
    base = root / "projects" / args.slug
    mapping = {"NAME": args.name, "SLUG": args.slug, "DATE": today}

    brief = render((root / "templates" / "project-design-brief.md").read_text(encoding="utf-8"), mapping)
    selected = render((root / "templates" / "project-selected-patterns.md").read_text(encoding="utf-8"), mapping)
    audit = render((root / "templates" / "quality-audit.md").read_text(encoding="utf-8"), mapping)
    direction = f"""# Design Direction: {args.name}

- **Project Slug:** `{args.slug}`
- **Date:** {today}
- **Linked Brief (Phase 1):** [brief.md](./brief.md)
- **Pattern Log:** [selected-patterns.md](./selected-patterns.md)

> Keep Phase 1 facts/constraints in `brief.md`, then record the locked Phase 2
> direction summary, rejected alternatives, token decisions, and divergence
> from recent projects in `projects/index.md` here (matching Section Phase 2 of
> `brief.md` without contradicting it).

## Chosen Direction & Rationale
- Chosen direction:
- Why alternatives were declined:
- Cliché trap avoided:
- Divergence from last 3–5 projects:

## Locked Visual & Motion Summary
- Palette polarity & key contrast pairs:
- Typography voice & scale:
- Grid / density / radius / elevation:
- Motion budget & reduced-motion posture:
"""
    notes = f"""# Implementation Notes: {args.name}

- **Project Slug:** `{args.slug}`
- **Date:** {today}

## Architecture & Engineering Decisions
- Stack / component layout:
- Design tokens location:
- Responsive strategy:
- Accessibility & reduced-motion implementation:
- Performance decisions:
- Trade-offs & known limitations:
"""
    write_safe(base / "brief.md", brief, args.dry_run)
    write_safe(base / "design-direction.md", direction, args.dry_run)
    write_safe(base / "selected-patterns.md", selected, args.dry_run)
    write_safe(base / "implementation-notes.md", notes, args.dry_run)
    write_safe(base / "qa-audit.md", audit, args.dry_run)
    print(f"Reminder: register '{args.slug}' in projects/index.md once direction is locked.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Override skill root directory (useful for dry-run simulations).",
    )
    parser.add_argument("--dry-run", action="store_true", help="Print actions without writing files.")
    sub = parser.add_subparsers(dest="kind", required=True)

    p_ref = sub.add_parser("reference", help="Scaffold a reference website folder.")
    p_ref.add_argument("slug")
    p_ref.add_argument("--name", required=True)
    p_ref.add_argument("--url", required=True)
    p_ref.add_argument("--batch", default="Custom")
    p_ref.add_argument("--category", default="Uncategorised")

    p_el = sub.add_parser("element", help="Scaffold a library element file with auto ID.")
    p_el.add_argument("category", choices=sorted(CATEGORY_PREFIX.keys()))
    p_el.add_argument("slug")
    p_el.add_argument("--name", required=True)
    p_el.add_argument("--epistemic", choices=["observed", "derived", "adaptation"], default="observed")
    p_el.add_argument("--confidence", choices=["high", "medium", "low"], default="medium")
    p_el.add_argument("--complexity", choices=["low", "medium", "high"], default="medium")
    p_el.add_argument("--url", default="")
    p_el.add_argument("--id", default="", help="Optional explicit ID override.")

    p_proj = sub.add_parser("project", help="Scaffold a project folder.")
    p_proj.add_argument("slug")
    p_proj.add_argument("--name", required=True)

    args = parser.parse_args()
    root = args.root.resolve()
    try:
        if args.kind == "reference":
            return scaffold_reference(root, args)
        if args.kind == "element":
            return scaffold_element(root, args)
        return scaffold_project(root, args)
    except FileExistsError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
