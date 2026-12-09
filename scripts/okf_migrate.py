#!/usr/bin/env python3
"""Convert the wiki pages from the old format to OKF v0.3.

Usage: scripts/okf_migrate.py [WIKI_DIR]   (default: wiki)

The script is idempotent:
- It converts a page only when the page has no frontmatter.
- It converts only the old-format lines of index.md and log.md.
Thus you can run it again after a merge adds old-format pages.
The script uses only the Python standard library.
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

KUEUE = "https://github.com/kubernetes-sigs/kueue"
COMMIT = "aa00a0998da23adec342d11458b302b8c270c213"  # Pinned raw/kueue commit.
GENERATOR = "kueue-llm-wiki/agent"
MIGRATION_DATE = "2026-12-09"
MIGRATION_TITLE = "Migration to OKF v0.3"
MIGRATION_TEXT = """\
- The wiki now uses the Open Knowledge Format (OKF) v0.3.
- Each page starts with YAML frontmatter: `type`, `title`, `description`, `tags`, `sources` and `generated`. The frontmatter replaces the old bold header block.
- Links are standard Markdown links. Links to issues and PRs go to GitHub.
- Each old `(source: ...)` citation is now a footnote. The footnote label is the `id` of a `sources` entry.
- This log groups entries by date, with the newest date first.
- `scripts/okf_migrate.py` does the conversion, and `scripts/lint_wiki.py` checks the result.
"""

INDEX_FRONTMATTER = """\
---
okf_version: "0.3"
title: Kueue LLM Wiki
description: "Knowledge about Kueue, the Kubernetes job queueing system (concepts, features, integrations, internals, testing, security and reviewer practice), made from its GitHub issues, pull requests, source code and CVE data; use it to answer questions about how Kueue works and why."
license: Apache-2.0
---
"""
GLOSSARY_ENTRY = "* [Glossary](glossary.md) - Short definitions of Kueue terms, with links to the pages that explain them."

TYPES = {
    "API Object": "cluster-queue local-queue cohort resource-flavor workload admission-check",
    "Feature": "admission-fair-sharing admission-gated-by-annotation concurrent-admission "
    "configurable-preemptions dra dynamic-quota-orchestration elastic-jobs failure-recovery "
    "fair-sharing local-queue-defaulting manage-jobs-selectively multikueue "
    "multikueue-orchestrated-preemption preemption-cost provisioning-request resource-transformer "
    "topology-aware-scheduling unadmitted-workloads-observability visibility-api "
    "wait-for-pods-ready workload-garbage-collection workload-max-execution-time",
    "Reference": "metrics feature-gates api-versions kueuectl",
    "Guide": "testing testing-e2e testing-integration testing-performance debugging-guide "
    "release-process code-quality security-authn-authz security-best-practices "
    "security-code-patterns security-denial-of-service security-information-disclosure "
    "security-injection-and-input-validation security-supply-chain",
    "Reviewer Profile": "reviewers",
}
PAGE_TYPE = {page: t for t, pages in TYPES.items() for page in pages.split()}

# Top directories of the Kueue repository. A path that starts with one of
# them is a full path.
KUEUE_TOP = ("pkg/", "apis/", "cmd/", "keps/", "site/", "test/", "hack/", "charts/",
             "config/", "CHANGELOG/", "client-go/", "internal/", "docs/", "examples/")

# Bare names and partial paths that have only one full path in Kueue
# (vendor/ and the versioned copies of the docs not included).
BARE_FILES = {
    "kube_features.go": "pkg/features/kube_features.go",
    "NEW_RELEASE.md": ".github/ISSUE_TEMPLATE/NEW_RELEASE.md",
    "extended_resource_cache.go": "pkg/dra/extended_resource_cache.go",
    "handlers.go": "cmd/kueueviz/backend/handlers/handlers.go",
    "handlers/handlers.go": "cmd/kueueviz/backend/handlers/handlers.go",
    "raycluster/common.go": "pkg/controller/jobs/raycluster/common.go",
    "configs/large-scale/generator.yaml": "test/performance/scheduler/configs/large-scale/generator.yaml",
    "spreading_validation.go": "pkg/util/tas/spreading_validation.go",
    "scheduler.go": "pkg/scheduler/scheduler.go",
    "workload_webhook.go": "pkg/webhooks/workload_webhook.go",
    "pod_usage_controller.go": "pkg/controller/tas/pod_usage_controller.go",
    "simulator/interface.go": "pkg/cache/scheduler/simulator/interface.go",
}

# The full Kueue paths that the current page names. convert_page sets it.
# A bare name or a partial path resolves to the one full path that ends with it.
known_paths = set()

# Directories of the wiki repository that pages name as a source.
SCOPES = {
    "raw/github/kubernetes-sigs__kueue/": (
        "kueue-github", f"{KUEUE}/issues", "Issues and pull requests of kubernetes-sigs/kueue"),
    "raw/cve/": (
        "cve-corpus", "CVE records of the Kubernetes ecosystem in raw/cve of the kueue-llm-wiki repository",
        "Kubernetes ecosystem CVE corpus"),
}

# One source reference. The order of the alternatives is important.
TOKEN_RE = re.compile(
    r"(?:raw/github/kubernetes-sigs__kueue/)?(?P<kind>pr|issue)-(?P<num>\d+)(?:\.md)?\b"
    r"|(?:raw/cve/)?(?P<cve>CVE-\d{4}-\d+)(?:\.md)?\b"
    r"|(?<![\w/])#(?P<hash>\d+)\b"
    r"|(?P<scope>raw/github/kubernetes-sigs__kueue/(?:\*\.md)?|raw/cve/(?:CVE-\*\.md)?)"
    r"|(?P<path>(?:[\w.-]+/)+(?:[\w.-]*\w)?/?|[\w-]+(?:[.-][\w-]+)*\.(?:go|md|yaml|yml|tpl|mk|toml|sh|py|json))"
)
WIKILINK_RE = re.compile(r"\[\[([^\]|#]*)(?:#([^\]|]*))?(?:\|([^\]]*))?\]\]")
CODE_SPAN_RE = re.compile(r"(`+)(?:(?!\1).)*?\1")
# A wikilink can contain inline code, and inline code can contain "[[".
# Thus match both in one pass, from left to right.
CODE_OR_LINK_RE = re.compile(r"(`+)(?:(?!\1).)*?\1|\[\[[^\]]*\]\]")
CITATION_RE = re.compile(r"\(sources?:\s*")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
OLD_HEADER_RE = re.compile(r"^\*\*(Summary|Sources|Last updated)\*\*:\s*(.*)$")


def slug(heading):
    """Return the GitHub anchor for a heading text."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def yaml_str(value):
    """Quote a YAML scalar when it needs quotes."""
    if re.fullmatch(r"[A-Za-z][\w .,()/+-]*|https://[\w./%~+-]+", value) and not value.endswith(" "):
        return value
    return json.dumps(value, ensure_ascii=False)


