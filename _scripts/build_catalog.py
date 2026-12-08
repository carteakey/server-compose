#!/usr/bin/env python3
"""Generate the README Applications table from services.yaml.

services.yaml is the single list of services. This script rewrites the block
between the catalog markers in README.md:

    <!-- catalog:start -->  ...  <!-- catalog:end -->

Usage:
    python3 _scripts/build_catalog.py           # rewrite README.md
    python3 _scripts/build_catalog.py --check   # exit 1 if README.md is stale
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Dict, List, Mapping

import yaml

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- catalog:start -->"
END = "<!-- catalog:end -->"
REQUIRED = ("name", "category", "description")
OPTIONAL = ("homepage", "github", "docs", "anchor", "listed")
UPSTREAM = ("source_type", "repo", "asset", "branch", "path", "url", "compose_file")


def load_services(root: Path = ROOT) -> Dict[str, Mapping[str, Any]]:
    data = yaml.safe_load((root / "services.yaml").read_text(encoding="utf-8"))
    services = data.get("services") if isinstance(data, dict) else None
    if not isinstance(services, dict):
        raise SystemExit("services.yaml: top-level `services:` mapping is required")
    return services


def schema_errors(services: Mapping[str, Mapping[str, Any]]) -> List[str]:
    errors = []
    for key, entry in services.items():
        if not isinstance(entry, dict):
            errors.append(f"services.yaml: {key}: entry must be a mapping")
            continue
        for field in REQUIRED:
            if not isinstance(entry.get(field), str) or not entry[field].strip():
                errors.append(f"services.yaml: {key}: missing {field}")
        unknown = set(entry) - set(REQUIRED) - set(OPTIONAL) - set(UPSTREAM)
        if unknown:
            errors.append(f"services.yaml: {key}: unknown field(s) {', '.join(sorted(unknown))}")
        if "|" in str(entry.get("description", "")):
            errors.append(f"services.yaml: {key}: description must not contain '|'")
    return errors


def render_table(services: Mapping[str, Mapping[str, Any]]) -> List[str]:
    # Categories appear in the order they are first used; entries keep file order.
    order: List[str] = []
    grouped: Dict[str, List[tuple]] = {}
    for key, e in services.items():
        if e.get("listed", True) is False:
            continue
        cat = e["category"]
        if cat not in grouped:
            order.append(cat)
            grouped[cat] = []
        grouped[cat].append((key, e))

    lines = [
        "| Category | Name | Description | Source | Compose |",
        "|----------|------|-------------|--------|---------|",
    ]
    for cat in order:
        for i, (key, e) in enumerate(grouped[cat]):
            name = f"[{e['name']}]({e['homepage']})" if e.get("homepage") else e["name"]
            if e.get("anchor"):
                name = f'<a id="{e["anchor"]}"></a>{name}'
            if e.get("github"):
                source = f"[GitHub](https://github.com/{e['github']})"
            elif e.get("docs"):
                source = f"[Docs]({e['docs']})"
            else:
                source = ""
            category = f"**{cat}**" if i == 0 else ""
            lines.append(f"| {category} | {name} | {e['description']} | {source} | [Compose]({key}) |")
    return lines


def render_readme(readme: str, services: Mapping[str, Mapping[str, Any]]) -> str:
    newline = "\r\n" if "\r\n" in readme else "\n"
    if START not in readme or END not in readme:
        raise SystemExit(f"README.md: missing {START} / {END} markers")
    head, rest = readme.split(START, 1)
    _, tail = rest.split(END, 1)
    body = newline.join(["", *render_table(services), ""])
    return head + START + body + END + tail


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="fail if README.md is out of date")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()

    services = load_services(args.root)
    errors = schema_errors(services)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    readme_path = args.root / "README.md"
    current = readme_path.read_bytes().decode("utf-8")
    rendered = render_readme(current, services)
    if args.check:
        if rendered != current:
            print("README.md catalog table is out of date: run python3 _scripts/build_catalog.py", file=sys.stderr)
            return 1
        print(f"[catalog] PASS README.md table matches services.yaml ({len(services)} services)")
        return 0
    if rendered != current:
        readme_path.write_bytes(rendered.encode("utf-8"))
        print(f"README.md catalog table regenerated ({len(services)} services)")
    else:
        print("README.md catalog table already up to date")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
