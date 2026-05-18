#!/usr/bin/env python3
"""Search the offline MapGIS Desktop .NET API reference."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


KIND_ALIASES = {
    "namespace": "namespace",
    "命名空间": "namespace",
    "class": "class",
    "类": "class",
    "interface": "interface",
    "接口": "interface",
    "delegate": "delegate",
    "委托": "delegate",
    "enum": "enum",
    "枚举": "enum",
    "struct": "struct",
    "结构体": "struct",
}


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_index(path: Path) -> list[dict[str, Any]]:
    return json.loads(path.read_text(encoding="utf-8"))


def normalize_kind(kind: str | None) -> str | None:
    if kind is None:
        return None
    key = kind.strip().lower()
    return KIND_ALIASES.get(key, KIND_ALIASES.get(kind.strip(), key))


def contains(value: str, query: str) -> bool:
    return query.casefold() in value.casefold()


def entry_text(entry: dict[str, Any]) -> str:
    return " ".join(
        [
            entry.get("assembly", ""),
            entry.get("namespace", ""),
            entry.get("kind", ""),
            entry.get("name", ""),
            entry.get("title", ""),
            entry.get("summary", ""),
            " ".join(entry.get("members_summary", [])),
        ]
    )


def read_reference_snippet(entry: dict[str, Any], terms: list[str], max_lines: int = 8) -> list[str]:
    path = repo_root() / entry["reference_path"]
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    heading = f"## {entry['title']}"

    def is_entry_heading(idx: int) -> bool:
        if not lines[idx].startswith("## "):
            return False
        lookahead = lines[idx + 1 : min(idx + 8, len(lines))]
        return any(line.startswith("- Kind:") for line in lookahead)

    start = next((idx for idx, line in enumerate(lines) if line.strip() == heading and is_entry_heading(idx)), 0)
    end = next((idx for idx in range(start + 1, len(lines)) if is_entry_heading(idx)), len(lines))
    section = lines[start:end]
    matches: list[str] = []
    for line in section:
        if any(term.casefold() in line.casefold() for term in terms):
            stripped = re.sub(r"\s+", " ", line).strip()
            if stripped and stripped not in matches:
                matches.append(stripped)
        if len(matches) >= max_lines:
            break
    return matches


def prioritize_members(members: list[str], terms: list[str], limit: int = 80) -> list[str]:
    if not terms:
        return members[:limit]
    preferred = []
    rest = []
    for member in members:
        if any(contains(member, term) for term in terms):
            preferred.append(member)
        else:
            rest.append(member)
    return (preferred + rest)[:limit]


def rank(entry: dict[str, Any], query: str) -> tuple[int, str]:
    q = query.casefold()
    name = entry.get("name", "").casefold()
    title = entry.get("title", "").casefold()
    namespace = entry.get("namespace", "").casefold()
    if name == q:
        score = 0
    elif title == q:
        score = 1
    elif name.startswith(q):
        score = 2
    elif title.startswith(q):
        score = 3
    elif q in name:
        score = 4
    elif q in namespace:
        score = 5
    else:
        score = 6
    return (score, entry.get("title", ""))


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="", help="Keyword, type name, or member name")
    parser.add_argument("--kind", help="Filter kind: namespace, class, interface, delegate, enum, struct")
    parser.add_argument("--namespace", help="Filter namespace substring")
    parser.add_argument("--assembly", help="Filter assembly substring")
    parser.add_argument("--member", action="append", default=[], help="Required member keyword; can be repeated")
    parser.add_argument("--index", default="references/api-index.json", help="Path to api-index.json")
    parser.add_argument("--limit", type=int, default=10, help="Maximum results")
    parser.add_argument("--show", action="store_true", help="Show matching lines from the reference markdown")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    index_path = Path(args.index)
    if not index_path.is_absolute():
        index_path = repo_root() / index_path
    entries = load_index(index_path)
    kind = normalize_kind(args.kind)
    terms = [term for term in [args.query, *args.member] if term]

    results = []
    for entry in entries:
        if kind and entry.get("kind") != kind:
            continue
        if args.namespace and not contains(entry.get("namespace", ""), args.namespace):
            continue
        if args.assembly and not contains(entry.get("assembly", ""), args.assembly):
            continue
        if args.query and not contains(entry_text(entry), args.query):
            continue
        members = " ".join(entry.get("members_summary", []))
        if any(not contains(members, member) for member in args.member):
            continue
        results.append(entry)

    if args.query:
        results.sort(key=lambda item: rank(item, args.query))
    else:
        results.sort(key=lambda item: (item.get("assembly", ""), item.get("namespace", ""), item.get("name", "")))

    print(f"Found {len(results)} result(s). Showing {min(len(results), args.limit)}.")
    for entry in results[: args.limit]:
        member_terms = args.member or ([args.query] if args.query else [])
        display_members = prioritize_members(entry.get("members_summary", []), member_terms)
        members = ", ".join(display_members)
        print()
        print(f"{entry['title']} [{entry['kind']}]")
        print(f"  assembly: {entry['assembly']}")
        print(f"  namespace: {entry['namespace']}")
        print(f"  reference: {entry['reference_path']}")
        print(f"  source: {entry['source_url']}")
        if entry.get("summary"):
            print(f"  summary: {entry['summary']}")
        if members:
            print(f"  members_summary: {members}")
        if args.member:
            matched_members = [
                member
                for member in entry.get("members_summary", [])
                if any(contains(member, term) for term in args.member)
            ]
            print(f"  matched_members: {', '.join(matched_members)}")
        if args.show and terms:
            snippets = read_reference_snippet(entry, args.member or terms)
            for snippet in snippets:
                print(f"  match: {snippet[:240]}")

    return 0 if results else 1


if __name__ == "__main__":
    raise SystemExit(main())