def source(match):
    """Return (id, resource, title, label) for a TOKEN_RE match, or None."""
    if match["kind"] == "pr":
        n = match["num"]
        return f"pr-{n}", f"{KUEUE}/pull/{n}", None, f"PR #{n}"
    if match["kind"] == "issue" or match["hash"]:
        n = match["num"] or match["hash"]
        return f"issue-{n}", f"{KUEUE}/issues/{n}", None, f"issue #{n}" if match["num"] else f"#{n}"
    if match["cve"]:
        cve = match["cve"]
        return cve, f"https://nvd.nist.gov/vuln/detail/{cve}", None, cve
    if match["scope"]:
        key = "raw/cve/" if match["scope"].startswith("raw/cve/") else "raw/github/kubernetes-sigs__kueue/"
        sid, resource, title = SCOPES[key]
        return sid, resource, title, title
    text = match["path"]
    if text.startswith("raw/") and not text.startswith("raw/kueue/"):
        return None
    path = kueue_path(text)
    if path is None:
        if not re.search(r"\.\w+$", text):
            return None  # Not a file, for example "kind/regression".
        resource = f"Kueue file {text}; the page does not give its full path"
        return text.replace("/", "-"), resource, None, f"`{text}`"
    kind = "tree" if path.endswith("/") else "blob"
    path = path.rstrip("/")
    return path.replace("/", "-"), f"{KUEUE}/{kind}/{COMMIT}/{path}", None, f"`{path}`"


