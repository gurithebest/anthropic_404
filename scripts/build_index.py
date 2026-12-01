#!/usr/bin/env python3
"""Build poems.json, ALL_POEMS.md, and the README.md index from poems/**/*.md."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POEMS_DIR = ROOT / "poems"
README_PATH = ROOT / "README.md"
ANTHOLOGY_PATH = ROOT / "ALL_POEMS.md"
JSON_PATH = ROOT / "poems.json"

FAMILY_ORDER = ["fable", "opus", "sonnet", "haiku"]
START_MARKER = "<!-- POEMS:START -->"
END_MARKER = "<!-- POEMS:END -->"


def version_key(version: str) -> tuple[int, ...]:
    """Parse dotted version strings like '3.5' or '5.2' for numeric sorting."""
    parts = re.findall(r"\d+", version)
    return tuple(int(p) for p in parts) if parts else (0,)


def family_key(family: str) -> tuple[int, str]:
    """Sort known Claude model families first, followed by any new families."""
    if family in FAMILY_ORDER:
        return (FAMILY_ORDER.index(family), family)
    return (len(FAMILY_ORDER), family)


def parse_frontmatter(raw: str, path: Path) -> tuple[dict, str]:
    """Parse simple YAML frontmatter delimited by --- lines."""
    if not raw.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    end = raw.find("\n---\n", 4)
    if end == -1:
        raise ValueError(f"{path}: unterminated YAML frontmatter")

    meta: dict = {}
    for line in raw[4:end].splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"{path}: invalid frontmatter line: {line!r}")
        k, v = line.split(":", 1)
        k = k.strip()
        v = v.strip()
        meta[k] = json.loads(v) if v.startswith(('"', "[")) else v

    body = raw[end + 5 :].lstrip("\n")
    return meta, body


def parse_poem_body(body: str) -> list[list[str]]:
    """Extract poem stanzas from Markdown body after the title and byline."""
    lines = body.splitlines()
    idx = 0
    if idx < len(lines) and lines[idx].startswith("# "):
        idx += 1
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    if idx < len(lines) and lines[idx].startswith("*By ") and lines[idx].endswith("*"):
        idx += 1
    while idx < len(lines) and not lines[idx].strip():
        idx += 1

    poem_block = "\n".join(lines[idx:]).strip()
    if not poem_block:
        return []

    stanzas: list[list[str]] = []
    for raw_stanza in re.split(r"\n\s*\n", poem_block):
        stanza_lines = [ln.rstrip(" ") for ln in raw_stanza.splitlines() if ln.strip()]
        if stanza_lines:
            stanzas.append(stanza_lines)
    return stanzas


def load_poems() -> list[dict]:
    """Load and validate all poem Markdown files under poems/."""
    poems: list[dict] = []
    for md_path in sorted(POEMS_DIR.glob("*/*/*.md")):
        rel_parts = md_path.relative_to(POEMS_DIR).parts
        if len(rel_parts) != 3:
            continue
        dir_family, dir_version, filename = rel_parts
        meta, body = parse_frontmatter(md_path.read_text(encoding="utf-8"), md_path)

        family = str(meta.get("family", dir_family))
        version = str(meta.get("version", dir_version))
        title = str(meta["title"])
        model = str(meta["model"])
        aliases = meta.get("aliases") or [model]
        status = str(meta.get("status", "live"))
        first_seen = str(meta.get("first_seen", ""))
        last_seen = str(meta.get("last_seen", ""))
        stanzas = parse_poem_body(body)

        slug_match = re.match(r"^\d+-(.+)\.md$", filename)
        slug = slug_match.group(1) if slug_match else md_path.stem

        poems.append(
            {
                "title": title,
                "slug": slug,
                "model": model,
                "aliases": aliases,
                "family": family,
                "version": version,
                "status": status,
                "first_seen": first_seen,
                "last_seen": last_seen,
                "file": md_path.relative_to(ROOT).as_posix(),
                "stanzas": stanzas,
                "text": "\n\n".join("\n".join(st) for st in stanzas),
            }
        )

    poems.sort(
        key=lambda p: (
            family_key(p["family"]),
            version_key(p["version"]),
            p["file"],
        )
    )
    return poems


def build_json_payload(poems: list[dict]) -> str:
    """Build the formatted poems.json document."""
    grouped: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for p in poems:
        grouped[p["family"]][p["version"]].append(p)

    families_out = {}
    for fam in sorted(grouped, key=family_key):
        versions_out = {}
        for ver in sorted(grouped[fam], key=version_key):
            plist = grouped[fam][ver]
            statuses = sorted({p["status"] for p in plist})
            aliases: list[str] = []
            for p in plist:
                for a in p["aliases"]:
                    if a not in aliases:
                        aliases.append(a)
            versions_out[ver] = {
                "model": plist[0]["model"],
                "aliases": aliases,
                "status": statuses[0] if len(statuses) == 1 else "mixed",
                "count": len(plist),
                "first_seen": min((p["first_seen"] for p in plist if p["first_seen"]), default=""),
                "last_seen": max((p["last_seen"] for p in plist if p["last_seen"]), default=""),
                "poems": plist,
            }
        families_out[fam] = {
            "total": sum(v["count"] for v in versions_out.values()),
            "versions": versions_out,
        }

    live_count = sum(1 for p in poems if p["status"] == "live")
    retired_count = sum(1 for p in poems if p["status"] == "retired")

    payload = {
        "total_poems": len(poems),
        "live_poems": live_count,
        "retired_poems": retired_count,
        "families": families_out,
    }
    return json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


def build_anthology(poems: list[dict]) -> str:
    """Build the formatted ALL_POEMS.md anthology."""
    grouped: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for p in poems:
        grouped[p["family"]][p["version"]].append(p)

    live_count = sum(1 for p in poems if p["status"] == "live")
    retired_count = sum(1 for p in poems if p["status"] == "retired")

    lines = [
        "# Anthropic 404 Poems — Complete Anthology",
        "",
        f"Collection of **{len(poems)}** unique 404 poems (**{live_count}** currently live, **{retired_count}** retired) from `anthropic.com`.",
        "",
    ]

    for fam in sorted(grouped, key=family_key):
        lines.append(f"## Claude {fam.capitalize()}")
        lines.append("")
        for ver in sorted(grouped[fam], key=version_key, reverse=True):
            plist = grouped[fam][ver]
            label = " / ".join(dict.fromkeys(a for p in plist for a in p["aliases"]))
            status = plist[0]["status"]
            lines.append(f"### {label} (`{fam}/{ver}`, {status}) — {len(plist)} poem{'s' if len(plist) != 1 else ''}")
            lines.append("")
            for idx, p in enumerate(plist, 1):
                lines.append(f"#### {idx}. {p['title']}")
                lines.append("")
                lines.append("\n\n".join("  \n".join(st) for st in p["stanzas"]))
                lines.append("")
                lines.append("---")
                lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def build_readme_index(poems: list[dict]) -> str:
    """Build the generated Markdown index block for README.md."""
    grouped: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for p in poems:
        grouped[p["family"]][p["version"]].append(p)

    live_count = sum(1 for p in poems if p["status"] == "live")
    retired_count = sum(1 for p in poems if p["status"] == "retired")

    lines = [
        f"Total indexed poems: **{len(poems)}** (**{live_count}** live, **{retired_count}** retired).",
        "",
        "| Model | Family / Version | Status | Count | Observed Period | Directory |",
        "| :--- | :--- | :--- | ---: | :--- | :--- |",
    ]

    for fam in sorted(grouped, key=family_key):
        for ver in sorted(grouped[fam], key=version_key, reverse=True):
            plist = grouped[fam][ver]
            label = " / ".join(dict.fromkeys(a for p in plist for a in p["aliases"]))
            status = plist[0]["status"]
            first = min((p["first_seen"] for p in plist if p["first_seen"]), default="")
            last = max((p["last_seen"] for p in plist if p["last_seen"]), default="")
            period = first if first == last else f"{first} to {last}"
            lines.append(
                f"| {label} | `{fam}/{ver}` | `{status}` | {len(plist)} | {period} | [`poems/{fam}/{ver}/`](poems/{fam}/{ver}/) |"
            )

    lines.append("")
    for fam in sorted(grouped, key=family_key):
        lines.append(f"### Claude {fam.capitalize()}")
        lines.append("")
        for ver in sorted(grouped[fam], key=version_key, reverse=True):
            plist = grouped[fam][ver]
            label = " / ".join(dict.fromkeys(a for p in plist for a in p["aliases"]))
            status = plist[0]["status"]
            lines.append(f"#### {label} (`{status}`)")
            lines.append("")
            for idx, p in enumerate(plist, 1):
                lines.append(f"{idx}. [{p['title']}]({p['file']})")
            lines.append("")

    return "\n".join(lines).rstrip()


def update_readme(index_block: str) -> str:
    """Replace the generated block inside README.md."""
    current = README_PATH.read_text(encoding="utf-8")
    if START_MARKER not in current or END_MARKER not in current:
        raise ValueError(f"{README_PATH} must contain {START_MARKER} and {END_MARKER}")
    before = current.split(START_MARKER, 1)[0]
    after = current.split(END_MARKER, 1)[1]
    return f"{before}{START_MARKER}\n{index_block}\n{END_MARKER}{after}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify generated files are up to date without writing.")
    args = parser.parse_args()

    poems = load_poems()
    outputs = {
        JSON_PATH: build_json_payload(poems),
        ANTHOLOGY_PATH: build_anthology(poems),
        README_PATH: update_readme(build_readme_index(poems)),
    }

    if args.check:
        stale = [p.name for p, content in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != content]
        if stale:
            print(f"Out-of-date generated files: {', '.join(stale)}", file=sys.stderr)
            return 1
        print(f"All generated files are up to date ({len(poems)} poems).")
        return 0

    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
    print(f"Indexed {len(poems)} poems into poems.json, ALL_POEMS.md, and README.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
