#!/usr/bin/env python3
"""Check the wiki bundle against the OKF v0.3 rules of this wiki.

Usage: scripts/lint_wiki.py [WIKI_DIR]   (default: wiki)

The script prints one line for each finding. It exits with 1 if it finds
an error. Warnings do not change the exit status.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

import yaml

LINK_RE = re.compile(r"(?<!!)\[(?:[^\]\[]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?\)")
FOOTNOTE_REF_RE = re.compile(r"\[\^([^\]\s]+)\](?!:)")
FOOTNOTE_DEF_RE = re.compile(r"^\[\^([^\]\s]+)\]:", re.M)
CODE_SPAN_RE = re.compile(r"(`+)(?:(?!\1).)*?\1")
OLD_HEADER_RE = re.compile(r"^\*\*(Summary|Sources|Last updated)\*\*:", re.M)
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")

findings = {"error": 0, "warning": 0}


def report(level, path, line, message):
    findings[level] += 1
    print(f"{level}: {path}:{line}: {message}")


def split(text):
    """Return (frontmatter dict or None, body, line number of the body)."""
    if not text.startswith("---\n"):
        return None, text, 1
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("the frontmatter has no closing ---")
    meta = yaml.safe_load(text[4:end]) or {}
    if not isinstance(meta, dict):
        raise ValueError("the frontmatter is not a mapping")
    return meta, text[end + 5:], text[:end].count("\n") + 3


def prose_lines(body, first, strip_code=True):
    """Yield (line number, line) outside code fences, without inline code."""
    fenced = False
    for n, line in enumerate(body.splitlines(), first):
        if re.match(r"\s*(```|~~~)", line):
            fenced = not fenced
        elif not fenced:
            yield n, CODE_SPAN_RE.sub("", line) if strip_code else line


def slug(heading):
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def anchors(path):
    """Return the GitHub heading anchors of a page."""
    seen, out = {}, set()
    _, body, first = split(path.read_text())
    for _, line in prose_lines(body, first, strip_code=False):
        if m := re.match(r"#{1,6} (.*?)\s*#*$", line):
            base = slug(m[1])
            n = seen.get(base, 0)
            seen[base] = n + 1
            out.add(base if n == 0 else f"{base}-{n}")
    return out


def check_links(path, body, first):
    for n, line in prose_lines(body, first):
        if "[[" in line:
            report("error", path, n, "wikilink [[...]] outside code")
        for target in LINK_RE.findall(line):
            if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            file, _, anchor = unquote(target).partition("#")
            dest = (path.parent / file).resolve() if file else path
            if not dest.exists():
                report("error", path, n, f"link target {target!r} does not exist")
            elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
                report("warning", path, n, f"link anchor {target!r} is not a heading")


def check_page(path, meta, body, first):
    if not isinstance(meta.get("type"), str) or not meta["type"].strip():
        report("error", path, 1, "frontmatter has no non-empty type")
    ids = {str(s.get("id")) for s in meta.get("sources") or [] if isinstance(s, dict)}
    defs = set(FOOTNOTE_DEF_RE.findall(body))
    for n, line in prose_lines(body, first):
        for label in FOOTNOTE_REF_RE.findall(line):
            if label not in defs:
                report("error", path, n, f"footnote [^{label}] has no definition")
            if label not in ids:
                report("error", path, n, f"footnote [^{label}] has no sources entry")


def check_log(path, body):
    dates = []
    for n, line in enumerate(body.splitlines(), 1):
        if line.startswith("## "):
            if not DATE_RE.fullmatch(line[3:].strip()):
                report("error", path, n, f"log heading {line!r} is not ## YYYY-MM-DD")
            dates.append(line[3:].strip())
    if dates != sorted(dates, reverse=True) or len(dates) != len(set(dates)):
        report("error", path, 1, "log date headings are not unique and newest first")


def main():
    wiki = Path(sys.argv[1] if len(sys.argv) > 1 else "wiki")
    for path in sorted(wiki.rglob("*.md")):
        text = path.read_text()
        try:
            meta, body, first = split(text)
        except (ValueError, yaml.YAMLError) as err:
            report("error", path, 1, f"frontmatter does not parse: {err}")
            continue
        if OLD_HEADER_RE.search(body.split("\n## ")[0]):
            report("error", path, 1, "old bold header block is still present")
        check_links(path, body, first)
        if path.name == "log.md":
            if meta is not None:
                report("error", path, 1, "log.md has frontmatter")
            check_log(path, body)
        elif path.name == "index.md":
            if not (meta or {}).get("okf_version"):
                report("error", path, 1, "index.md has no okf_version")
        elif meta is None:
            report("error", path, 1, "page has no frontmatter")
        else:
            check_page(path, meta, body, first)
    print(f"{findings['error']} errors, {findings['warning']} warnings")
    sys.exit(1 if findings["error"] else 0)


if __name__ == "__main__":
    main()