def kueue_path(text):
    """Return the path in the Kueue repository for a path token, or None."""
    path = text.removeprefix("raw/kueue/")
    if text.startswith("raw/kueue/") or path.startswith(KUEUE_TOP):
        return path
    if path.startswith("CHANGELOG-"):
        return f"CHANGELOG/{path}"
    matches = {k for k in known_paths if k.endswith("/" + path)}
    if len(matches) == 1:
        return matches.pop()
    return BARE_FILES.get(path)


def code_spans(line):
    return [m.span() for m in CODE_SPAN_RE.finditer(line)]


def in_spans(pos, spans):
    return any(a <= pos < b for a, b in spans)


def outside_code(line, func):
    """Apply func to the parts of a line that are not inline code."""
    out, last = [], 0
    for a, b in code_spans(line):
        out += [func(line[last:a]), line[a:b]]
        last = b
    return "".join(out + [func(line[last:])])


def wikilink(m, plain=False):
    """Convert one [[wikilink]] to a Markdown link, or to plain text."""
    target, heading, alias = m[1].strip(), m[2], m[3]
    if re.fullmatch(r"(pr|issue)-\d+", target):
        sid, url, _, label = source(TOKEN_RE.fullmatch(target))
        return label if plain else f"[{label}]({url})"
    text = alias or (f"{target}: {heading}" if target and heading else heading or target)
    url = (f"{target}.md" if target else "") + (f"#{slug(heading)}" if heading else "")
    return text if plain else f"[{text}]({url})"


def convert_links(text, plain=False):
    return CODE_OR_LINK_RE.sub(
        lambda m: m[0] if m[1] else wikilink(WIKILINK_RE.fullmatch(m[0]), plain), text)


def link_tokens(prose):
    """Turn the source references in citation prose into Markdown links."""
    def repl(m):
        s = source(m)
        if not s or m["path"] or m["scope"]:
            return m[0]
        return f"[{s[3]}]({s[1]})"
    return outside_code(prose, lambda part: TOKEN_RE.sub(repl, part))


def pure_token(item):
    """Return the source of an item that is only one reference, or None."""
    item = item.strip().strip("`").strip().rstrip(".").strip("`")
    m = TOKEN_RE.fullmatch(item)
    return source(m) if m else None


def convert_citation(inner, cited):
    """Convert the text of one (source: ...) citation.

    Return (footnotes, prose). The leading references of each segment
    become footnotes. The other text stays as prose.
    """
    notes, prose = [], []
    for segment in re.split(r";\s*", inner.strip()):
        items = re.split(r",\s*", segment)
        i = 0
        while i < len(items) and (s := pure_token(items[i])):
            cited.setdefault(s[0], s)
            notes.append(f"[^{s[0]}]")
            i += 1
        rest = ", ".join(items[i:]).strip()
        if rest:
            prose.append(link_tokens(rest))
    return "".join(dict.fromkeys(notes)), "; ".join(prose)


def convert_citations(line, cited, counts):
    """Replace each (source: ...) in a line that is not inline code."""
    pos = 0
    while m := CITATION_RE.search(line, pos):
        spans = code_spans(line)
        if in_spans(m.start(), spans):
            pos = m.end()
            continue
        depth, end = 1, m.end()
        while end < len(line) and depth:
            if not in_spans(end, spans):
                depth += {"(": 1, ")": -1}.get(line[end], 0)
            end += 1
        if depth:
            counts["unclosed"] += 1
            pos = m.end()
            continue
        notes, prose = convert_citation(line[m.end():end - 1], cited)
        before = line[:m.start()]
        if notes and before.strip() and not re.fullmatch(r"\s*([-*+>]|\d+\.)\s*", before):
            before = before.rstrip()
        new = notes + (f" ({prose})" if prose else "") if notes else f"({prose})"
        counts["citations"] += 1
        counts["with_prose"] += bool(prose)
        line = before + new + line[end:]
        pos = len(before) + len(new)
    return line


