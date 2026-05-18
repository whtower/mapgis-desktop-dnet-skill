#!/usr/bin/env python3
"""Build the offline MapGIS Desktop .NET API reference for this skill."""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any


DEFAULT_SOURCE = "http://develop.smaryun.com:81/API/DesktopAPI/MapGISDesktopDNETAPI/index.html"
SOURCE_NOTICE = (
    "本 Skill 根据公开的 MapGIS Desktop API 文档整理生成，用于辅助 MapGIS 桌面端 .NET "
    "二次开发中的资料检索、接口定位和开发说明。MapGIS、MapGIS Desktop API 及相关接口、"
    "示例、文档内容的权利归其权利人所有；若本 Skill 中的整理内容与 MapGIS 官方发布内容"
    "不一致，以 MapGIS 官方文档为准。相关 API 与官方文档的最终解释权归 MapGIS 方所有。"
)
KIND_BY_PREFIX = {
    "0": "namespace",
    "1": "class",
    "2": "interface",
    "3": "delegate",
    "4": "enum",
    "5": "struct",
}
KIND_LABEL = {
    "namespace": "命名空间",
    "class": "类",
    "interface": "接口",
    "delegate": "委托",
    "enum": "枚举",
    "struct": "结构体",
}
SUFFIXES = ("命名空间", "结构体", "接口", "委托", "枚举", "类")


@dataclass(frozen=True)
class Page:
    assembly: str
    namespace: str
    filename: str
    kind: str
    name: str
    title: str
    source_url: str


def request_bytes(url: str, timeout: int, retries: int = 6) -> bytes:
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "MapGIS.SKILL reference builder"})
            with urllib.request.urlopen(req, timeout=timeout) as response:
                data = response.read()
                if getattr(response, "status", 200) >= 400:
                    raise urllib.error.HTTPError(
                        url,
                        response.status,
                        response.reason,
                        response.headers,
                        None,
                    )
                return data
        except Exception as exc:  # pragma: no cover - exercised by live network failures
            last_error = exc
            if attempt < retries:
                time.sleep(0.4 * attempt)
    assert last_error is not None
    raise last_error


