#!/usr/bin/env python3
"""Validate the MapGIS Desktop .NET skill structure and generated reference."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


EXPECTED_ASSEMBLIES = 12
EXPECTED_NAMESPACES = 42
EXPECTED_PAGES = 1487
SOURCE_NOTICE_TERMS = ("MapGIS Desktop API", "最终解释权归 MapGIS 方所有")
REQUIRED_FIELDS = {
    "assembly",
    "namespace",
    "kind",
    "name",
    "title",
    "source_url",
    "reference_path",
    "members_summary",
    "checksum",
}


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.S)
    if not match:
        raise AssertionError("SKILL.md must start with YAML frontmatter")
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def load_index(root: Path) -> list[dict[str, Any]]:
    index_path = root / "references" / "api-index.json"
    if not index_path.exists():
        raise AssertionError("references/api-index.json is missing")
    return json.loads(index_path.read_text(encoding="utf-8"))


def require_source_notice(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    missing = [term for term in SOURCE_NOTICE_TERMS if term not in text]
    if missing:
        raise AssertionError(f"{path.name} missing source notice terms: {', '.join(missing)}")


def require_members(index: list[dict[str, Any]], name: str, expected: list[str]) -> None:
    matches = [entry for entry in index if entry["name"] == name or entry["title"].startswith(name)]
    if not matches:
        raise AssertionError(f"{name} not found in index")
    text = " ".join(matches[0].get("members_summary", []))
    missing = [member for member in expected if member not in text]
    if missing:
        raise AssertionError(f"{name} missing expected members: {', '.join(missing)}")


def validate(args: argparse.Namespace) -> list[str]:
    root = repo_root()
    errors: list[str] = []

    try:
        frontmatter = parse_frontmatter(root / "SKILL.md")
        require_source_notice(root / "SKILL.md")
        if frontmatter.get("name") != "mapgis-desktop-dnet":
            errors.append("SKILL.md name must be mapgis-desktop-dnet")
        description = frontmatter.get("description", "")
        if not description.startswith("Use when"):
            errors.append("SKILL.md description must start with 'Use when'")
        if len(description) > 500:
            errors.append("SKILL.md description should stay under 500 characters")
    except Exception as exc:
        errors.append(str(exc))

    openai_yaml = root / "agents" / "openai.yaml"
    if not openai_yaml.exists():
        errors.append("agents/openai.yaml is missing")
    elif "$mapgis-desktop-dnet" not in openai_yaml.read_text(encoding="utf-8"):
        errors.append("agents/openai.yaml default_prompt must mention $mapgis-desktop-dnet")

    try:
        require_source_notice(root / "references" / "api-summary.md")
    except Exception as exc:
        errors.append(str(exc))

    try:
        index = load_index(root)
    except Exception as exc:
        errors.append(str(exc))
        index = []

    if index:
        assemblies = {entry.get("assembly") for entry in index}
        namespace_groups = {(entry.get("assembly"), entry.get("namespace")) for entry in index}
        if not args.relaxed_counts:
            if len(assemblies) != EXPECTED_ASSEMBLIES:
                errors.append(f"expected {EXPECTED_ASSEMBLIES} assemblies, got {len(assemblies)}")
            if len(namespace_groups) != EXPECTED_NAMESPACES:
                errors.append(f"expected {EXPECTED_NAMESPACES} namespace groups, got {len(namespace_groups)}")
            if len(index) != EXPECTED_PAGES:
                errors.append(f"expected {EXPECTED_PAGES} API pages, got {len(index)}")
        for pos, entry in enumerate(index):
            missing = REQUIRED_FIELDS - set(entry)
            if missing:
                errors.append(f"index entry {pos} missing fields: {', '.join(sorted(missing))}")
            reference = root / entry.get("reference_path", "")
            if not reference.exists():
                errors.append(f"reference path missing: {entry.get('reference_path')}")
            if not str(entry.get("source_url", "")).startswith("http://develop.smaryun.com:81/"):
                errors.append(f"unexpected source URL: {entry.get('source_url')}")
            checksum = str(entry.get("checksum", ""))
            if not re.fullmatch(r"[0-9a-f]{64}", checksum):
                errors.append(f"invalid checksum for {entry.get('title')}")
        try:
            require_members(index, "ICommand", ["OnClick", "OnCreate"])
            require_members(index, "MapControl", ["ActiveMap", "Display", "JumpTo", "PushFocusData"])
            require_members(index, "GeometryType", ["Point", "Lines", "Polygon", "Arc", "Unknown"])
        except AssertionError as exc:
            errors.append(str(exc))
        raw_html = list((root / "references").rglob("*.htm")) + list((root / "references").rglob("*.html"))
        if raw_html:
            errors.append("raw HTML files should not be stored under references/")

    for guide in [
        "plugin-development.md",
        "map-control.md",
        "data-and-geodatabase.md",
        "geometry-and-analysis.md",
        "ui-and-troubleshooting.md",
    ]:
        if not (root / "references" / "guides" / guide).exists():
            errors.append(f"missing guide: references/guides/{guide}")

    return errors


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--relaxed-counts", action="store_true", help="Skip exact API count checks")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    errors = validate(args)
    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
