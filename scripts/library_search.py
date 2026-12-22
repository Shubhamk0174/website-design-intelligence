#!/usr/bin/env python3
"""Selectively search the design element library without loading every file.

Used for deduplication before adding elements and for context-lean retrieval
during Phase 2 website creation.

Examples:
    python scripts/library_search.py --category layouts --query "editorial"
    python scripts/library_search.py --epistemic observed --complexity low
    python scripts/library_search.py --tag "docs" --json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional

# Import frontmatter helper from sibling validator
sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_skill import CATEGORY_PREFIX, parse_frontmatter  # noqa: E402


def collect_elements(root: Path, category: Optional[str] = None) -> List[Dict[str, object]]:
    categories = [category] if category else sorted(CATEGORY_PREFIX.keys())
    results: List[Dict[str, object]] = []
    for cat in categories:
        cat_dir = root / "library" / cat
        if not cat_dir.is_dir():
            continue
        for md_file in sorted(cat_dir.glob("WDI-*.md")):
            text = md_file.read_text(encoding="utf-8")
            fm, body = parse_frontmatter(text)
            if fm is None:
                continue
            tags = fm.get("context_tags", [])
            if isinstance(tags, str):
                tags = [t.strip() for t in tags.split(",") if t.strip()]
            results.append(
                {
                    "id": str(fm.get("id", "")),
                    "name": str(fm.get("name", "")),
                    "category": str(fm.get("category", cat)),
                    "epistemic_type": str(fm.get("epistemic_type", "")),
                    "confidence": str(fm.get("confidence", "")),
                    "complexity": str(fm.get("complexity", "")),
                    "context_tags": list(tags) if isinstance(tags, list) else [],
                    "sources": fm.get("sources", []),
                    "last_updated": str(fm.get("last_updated", "")),
                    "path": str(md_file.relative_to(root).as_posix()),
                    "_haystack": (str(fm.get("name", "")) + " " + " ".join(tags) + " " + body).lower(),
                }
            )
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Override skill root directory.",
    )
    parser.add_argument("--category", choices=sorted(CATEGORY_PREFIX.keys()))
    parser.add_argument("--epistemic", choices=["observed", "derived", "adaptation"])
    parser.add_argument("--confidence", choices=["high", "medium", "low"])
    parser.add_argument("--complexity", choices=["low", "medium", "high"])
    parser.add_argument("--tag", help="Case-insensitive substring match against context_tags.")
    parser.add_argument("--query", help="Space-separated terms (all must match name/tags/body).")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args()

    items = collect_elements(args.root.resolve(), args.category)
    terms = [t.lower() for t in (args.query or "").split() if t.strip()]

    matched = []
    for item in items:
        if args.epistemic and item["epistemic_type"] != args.epistemic:
            continue
        if args.confidence and item["confidence"] != args.confidence:
            continue
        if args.complexity and item["complexity"] != args.complexity:
            continue
        if args.tag:
            needle = args.tag.lower()
            if not any(needle in str(t).lower() for t in item["context_tags"]):
                continue
        if terms and not all(term in str(item["_haystack"]) for term in terms):
            continue
        clean = {k: v for k, v in item.items() if k != "_haystack"}
        matched.append(clean)

    if args.json:
        print(json.dumps(matched, indent=2))
        return 0

    if not matched:
        print("No matching library elements found.")
        return 0

    print(f"Found {len(matched)} matching element(s):\n")
    for m in matched:
        tags = ", ".join(m["context_tags"]) if m["context_tags"] else "—"
        print(
            f"- {m['id']} | {m['name']} [{m['category']}] "
            f"({m['epistemic_type']}, conf={m['confidence']}, cx={m['complexity']})\n"
            f"  tags: {tags} | file: {m['path']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