def decode_html(raw: bytes) -> str:
    for encoding in ("gb18030", "utf-8-sig", "utf-8"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw.decode("gb18030", errors="replace")


def base_url_from_source(source: str) -> str:
    if source.endswith("/"):
        return source
    return source.rsplit("/", 1)[0] + "/"


def parse_catalog(base_url: str, timeout: int) -> list[Page]:
    raw = request_bytes(urllib.parse.urljoin(base_url, "ashx/getName.ashx"), timeout)
    data = json.loads(raw.decode("utf-8-sig"))
    pages: list[Page] = []
    for program_set in data["programSet"]:
        assembly = program_set["name"]
        for namespace_node in program_set["children"]:
            namespace = namespace_node["name"].replace("Config1", "Config")
            source_namespace = namespace_node["name"]
            for child in namespace_node["children"]:
                filename = child["name"]
                kind = KIND_BY_PREFIX.get(filename.split("-", 1)[0], "unknown")
                name = infer_name(filename, kind, namespace)
                title = f"{name}{KIND_LABEL.get(kind, '')}" if kind != "namespace" else f"{name}命名空间"
                url = page_url(base_url, assembly, source_namespace, filename)
                pages.append(Page(assembly, namespace, filename, kind, name, title, url))
    return pages


def page_url(base_url: str, assembly: str, namespace: str, filename: str) -> str:
    # The original single-page viewer calls filename.replace(' ', '') before loading pages.
    clean_filename = filename.replace(" ", "")
    return urllib.parse.urljoin(
        base_url,
        "data/"
        + "/".join(
            urllib.parse.quote(part, safe="")
            for part in (assembly, namespace, clean_filename)
        ),
    )


def page_url_candidates(page: Page) -> list[str]:
    parent = page.source_url.rsplit("/", 1)[0]
    original_filename = urllib.parse.quote(page.filename, safe="")
    urls = [page.source_url, f"{parent}/{original_filename}"]
    return list(dict.fromkeys(urls))


def infer_name(filename: str, kind: str, namespace: str) -> str:
    stem = re.sub(r"\.html?$", "", filename, flags=re.IGNORECASE).strip()
    stem = re.sub(r"^\d+-", "", stem).strip()
    for suffix in SUFFIXES:
        if stem.endswith(suffix):
            stem = stem[: -len(suffix)].strip()
            break
    stem = stem.replace(" ", "")
    return namespace if kind == "namespace" else stem


def fallback_html_to_markdown(source_html: str) -> str:
    text = re.sub(r"(?is)<(script|style|xml)[^>]*>.*?</\1>", "\n", source_html)
    text = re.sub(r"(?i)</(h[1-6]|p|tr|div|table)>", "\n", text)
    text = re.sub(r"(?i)<br\s*/?>", "\n", text)
    text = re.sub(r"(?i)</t[dh]>", " | ", text)
    text = re.sub(r"(?s)<[^>]+>", "", text)
    text = html.unescape(text)
    return normalize_markdown(text)


def cell_text(element: Any) -> str:
    text = " ".join(part.strip() for part in element.itertext() if part.strip())
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def table_to_markdown(element: Any) -> list[str]:
    rows: list[list[str]] = []
    for tr in element.xpath(".//tr"):
        cells = [cell_text(cell) for cell in tr.xpath("./th|./td")]
        if any(cells):
            rows.append(cells)
    if not rows:
        return []
    width = max(len(row) for row in rows)
    rows = [row + [""] * (width - len(row)) for row in rows]
    header = rows[0]
    lines = [
        "| " + " | ".join(header) + " |",
        "| " + " | ".join("---" for _ in header) + " |",
    ]
    for row in rows[1:]:
        lines.append("| " + " | ".join(row) + " |")
    return lines


def lxml_html_to_markdown(source_html: str) -> str:
    try:
        from lxml import html as lxml_html
    except Exception:
        return fallback_html_to_markdown(source_html)

    document = lxml_html.fromstring(source_html)
    for bad in document.xpath("//head|//script|//style|//xml"):
        bad.drop_tree()

    parts: list[str] = []

    def emit(line: str = "") -> None:
        if line:
            parts.append(line)
        elif parts and parts[-1]:
            parts.append("")

    def walk(element: Any) -> None:
        for child in element:
            tag = str(child.tag).lower()
            if tag in {"script", "style", "xml"}:
                continue
            if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
                text = cell_text(child)
                if text:
                    level = min(int(tag[1]), 6)
                    emit("#" * level + " " + text)
                    emit()
                continue
            if tag == "p":
                text = cell_text(child)
                if text:
                    emit(text)
                    emit()
                continue
            if tag == "table":
                table_lines = table_to_markdown(child)
                if table_lines:
                    parts.extend(table_lines)
                    emit()
                continue
            walk(child)

    body = document.find("body")
    walk(body if body is not None else document)
    return normalize_markdown("\n".join(parts))


def pandoc_html_to_markdown(source_html: str) -> str:
    if shutil.which("pandoc"):
        result = subprocess.run(
            ["pandoc", "-f", "html", "-t", "gfm", "--wrap=none"],
            input=source_html.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        if result.returncode == 0 and result.stdout.strip():
            return normalize_markdown(result.stdout.decode("utf-8", errors="replace"))
    return fallback_html_to_markdown(source_html)


def html_to_markdown(source_html: str, converter: str) -> str:
    if converter == "pandoc":
        return pandoc_html_to_markdown(source_html)
    if converter == "auto" and shutil.which("pandoc"):
        return pandoc_html_to_markdown(source_html)
    return lxml_html_to_markdown(source_html)


def normalize_markdown(markdown: str) -> str:
    markdown = markdown.replace("\ufeff", "")
    markdown = markdown.replace("\u00a0", " ")
    markdown = re.sub(r"[ \t]+\n", "\n", markdown)
    markdown = re.sub(r"\n{3,}", "\n\n", markdown)
    lines = [line.rstrip() for line in markdown.splitlines()]
    return "\n".join(lines).strip() + "\n"


def slug_path(value: str) -> str:
    value = value.replace("/", "_").replace("\\", "_").replace(":", "_")
    value = re.sub(r"\s+", "", value)
    return value


def extract_summary(markdown: str, title: str) -> str:
    for line in markdown.splitlines():
        stripped = line.strip(" #|\t")
        if not stripped or stripped == title:
            continue
        if re.fullmatch(r"[-:| ]+", stripped):
            continue
        return stripped[:180]
    return ""


def extract_members(markdown: str, title: str) -> list[str]:
    tokens = set()
    title_name = re.sub(r"(命名空间|结构体|接口|委托|枚举|类)$", "", title).strip()
    for token in re.findall(r"\b[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)?\b", markdown):
        if len(token) < 2:
            continue
        if token.lower() in {"public", "private", "protected", "static", "string", "double", "bool", "true", "false", "return", "null", "void", "class", "enum", "interface", "object"}:
            continue
        if token == title_name:
            continue
        tokens.add(token)
    return sorted(tokens, key=lambda token: (token.lower(), token))[:180]


def namespace_output_path(out_dir: Path, assembly: str, namespace: str) -> Path:
    return out_dir / "api" / slug_path(assembly) / f"{slug_path(namespace)}.md"


def cache_path(cache_dir: Path | None, page: Page) -> Path | None:
    if cache_dir is None:
        return None
    key = hashlib.sha1(page.source_url.encode("utf-8")).hexdigest()
    return cache_dir / f"{key}.json"


def fetch_page(page: Page, timeout: int, converter: str, cache_dir: Path | None) -> tuple[Page, str, str, str, str]:
    page_cache = cache_path(cache_dir, page)
    if page_cache and page_cache.exists():
        cached = json.loads(page_cache.read_text(encoding="utf-8"))
        return (
            page,
            cached["markdown"],
            cached["checksum"],
            cached["raw_checksum"],
            cached["actual_url"],
        )

    errors: list[str] = []
    actual_url = page.source_url
    raw: bytes | None = None
    for candidate in page_url_candidates(page):
        try:
            raw = request_bytes(candidate, timeout)
            actual_url = candidate
            break
        except urllib.error.HTTPError as exc:
            errors.append(f"{candidate}: HTTP {exc.code}")
            if exc.code != 404:
                raise
        except Exception as exc:
            errors.append(f"{candidate}: {exc}")
            raise
    if raw is None:
        raise RuntimeError("; ".join(errors))
    source_html = decode_html(raw)
    markdown = html_to_markdown(source_html, converter)
    checksum = hashlib.sha256(markdown.encode("utf-8")).hexdigest()
    raw_checksum = hashlib.sha256(raw).hexdigest()
    if page_cache:
        page_cache.parent.mkdir(parents=True, exist_ok=True)
        tmp = page_cache.with_suffix(".tmp")
        tmp.write_text(
            json.dumps(
                {
                    "actual_url": actual_url,
                    "markdown": markdown,
                    "checksum": checksum,
                    "raw_checksum": raw_checksum,
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        tmp.replace(page_cache)
    return page, markdown, checksum, raw_checksum, actual_url


def write_reference(out_dir: Path, pages: list[Page], fetched: dict[str, tuple[str, str, str, str]], source: str) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str], list[Page]] = {}
    for page in pages:
        grouped.setdefault((page.assembly, page.namespace), []).append(page)

    index: list[dict[str, Any]] = []
    generated_at = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    for (assembly, namespace), ns_pages in grouped.items():
        output_path = namespace_output_path(out_dir, assembly, namespace)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        parts = [
            f"# {namespace}",
            "",
            f"- Assembly: `{assembly}`",
            f"- Source catalog: {source}",
            f"- Generated at: `{generated_at}`",
            "",
        ]
        for page in ns_pages:
            markdown, checksum, raw_checksum, actual_url = fetched[page.source_url]
            summary = extract_summary(markdown, page.title)
            members = extract_members(markdown, page.title)
            parts.extend(
                [
                    f"## {page.title}",
                    "",
                    f"- Kind: `{page.kind}`",
                    f"- API name: `{page.name}`",
                    f"- Source: {actual_url}",
                    f"- Content checksum: `{checksum}`",
                    "",
                    markdown.strip(),
                    "",
                ]
            )
            index.append(
                {
                    "assembly": assembly,
                    "namespace": namespace,
                    "kind": page.kind,
                    "name": page.name,
                    "title": page.title,
                    "source_url": actual_url,
                    "reference_path": str(output_path.relative_to(out_dir.parent)),
                    "members_summary": members,
                    "summary": summary,
                    "checksum": checksum,
                    "raw_checksum": raw_checksum,
                }
            )
        output_path.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")

    return index


def write_catalog_files(out_dir: Path, index: list[dict[str, Any]], source: str) -> None:
    index_path = out_dir / "api-index.json"
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    assemblies = sorted({item["assembly"] for item in index})
    namespaces = sorted({item["namespace"] for item in index})
    namespace_groups = sorted({(item["assembly"], item["namespace"]) for item in index})
    kinds: dict[str, int] = {}
    for item in index:
        kinds[item["kind"]] = kinds.get(item["kind"], 0) + 1
    lines = [
        "# MapGIS Desktop .NET API Index",
        "",
        "## Source Notice",
        "",
        SOURCE_NOTICE,
        "",
        f"- Source: {source}",
        f"- Assemblies: {len(assemblies)}",
        f"- Namespace groups: {len(namespace_groups)}",
        f"- Unique namespace names: {len(namespaces)}",
        f"- Pages: {len(index)}",
        f"- Kinds: {', '.join(f'{key}={value}' for key, value in sorted(kinds.items()))}",
        "",
        "Use `python3 scripts/search_api.py <keyword>` to query this offline reference.",
        "",
        "## Assemblies",
        "",
    ]
    for assembly in assemblies:
        count = sum(1 for item in index if item["assembly"] == assembly)
        lines.append(f"- `{assembly}`: {count} pages")
    (out_dir / "api-summary.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default=DEFAULT_SOURCE, help="MapGIS Desktop API index URL")
    parser.add_argument("--out", default="references", help="Output directory")
    parser.add_argument("--timeout", type=int, default=40, help="Network timeout in seconds")
    parser.add_argument("--workers", type=int, default=8, help="Concurrent page fetchers")
    parser.add_argument("--limit", type=int, default=0, help="Fetch only the first N pages, for debugging")
    parser.add_argument("--cache-dir", default=".cache/build-reference", help="Per-page markdown cache directory")
    parser.add_argument(
        "--converter",
        choices=("fast", "pandoc", "auto"),
        default="fast",
        help="HTML conversion mode. 'fast' uses the built-in lxml parser.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    source = args.source
    base_url = base_url_from_source(source)
    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "api").mkdir(parents=True, exist_ok=True)
    cache_dir = Path(args.cache_dir).resolve() if args.cache_dir else None
    if cache_dir:
        cache_dir.mkdir(parents=True, exist_ok=True)

    pages = parse_catalog(base_url, args.timeout)
    if args.limit:
        pages = pages[: args.limit]

    fetched: dict[str, tuple[str, str, str, str]] = {}
    errors: list[str] = []
    print(f"Fetching {len(pages)} MapGIS API pages from {base_url}", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
        future_to_page = {
            executor.submit(fetch_page, page, args.timeout, args.converter, cache_dir): page
            for page in pages
        }
        for count, future in enumerate(concurrent.futures.as_completed(future_to_page), 1):
            page = future_to_page[future]
            try:
                fetched_page, markdown, checksum, raw_checksum, actual_url = future.result()
                fetched[fetched_page.source_url] = (markdown, checksum, raw_checksum, actual_url)
            except Exception as exc:  # pragma: no cover - exercised by live network failures
                errors.append(f"{page.source_url}: {exc}")
            if count % 100 == 0 or count == len(pages):
                print(f"  fetched {count}/{len(pages)}", flush=True)

    if errors:
        error_path = out_dir / "fetch-errors.txt"
        error_path.write_text("\n".join(errors) + "\n", encoding="utf-8")
        print(f"Failed to fetch {len(errors)} pages. See {error_path}", file=sys.stderr)
        return 1

    index = write_reference(out_dir, pages, fetched, source)
    write_catalog_files(out_dir, index, source)
    print(f"Wrote {len(index)} API entries to {out_dir}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
