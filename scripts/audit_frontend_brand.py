#!/usr/bin/env python3
"""Read-only audit for legacy brand labels in frontend source files."""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
import sys


DEFAULT_EXTENSIONS = (".css", ".html", ".js", ".jsx", ".mjs", ".ts", ".tsx", ".vue")
IGNORED_DIRECTORIES = {".git", ".next", ".nuxt", "build", "dist", "node_modules", "vendor"}
TECHNICAL_HINTS = (
    "DingTalk",
    "dingtalk",
    "JSAPI",
    "SDK",
    "UserID",
    "userId",
    "unionId",
    "CorpID",
    "AppKey",
    "provider",
    "robotCode",
)


@dataclass(frozen=True)
class Finding:
    category: str
    path: Path
    line_number: int
    line: str


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Audit frontend source for legacy brand labels without modifying files."
    )
    parser.add_argument("root", type=Path, help="Frontend source directory to scan")
    parser.add_argument("--legacy-label", default="钉钉", help="Legacy user-facing label")
    parser.add_argument("--brand-label", default="新网办公", help="Required user-facing brand label")
    parser.add_argument(
        "--extensions",
        default=",".join(DEFAULT_EXTENSIONS),
        help="Comma-separated file extensions to scan",
    )
    return parser.parse_args()


def iter_source_files(root: Path, extensions: set[str]):
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in extensions:
            continue
        if any(part in IGNORED_DIRECTORIES for part in path.relative_to(root).parts):
            continue
        yield path


def classify_line(line: str, brand_label: str) -> str:
    stripped = line.lstrip()
    is_comment = stripped.startswith(("//", "/*", "*", "<!--", "#"))
    if is_comment:
        if brand_label in line or "NNwork" in line:
            return "explanatory-comment"
        return "comment-review"
    if any(hint in line for hint in TECHNICAL_HINTS):
        return "technical-review"
    return "likely-user-copy"


def audit(root: Path, legacy_label: str, brand_label: str, extensions: set[str]) -> list[Finding]:
    findings: list[Finding] = []
    for path in iter_source_files(root, extensions):
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            print(f"[decode-review] {path}: not valid UTF-8", file=sys.stderr)
            continue
        for line_number, line in enumerate(lines, start=1):
            if legacy_label not in line:
                continue
            findings.append(
                Finding(
                    category=classify_line(line, brand_label),
                    path=path,
                    line_number=line_number,
                    line=line.strip(),
                )
            )
    return findings


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        print(f"error: frontend root is not a directory: {root}", file=sys.stderr)
        return 2

    extensions = {
        value if value.startswith(".") else f".{value}"
        for value in (item.strip().lower() for item in args.extensions.split(","))
        if value
    }
    findings = audit(root, args.legacy_label, args.brand_label, extensions)
    counts = Counter(item.category for item in findings)

    print(f"root: {root}")
    print(f"legacy label: {args.legacy_label}")
    print(f"brand label: {args.brand_label}")
    for item in findings:
        relative = item.path.relative_to(root)
        print(f"[{item.category}] {relative}:{item.line_number}: {item.line}")
    print("summary: " + ", ".join(f"{key}={counts[key]}" for key in sorted(counts)))

    blocking = counts["likely-user-copy"] + counts["technical-review"] + counts["comment-review"]
    return 1 if blocking else 0


if __name__ == "__main__":
    raise SystemExit(main())