def convert_body(lines, counts, cited=None):
    """Convert links, and citations when cited is a dict, outside code."""
    out, fenced = [], False
    for line in lines:
        if FENCE_RE.match(line):
            fenced = not fenced
        elif not fenced:
            if cited is not None:
                line = convert_citations(line, cited, counts)
            line = CODE_OR_LINK_RE.sub(lambda m: m[0] if m[1] else count_link(m, counts), line)
        out.append(line)
    return out


def count_link(m, counts):
    """Count one wikilink by kind, then convert it."""
    m = WIKILINK_RE.fullmatch(m[0])
    target = m[1].strip()
    kind = (target.split("-")[0] if re.fullmatch(r"(pr|issue)-\d+", target) else
            "same-page heading" if not target else "page heading" if m[2] else
            "page alias" if m[3] else "page")
    counts["link:" + kind] += 1
    return wikilink(m)


def index_sections(index_text):
    """Map each page in index.md to the slug of its section."""
    tags, section = {}, None
    for line in index_text.splitlines():
        if line.startswith("## "):
            section = slug(line[3:])
        elif m := re.match(r"[-*] (?:\[\[([^\]|#]+)|\[[^\]]*\]\(([\w.-]+)\.md\))", line):
            tags.setdefault(m[1] or m[2], section)
    return tags


def page_type(name):
    if name in PAGE_TYPE:
        return PAGE_TYPE[name]
    if name.startswith("reviewer-"):
        return "Reviewer Profile"
    if name.startswith("integration-"):
        return "Integration"
    return "Concept"


def convert_page(path, tags, counts):
    text = path.read_text()
    if text.startswith("---\n"):
        return False
    lines = text.splitlines()
    h1 = lines[0]
    assert h1.startswith("# "), f"{path}: first line is not an H1"
    header, i = {}, 1
    while i < len(lines) and lines[i].strip() != "---":
        if m := OLD_HEADER_RE.match(lines[i]):
            header[m[1]] = m[2].strip()
        elif lines[i].strip():
            raise SystemExit(f"{path}:{i + 1}: unexpected text in the old header")
        i += 1
    body_lines = lines[i + 1:]
    while body_lines and not body_lines[0].strip():
        body_lines.pop(0)

    known_paths.clear()
    for m in TOKEN_RE.finditer(text):
        if m["path"] and (m["path"].startswith("raw/kueue/") or m["path"].startswith(KUEUE_TOP)):
            known_paths.add(m["path"].removeprefix("raw/kueue/"))
    cited = {}
    body = convert_body(body_lines, counts, cited)
    sources = {}
    header_sources = header.get("Sources", "")
    for m in TOKEN_RE.finditer(header_sources):
        s = source(m)
        if header_sources[m.end():m.end() + 1] == "*":
            continue  # Skip a glob such as raw/kueue/.golangci*.yaml.
        if s and (s[1].startswith("https://") or s[2]):  # Skip unresolved names.
            sources.setdefault(s[0], s)
    for sid, s in cited.items():
        sources.setdefault(sid, s)

    name = path.stem
    fm = ["---", f"type: {page_type(name)}", f"title: {yaml_str(h1[2:].strip())}",
          f"description: {yaml_str(convert_links(header['Summary'], plain=True))}"]
    if tags.get(name):
        fm.append(f"tags: [{tags[name]}]")
    if sources:
        fm.append("sources:")
        for sid, resource, title, _ in sources.values():
            fm += [f"  - id: {yaml_str(sid)}", f"    resource: {yaml_str(resource)}"]
            if title:
                fm.append(f"    title: {yaml_str(title)}")
    # OKF recommends the date-time form; the old header has only a date.
    day = re.search(r"\d{4}-\d\d-\d\d", header["Last updated"])
    at = f"{day.group(0)}T00:00:00Z" if day else header["Last updated"]
    fm += [f'generated: {{ by: {GENERATOR}, at: "{at}" }}', "---", ""]

    notes = [f"[^{sid}]: [{s[3]}]({s[1]})" for sid, s in cited.items()]
    while body and not body[-1].strip():
        body.pop()
    out = fm + [h1, ""] + body + ([""] + notes if notes else [])
    path.write_text("\n".join(out) + "\n")
    counts["pages"] += 1
    counts["footnote definitions"] += len(notes)
    return True


