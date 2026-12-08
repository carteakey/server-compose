#!/usr/bin/env python3
"""Generate catalog files from services.yaml and each service's compose file.

services.yaml is the single list of services. This script writes:

- the Applications table in README.md, between
  <!-- catalog:start --> and <!-- catalog:end -->
- <service>/README.md: the block between <!-- generated:start --> and
  <!-- generated:end --> (anything after it is hand-written and kept)
- <service>/.env.example: every ${VARIABLE} the compose file uses, with its
  default (skipped when the service ships its own example env file)

Usage:
    python3 _scripts/build_catalog.py           # rewrite generated files
    python3 _scripts/build_catalog.py --check   # exit 1 if anything is stale
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional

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


GEN_START = "<!-- generated:start -->"
GEN_END = "<!-- generated:end -->"
# Example env files that upstream projects ship; when one exists we point to it
# instead of generating .env.example.
OWN_ENV_FILES = ("example.env", "docker-compose.env", ".env")
VAR_RE = re.compile(r"(?<!\$)\$\{([A-Za-z_][A-Za-z0-9_]*)(?:(:?[-?+])((?:[^{}]|\$\{[^}]*\})*))?\}")
VAR_NOTES = {
    "TZ": "Timezone, e.g. America/Toronto (list: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones)",
    "PUID": "User ID that owns the files (run `id -u`)",
    "PGID": "Group ID that owns the files (run `id -g`)",
}


def compose_path(root: Path, key: str, entry: Mapping[str, Any]) -> Path:
    return root / key / str(entry.get("compose_file", "docker-compose.yml"))


def compose_variables(text: str) -> List[Dict[str, Any]]:
    """Return variables in first-seen order with their default / required flag."""
    found: Dict[str, Dict[str, Any]] = {}
    for line in text.splitlines():
        if line.lstrip().startswith("#"):
            continue
        for m in VAR_RE.finditer(line):
            name, op, arg = m.group(1), m.group(2) or "", m.group(3) or ""
            info = found.setdefault(name, {"name": name, "default": None, "required": False})
            if op in (":-", "-") and info["default"] is None and "${" not in arg:
                info["default"] = arg
            elif op in (":?", "?"):
                info["required"] = True
    return list(found.values())


def var_note(name: str, info: Mapping[str, Any]) -> str:
    if name in VAR_NOTES:
        return VAR_NOTES[name]
    if name.endswith("_PATH"):
        return "Folder on this machine to mount"
    secret = any(word in name for word in ("PASSWORD", "SECRET", "TOKEN", "KEY"))
    if info["required"]:
        return "Required. Generate one with: openssl rand -base64 32" if secret else "Required"
    if secret and not info["default"]:
        return "Secret: generate one with: openssl rand -base64 32"
    return ""


def own_env_file(service_dir: Path) -> Optional[str]:
    for name in OWN_ENV_FILES:
        if (service_dir / name).is_file():
            return name
    return None


def render_env_example(entry: Mapping[str, Any], variables: List[Mapping[str, Any]]) -> str:
    lines = [
        f"# {entry['name']} settings. Copy this file to .env and edit the values:",
        "#   cp .env.example .env",
        "# Generated from docker-compose.yml by _scripts/build_catalog.py.",
        "",
    ]
    for v in variables:
        note = var_note(v["name"], v)
        if note:
            lines.append(f"# {note}")
        lines.append(f"{v['name']}={v['default'] if v['default'] is not None else ''}")
    return "\n".join(lines) + "\n"


def upstream_link(entry: Mapping[str, Any]) -> Optional[str]:
    st = entry.get("source_type")
    if st == "github_raw":
        return f"https://github.com/{entry['repo']}/blob/{entry.get('branch', 'main')}/{entry['path']}"
    if st == "github_release":
        return f"https://github.com/{entry['repo']}/releases/latest"
    if st == "url":
        return str(entry["url"])
    return None


def _ports_and_mounts(compose: Any) -> tuple:
    ports, mounts = [], []
    services = compose.get("services") if isinstance(compose, dict) else None
    for name, svc in (services or {}).items():
        if not isinstance(svc, dict):
            continue
        for p in svc.get("ports") or []:
            if isinstance(p, dict):
                p = f"{p.get('published', '')}:{p.get('target', '')}"
            ports.append((name, str(p)))
        for v in svc.get("volumes") or []:
            src = v.get("source", "") if isinstance(v, dict) else str(v).split(":", 1)[0]
            if isinstance(v, dict):
                v = f"{v.get('source', '')}:{v.get('target', '')}"
            if src.startswith((".", "/", "$", "~")) and "docker.sock" not in src and not src.startswith(("/proc", "/sys", "/var/run", "/var/lib/docker", "/dev")):
                mounts.append((name, str(v)))
    return ports, mounts


def render_service_block(key: str, entry: Mapping[str, Any], compose_text: str,
                         variables: List[Mapping[str, Any]], env_file: Optional[str]) -> str:
    try:
        compose = yaml.safe_load(compose_text) or {}
    except yaml.YAMLError:
        compose = {}
    ports, mounts = _ports_and_mounts(compose)
    out = [f"# {entry['name']}", "", entry["description"], ""]
    links = []
    if entry.get("homepage"):
        links.append(f"[Website]({entry['homepage']})")
    if entry.get("github"):
        links.append(f"[GitHub](https://github.com/{entry['github']})")
    if entry.get("docs"):
        links.append(f"[Docs]({entry['docs']})")
    up = upstream_link(entry)
    if up:
        links.append(f"[Upstream compose file]({up})")
    if links:
        out += ["Links: " + " · ".join(links), ""]

    out += ["## Quick start", "", "```bash", f"cd {key}"]
    if env_file == "generated":
        out.append("cp .env.example .env   # then edit .env")
    elif env_file == ".env":
        out.append("nano .env              # edit the example values first")
    elif env_file == "example.env":
        out.append("cp example.env .env    # then edit .env")
    elif env_file:
        out.append(f"nano {env_file}   # edit the example values first")
    out += ["docker compose up -d", "```", ""]
    if up:
        out += ["This file is pulled from upstream by `update-compose.sh`; local edits are overwritten.", ""]

    if ports:
        out += ["## Ports", "", "| Container | Host:Container |", "|---|---|"]
        out += [f"| {n} | `{p}` |" for n, p in ports]
        out.append("")
    if mounts:
        out += ["## Data", "", "| Container | Host path:Container path |", "|---|---|"]
        out += [f"| {n} | `{m}` |" for n, m in mounts]
        out.append("")
    if variables and env_file == "generated":
        out += ["## Settings", "", "Set these in `.env` (copy it from `.env.example`). Variables with a default work without a `.env` file.", "",
                "| Variable | Default | Notes |", "|---|---|---|"]
        for v in variables:
            default = "**required**" if v["required"] else (f"`{v['default']}`" if v["default"] not in (None, "") else "")
            out.append(f"| `{v['name']}` | {default} | {var_note(v['name'], v).replace('|', '/')} |")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def render_service_readme(current: Optional[str], block: str) -> str:
    generated = f"{GEN_START}\n<!-- Generated by _scripts/build_catalog.py from services.yaml and the compose file. Edit those, or write notes below the end marker. -->\n{block}{GEN_END}\n"
    if current is None:
        return generated
    if GEN_START in current and GEN_END in current:
        head, rest = current.split(GEN_START, 1)
        _, tail = rest.split(GEN_END, 1)
        return head + generated + tail.lstrip("\n").join(["\n", ""]) if tail.strip() else head + generated
    # Existing hand-written README: keep it as notes below the generated block.
    return generated + "\n## Notes\n\n" + current.lstrip()


def service_outputs(root: Path, services: Mapping[str, Mapping[str, Any]]) -> Dict[Path, str]:
    """Map each generated file path to its expected content."""
    outputs: Dict[Path, str] = {}
    for key, entry in services.items():
        cpath = compose_path(root, key, entry)
        if not cpath.is_file():
            continue
        text = cpath.read_text(encoding="utf-8")
        variables = compose_variables(text)
        service_dir = root / key
        own = own_env_file(service_dir)
        env_mode = own or ("generated" if variables else None)
        if env_mode == "generated":
            outputs[service_dir / ".env.example"] = render_env_example(entry, variables)
        readme = service_dir / "README.md"
        current = readme.read_text(encoding="utf-8") if readme.is_file() else None
        outputs[readme] = render_service_readme(current, render_service_block(key, entry, text, variables, env_mode))
    return outputs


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
    outputs = {readme_path: render_readme(readme_path.read_bytes().decode("utf-8"), services)}
    outputs.update(service_outputs(args.root, services))

    stale = [p for p, content in outputs.items()
             if not p.is_file() or p.read_bytes().decode("utf-8") != content]
    rel = lambda p: p.relative_to(args.root).as_posix()
    if args.check:
        if stale:
            print("Generated files are out of date (run python3 _scripts/build_catalog.py):", file=sys.stderr)
            for p in stale:
                print(f"  {rel(p)}", file=sys.stderr)
            return 1
        print(f"[catalog] PASS README.md and {len(outputs) - 1} service files match services.yaml ({len(services)} services)")
        return 0
    for p in stale:
        p.write_bytes(outputs[p].encode("utf-8"))
        print(f"wrote {rel(p)}")
    print(f"{len(stale)} file(s) updated, {len(outputs) - len(stale)} already up to date")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
