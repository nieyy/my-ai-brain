#!/usr/bin/env python3
"""Validate the My AI Brain artifact structure.

The checks are intentionally lightweight: they prevent common placement,
naming, and staging mistakes without imposing project-specific workflows.
"""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT_ALLOWED_DIRS = {".git", "docs", "logs", "patches", "scripts"}
ROOT_REQUIRED_DIRS = {"docs", "logs", "patches", "scripts"}
ROOT_ALLOWED_FILES = {".gitignore", "AGENTS.md", "CLAUDE.md", "README.md"}

BANNED_TOP_LEVEL_DIRS = {
    "artifacts",
    "imports",
    "implementation",
    "misc",
    "outputs",
    "records",
    "state",
    "tmp",
}

DOCS_ALLOWED_DIRS = {
    "code-walkthroughs",
    "designs",
    "postmortems",
    "rca",
    "research",
    "reviews",
    "roadmaps",
    "runbooks",
    "selections",
    "templates",
    "test-plans",
    "test-reports",
    "user-guides",
}
DOCS_REQUIRED_DIRS = DOCS_ALLOWED_DIRS
DOCS_WITH_ASSETS = DOCS_ALLOWED_DIRS - {"templates"}
ASSET_EXTENSIONS = {".gif", ".jpeg", ".jpg", ".png", ".svg", ".webp"}

DATED_DOCUMENT_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}-[a-z0-9][a-z0-9-]*-(?:en|zh)\.md$"
)
RUNBOOK_RE = re.compile(r"^[a-z0-9][a-z0-9-]*(?:-(?:en|zh))?\.md$")
TEMPLATE_RE = re.compile(r"^[a-z0-9][a-z0-9-]*-template-(?:en|zh)\.md$")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
LINK_RE = re.compile(r'\[[^\]\n]*\]\((<[^>\n]+>|[^\s)]+)(?:\s+"[^"]*")?\)')

RAW_SUFFIXES = (
    ".tar", ".tar.gz", ".tar.bz2", ".tar.xz", ".tar.zst", ".tgz", ".zip",
    ".pid", ".tmp", ".pyc",
)
RAW_LOG = re.compile(r"\.(?:log|err|out|stdout|stderr)(?:\.\d+)?(?:\.gz|\.xz|\.zst|\.bz2)?\Z")
PERF_DATA = re.compile(r"perf(?:[-_.][\w.-]+)?\.data(?:\.old)?")
FILE_PART = re.compile(r"\.part-\d+(?:\.|\Z)")
MAX_STAGED_FILE_BYTES = 5 * 1024 * 1024
SENSITIVE_NAME_PARTS = {"credential", "password", "passwd", "secret", "token"}
IGNORED_TOP_LEVEL_FILE_SUFFIXES = {".bak", ".swp", ".tmp"}


def staged_files() -> list[str]:
    """Keep non-ASCII names and embedded newlines intact."""
    output = subprocess.check_output(
        ["git", "diff", "--cached", "--name-only", "-z", "--diff-filter=ACMRT"]
    )
    return [os.fsdecode(path) for path in output.split(b"\0") if path]


def is_raw_evidence(name: str) -> bool:
    name = name.lower()
    return (
        name.endswith(RAW_SUFFIXES)
        or name == "driver-events.jsonl"
        or RAW_LOG.search(name) is not None
        or PERF_DATA.fullmatch(name) is not None
        or FILE_PART.search(name) is not None
    )


def validate_root(root: Path, errors: list[str], warnings: list[str]) -> None:
    present_dirs = {path.name for path in root.iterdir() if path.is_dir()}
    for name in sorted(ROOT_REQUIRED_DIRS - present_dirs):
        errors.append(f"missing required top-level directory: {name}/")

    for child in root.iterdir():
        name = child.name
        if child.is_dir():
            if name in BANNED_TOP_LEVEL_DIRS:
                errors.append(f"banned top-level directory exists: {name}/")
            elif name not in ROOT_ALLOWED_DIRS:
                errors.append(f"unknown top-level directory: {name}/")
        elif name in {"README.md", "CLAUDE.md"} and child.is_file():
            validate_links(root, child, errors)
        elif (
            child.is_file()
            and name not in ROOT_ALLOWED_FILES
            and not any(name.endswith(suffix) for suffix in IGNORED_TOP_LEVEL_FILE_SUFFIXES)
        ):
            warnings.append(f"unexpected top-level file: {name}")