def page_title(wiki, name):
    path = wiki / f"{name}.md"
    if not path.exists():
        return name
    for line in path.read_text().splitlines():
        if m := re.match(r"(?:title: (.*)|# (.*))$", line):
            title = (m[1] or m[2]).strip()
            return json.loads(title) if title.startswith('"') else title
    return name


def convert_index(wiki, counts):
    path = wiki / "index.md"
    lines = path.read_text().splitlines()
    if lines[0] != "---":
        # Replace the old bold header block with the bundle frontmatter.
        rest = lines[lines.index("---") + 1:]
        while rest and not rest[0].strip():
            rest.pop(0)
        lines = INDEX_FRONTMATTER.splitlines() + ["", lines[0], ""] + rest
    out = []
    for line in lines:
        if m := re.match(r"- \[\[([^\]|#]+)\]\]\s*[—-]\s*(.*)$", line):
            name = m[1].strip()
            line = f"* [{page_title(wiki, name)}]({name}.md) - {convert_links(m[2])}"
            counts["link:index entry"] += 1
        out.append(line)
    if GLOSSARY_ENTRY.split(" - ")[0] not in "\n".join(out):
        start = out.index("## Start here")
        out.insert(start + 2, GLOSSARY_ENTRY)
    path.write_text("\n".join(out) + "\n")


def convert_log(wiki, counts):
    """Group the log entries by date, with the newest date first."""
    path = wiki / "log.md"
    counts = counts.setdefault("log", Counter())
    lines = path.read_text().splitlines()
    # An old entry has the heading "## <date> — <title>". A new entry has
    # the heading "### <title>" below a "## <date>" heading.
    new, old, cur, date, is_old = [], [], None, None, False
    for line in lines[1:]:
        if m := re.match(r"## (\d{4}-\d{2}-\d{2}) [—-] (.*)$", line):
            cur, is_old = [m[1], m[2].strip(), []], True
            old.append(cur)
        elif m := re.match(r"## (\d{4}-\d{2}-\d{2})$", line):
            date, cur, is_old = m[1], None, False
        elif date and not is_old and (m := re.match(r"### (.*)$", line)):
            cur = [date, m[1].strip(), []]
            new.append(cur)
        elif cur is not None:
            if is_old and re.match(r"#{1,5} ", line):
                line = "#" + line  # Demote the headings inside an old entry.
            cur[2].append(line)
    entries = old[::-1] + new  # Old entries were oldest first, and came later.
    if not any(e[0] == MIGRATION_DATE and e[1] == MIGRATION_TITLE for e in entries):
        entries.insert(0, [MIGRATION_DATE, MIGRATION_TITLE, MIGRATION_TEXT.splitlines()])
    entries.sort(key=lambda e: e[0], reverse=True)

    out = ["# Wiki Update Log", "", "Entries are grouped by date, with the newest date first."]
    last = None
    for date, title, body in entries:
        while body and body[-1].strip() in ("", "---"):
            body.pop()
        while body and not body[0].strip():
            body.pop(0)
        if date != last:
            out += ["", f"## {date}"]
            last = date
        out += ["", f"### {title}", ""] + convert_body(body, counts)
    path.write_text("\n".join(out) + "\n")


def main():
    wiki = Path(sys.argv[1] if len(sys.argv) > 1 else "wiki")
    counts = Counter()
    tags = index_sections((wiki / "index.md").read_text())
    for path in sorted(wiki.glob("*.md")):
        if path.name not in ("index.md", "log.md", "glossary.md"):
            convert_page(path, tags, counts)
    convert_index(wiki, counts)
    convert_log(wiki, counts)
    for key, value in sorted(counts.items()):
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