def validate_links(root: Path, path: Path, errors: list[str]) -> None:
    """Check inline Markdown link and image paths, not examples or anchors."""
    content = path.read_text(encoding="utf-8")
    content = re.sub(r"<!--.*?-->", lambda m: "\n" * m[0].count("\n"), content, flags=re.S)
    fence = ""
    repo = root.resolve()
    for number, line in enumerate(content.splitlines(), 1):
        if fence:
            if line.strip().startswith(fence) and not line.strip().rstrip(fence[0]):
                fence = ""
            continue
        marker = FENCE_RE.match(line)
        if marker:
            fence = marker[1]
            continue
        line = re.sub(r"(`+).*?\1", "", line)
        for target in LINK_RE.findall(line):
            url = urlsplit(target.strip("<>"))
            if url.scheme or url.netloc or not url.path:
                continue
            dest = unquote(url.path)
            if "YYYY-MM-DD" in dest or "{" in dest or dest == "...":
                continue
            resolved = (path.parent / dest).resolve()
            if (
                Path(dest).is_absolute()
                or (resolved != repo and repo not in resolved.parents)
                or not resolved.exists()
            ):
                errors.append(f"{path.relative_to(root)}:{number}: invalid local link: {dest}")


def validate_docs(root: Path, errors: list[str], warnings: list[str]) -> None:
    docs = root / "docs"
    if not docs.is_dir():
        return

    present_dirs = {path.name for path in docs.iterdir() if path.is_dir()}
    for name in sorted(DOCS_REQUIRED_DIRS - present_dirs):
        errors.append(f"missing required docs directory: docs/{name}/")

    for child in docs.iterdir():
        if child.is_dir() and child.name not in DOCS_ALLOWED_DIRS:
            errors.append(f"unknown docs directory: docs/{child.name}/")
        elif child.is_file() and child.name != ".gitkeep":
            errors.append(f"file must be placed in a docs category: docs/{child.name}")

    naming_rules = {
        "runbooks": RUNBOOK_RE,
        "templates": TEMPLATE_RE,
    }
    for category in sorted(DOCS_ALLOWED_DIRS):
        category_path = docs / category
        if not category_path.is_dir():
            continue
        pattern = naming_rules.get(category, DATED_DOCUMENT_RE)
        for path in category_path.iterdir():
            if path.is_dir():
                if category not in DOCS_WITH_ASSETS or path.name != "assets":
                    errors.append(
                        f"unexpected nested directory: docs/{category}/{path.name}/"
                    )
                    continue
                for asset in path.iterdir():
                    if asset.is_dir():
                        errors.append(
                            f"unexpected nested asset directory: "
                            f"docs/{category}/{path.name}/{asset.name}/"
                        )
                    elif asset.suffix.lower() not in ASSET_EXTENSIONS:
                        errors.append(
                            f"unsupported asset file: "
                            f"docs/{category}/{path.name}/{asset.name}"
                        )
                continue
            if path.name == ".gitkeep":
                continue
            if not pattern.fullmatch(path.name):
                warnings.append(f"non-standard document name: docs/{category}/{path.name}")
            elif category == "templates":
                stem, language = path.stem.rsplit("-", 1)
                other = "en" if language == "zh" else "zh"
                pair = category_path / f"{stem}-{other}.md"
                if not pair.is_file():
                    errors.append(f"missing template translation: docs/templates/{pair.name}")
            if category in ("runbooks", "templates") and path.suffix == ".md":
                validate_links(root, path, errors)


def validate_staged(root: Path, errors: list[str]) -> None:
    try:
        paths = staged_files()
    except (OSError, subprocess.CalledProcessError) as exc:
        errors.append(f"cannot inspect staged files: {exc}")
        return

    for path in paths:
        parts = Path(path).parts
        if not parts:
            continue

        if parts[0] in BANNED_TOP_LEVEL_DIRS:
            errors.append(f"staged file under banned directory: {path}")

        lower_name = Path(path).name.lower()
        if any(part in lower_name for part in SENSITIVE_NAME_PARTS):
            errors.append(f"staged file has a sensitive-looking name: {path}")

        if is_raw_evidence(lower_name):
            errors.append(f"staged raw evidence or archive: {path!r}")

        absolute_path = root / path
        if absolute_path.is_file() and absolute_path.stat().st_size > MAX_STAGED_FILE_BYTES:
            errors.append(f"staged file is larger than 5 MiB: {path}")


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    os.chdir(root)

    errors: list[str] = []
    warnings: list[str] = []
    validate_root(root, errors, warnings)
    validate_docs(root, errors, warnings)
    validate_staged(root, errors)

    if errors:
        print("Structure validation failed:\n")
        for item in errors:
            print(f"ERROR: {item}")
        if warnings:
            print()
            for item in warnings:
                print(f"WARN: {item}")
        return 1

    if warnings:
        print("Structure validation passed with warnings:\n")
        for item in warnings:
            print(f"WARN: {item}")
        return 0

    print("Structure validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
