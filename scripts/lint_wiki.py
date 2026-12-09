#!/usr/bin/env python3
"""Check the wiki: the format rules, and the facts against the Kueue code.

Usage: scripts/lint_wiki.py [options] [WIKI_DIR | PAGE ...]   (default: wiki)

Options:
  --no-facts      Check only the format. Do not compare the pages with the code.
  --report FILE   Write the status report (Markdown) to FILE, for example
                  errata/status/<yyyy-mm-dd>.md (gitignored).
  --queue N       Print only the pages that need an audit most, one on each line:
                  all pages with open errata reports, then N more pages.
  --code DIR      The Kueue repository (default: raw/kueue). The facts use its HEAD.

The script gives two kinds of findings:

- Format findings ("error", "warning"): the page breaks a rule in AGENTS.md.
  An error makes the exit status 1.
- Fact findings ("stale"): the page and the Kueue code at HEAD disagree. They
  never change the exit status, because the code changes every day. Each
  finding has a proof. The audit (audit_wiki.sh) gets the findings of its page
  in the prompt, and --queue puts the pages with findings first.

The fact checks find only what a script can find: code links, file paths,
labels, annotations, metrics, feature gates, PR and issue states, and
releases (CHANGELOG/ in raw/kueue, with the cherry-pick PRs). A page can be
wrong also when the script finds nothing.

GitHub facts change without a code change. So the script also compares the
state of each PR and issue that a page names with its state in raw/github at
the last check of the page: the wiki commit of the last audit, or else of the
last change. A changed state is a finding, because the text can be stale.

The audit queue uses these values for each page, in this order:

1. The open errata reports.
2. The fact findings.
3. The changes after the last audit: Kueue commits that changed the code of
   the page (commits that change only `_test.go` files do not count), plus
   wiki commits that changed the page (text that no audit checked). Without
   an audit, the Kueue commits after the commit of the code links.
4. Pages that no audit checked come first.
5. The oldest audit (the date of the commit that set `x-code-commit`).
"""

import argparse
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

import yaml

LINK_RE = re.compile(r"(?<!!)\[(?:[^\]\[]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?\)")
TEXT_LINK_RE = re.compile(r"(?<!!)\[((?:[^\]\[]|\[[^\]]*\])*)\]\(\s*<?([^)\s>]+)>?\)")
FOOTNOTE_REF_RE = re.compile(r"\[\^([^\]\s]+)\](?!:)")
FOOTNOTE_DEF_RE = re.compile(r"^\[\^([^\]\s]+)\]:", re.M)
CODE_SPAN_RE = re.compile(r"(`+)(?:(?!\1).)*?\1")
INLINE_CODE_RE = re.compile(r"`([^`\n]+)`")
OLD_HEADER_RE = re.compile(r"^\*\*(Summary|Sources|Last updated)\*\*:", re.M)
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
SHA_RE = re.compile(r"[0-9a-f]{40}")

CODE_URL_RE = re.compile(
    r"https://github\.com/kubernetes-sigs/kueue/(?:blob|tree)/([^/\s)>]+)/([^#?\s)>]*)(?:#L(\d+))?"
)
REPO_PATH_RE = re.compile(r"(?:pkg|cmd|apis|config|keps|test|hack|charts|site)/[\w./@-]*\w")
LABEL_RE = re.compile(r"(?:[\w-]+\.)*kueue\.x-k8s\.io/[a-z0-9][\w.-]*\w")
LABEL_ERE = r"([A-Za-z0-9_-]+\.)*kueue\.x-k8s\.io/[A-Za-z0-9_.-]*[A-Za-z0-9_]"
METRIC_RE = re.compile(r"(?:multi)?kueue_[a-z0-9_]*[a-z0-9]")
METRIC_SUFFIX_RE = re.compile(r"_(?:bucket|sum|count|created)$")
SYMBOL_RE = re.compile(r"`([A-Za-z_][\w.]*)(?:\(\))?`")
GATE_MENTION_RE = re.compile(r"`([A-Z][A-Za-z0-9]+)`(?:\s+feature)?\s+gate|\bgates?\s+`([A-Z][A-Za-z0-9]+)`")
# A line that tells about a removal or a rename can name things that are gone.
# A line about a CVE of another project names the paths of that project.
REMOVED_RE = re.compile(
    r"remov|delet|drop|retir|renam|replac|instead of|formerly|previously|earlier|no longer|\bgone\b|"
    r"propos|asked for|suggest|\bused (?:the|a|an)\b|\bCVE-\d",
    re.I,
)
# A gate can exist only on a release branch, or only in the past.
GATE_HISTORY_RE = re.compile(
    r"\b(?:was|were|started|originally|used to|before|old|older)\b|release-\d|v\d+\.\d+\.x|release branch", re.I
)
KUBERNETES_RE = re.compile(r"Kubernetes|kube-apiserver|kube-scheduler|kubelet|\bk8s\b")
# A state word must be next to the reference, so that "pr-1 ... issue-2 is
# still open" does not count for pr-1. Past tense ("was open") is history.
PR_OPEN_RE = re.compile(
    r"\b(?:open|unmerged|draft) (?:PR|pull request) #?(\d+)|"
    r"(?:\bPR #|\bpr-|/pull/)(\d+)\)?(?:\]\([^)]*\))?,? (?:\(open\)|is (?:still )?open|still open|"
    r"is not (?:yet )?merged|not yet merged|is (?:still )?in review|under review)|"
    r"\b(?:is|are) (?:still )?open \(\[?(?:PR #|pr-)(\d+)",
    re.I,
)
PR_MERGED_RE = re.compile(r"(?:\bPR #|\bpr-|/pull/)(\d+)\)?(?:\]\([^)]*\))?,? \(?(?:is |was )?merged\b", re.I)
ISSUE_OPEN_RE = re.compile(
    r"\bopen issue #?(\d+)|(?:\bissue #|\bissue-|/issues/)(\d+)\)?(?:\]\([^)]*\))?,? (?:\(open\)|is (?:still )?open|still open)",
    re.I,
)
GH_REF_RE = re.compile(r"(?:\bPR #|\bpr-|/pull/)(\d+)|(?:\bissue #|\bissue-|/issues/)(\d+)")
SENTENCE_RE = re.compile(r"(?<!e\.g\.)(?<!i\.e\.)(?<=[.!?])\**\s+(?=\**[A-Za-z\[`])")
# Release claims. The group is the minor version that the claim names, if any.
FUTURE_RE = re.compile(
    r"\bships? in the next (?:(\d+\.\d+) )?(?:patch|release)|\bwill (?:ship|be released)(?: in v?(\d+\.\d+))?|"
    r"\bnot (?:yet )?released|\bunreleased\b",
    re.I,
)
MINOR_RE = re.compile(r"\b(?:release-|v)?(0\.\d+)(?:\.\d+)?\b")
NO_BACKPORT_RE = re.compile(
    r"\bno (?:release-(\d+\.\d+) )?(?:backport|cherry-pick)|"
    r"\bnot (?:been )?(?:backported|cherry-picked)(?: to (?:release-)?v?(\d+\.\d+))?",
    re.I,
)
ERRATA_PAGE_RE = re.compile(r"wiki/[\w.-]+\.md")
ERRATA_DONE_RE = re.compile(r"^status:\s*(fixed|rejected)", re.M)

findings = {"error": 0, "warning": 0}
facts = defaultdict(list)  # page -> [(line, kind, message)]


def report(level, path, line, message):
    findings[level] += 1
    print(f"{level}: {path}:{line}: {message}")


def stale(path, line, kind, message, quote="", proof=""):
    facts[path].append((line, kind, message, quote.strip(), proof))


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


# ---------------------------------------------------------------- format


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


def check_page(path, meta, body, first, code):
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
    checked = meta.get("x-code-commit")
    if checked is not None:
        checked = str(checked)
        if not SHA_RE.fullmatch(checked):
            report("error", path, 1, "x-code-commit is not a full 40-character commit hash")
        elif code and not code.has_commit(checked):
            report("warning", path, 1, f"x-code-commit {checked[:12]} is not in {code.root}")
    for n, line in prose_lines(body, first, strip_code=False):
        for m in CODE_URL_RE.finditer(line):
            if not SHA_RE.fullmatch(m[1]):
                report("warning", path, n, f"code link at {m[1]!r}, not at a fixed commit")


def check_log(path, body):
    dates = []
    for n, line in enumerate(body.splitlines(), 1):
        if line.startswith("## "):
            if not DATE_RE.fullmatch(line[3:].strip()):
                report("error", path, n, f"log heading {line!r} is not ## YYYY-MM-DD")
            dates.append(line[3:].strip())
    if dates != sorted(dates, reverse=True) or len(dates) != len(set(dates)):
        report("error", path, 1, "log date headings are not unique and newest first")


# ---------------------------------------------------------------- the code


class Git:
    """Read-only access to a Git repository at HEAD and at older commits."""

    def __init__(self, root):
        self.root = root
        self.head = self.git("rev-parse", "HEAD").strip()
        self.blobs = {}
        self.batch = subprocess.Popen(
            ["git", "-C", str(root), "cat-file", "--batch"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        )

    def git(self, *args):
        return subprocess.run(
            ["git", "-C", str(self.root), *args], check=True, capture_output=True, text=True
        ).stdout

    def has_commit(self, sha):
        return subprocess.run(
            ["git", "-C", str(self.root), "cat-file", "-e", f"{sha}^{{commit}}"],
            capture_output=True,
        ).returncode == 0

    def read(self, rev, path):
        """Return the lines of path at rev, or None."""
        key = (rev, path)
        if key not in self.blobs:
            self.batch.stdin.write(f"{rev}:{path}\n".encode())
            self.batch.stdin.flush()
            header = self.batch.stdout.readline().split()
            if len(header) == 3 and header[1] == b"blob":
                data = self.batch.stdout.read(int(header[2]) + 1)[:-1]
                self.blobs[key] = data.decode(errors="replace").splitlines()
            else:
                self.blobs[key] = None
        return self.blobs[key]


class Wiki(Git):
    """The history of this repository: the audits of the pages, and raw/github at older commits."""

    def last_audit(self, path):
        """Return (commit, Unix time) of the last audit of path, or None.

        That is the newest commit of audit_wiki.sh for the page, or the newest
        commit that changed its x-code-commit (a person). An audit at the same
        Kueue commit as the audit before does not change x-code-commit.
        """
        rel = Path(os.path.relpath(path.resolve(), self.root.resolve())).as_posix()
        found = []
        for args in (["--fixed-strings", f"--grep=[wiki-audit] {rel} "], ["-G^x-code-commit:"]):
            out = self.git("log", "-1", "--format=%H %ct", *args, "--", str(path.resolve())).split()
            if out:
                found.append((out[0], int(out[1])))
        return max(found, key=lambda c: c[1]) if found else None

    def last_change(self, path):
        return self.git("log", "-1", "--format=%H", "--", str(path.resolve())).strip() or None

    def edits_after(self, sha, path):
        """Return the number of commits after sha that changed path."""
        return int(self.git("rev-list", "--count", f"{sha}..HEAD", "--", str(path.resolve())).strip())


class Code(Git):
    """Read-only access to the Kueue repository at HEAD and at older commits."""

    def __init__(self, root):
        super().__init__(root)
        files = self.git("ls-tree", "-r", "--name-only", "HEAD").splitlines()
        self.files = set(files)
        self.dirs = {str(p) for f in files for p in Path(f).parents if str(p) != "."}
        self.gates = self._gates()
        self.labels = self._grep_set(LABEL_ERE, ("*.go", "*.yaml"))
        # RBAC rules name resources as <group>/<plural>, for example kueue.x-k8s.io/workloads.
        for f in self.files:
            if m := re.fullmatch(r"config/components/crd/bases/([\w.-]+)_(\w+)\.yaml", f):
                self.labels.add(f"{m[1]}/{m[2]}")
        self.metrics = self._metrics()

    def exists(self, path):
        path = path.rstrip("/")
        return path in self.files or path in self.dirs

    def exists_below(self, path):
        """True if path exists relative to a subproject, for example cmd/kueueviz/backend/config/server.go."""
        suffix = "/" + path.rstrip("/")
        return any(f.endswith(suffix) for f in self.files) or any(d.endswith(suffix) for d in self.dirs)

    def _grep_set(self, ere, globs):
        out = subprocess.run(
            ["git", "-C", str(self.root), "grep", "-ohE", ere, "HEAD", "--", *globs,
             ":!keps", ":!site"],
            capture_output=True, text=True,
        ).stdout
        return {line.split(":", 1)[1] if line.startswith("HEAD:") else line for line in out.splitlines()}

    def _gates(self):
        """Return {gate: history} from defaultVersionedFeatureGates at HEAD."""
        text = "\n".join(self.read("HEAD", "pkg/features/kube_features.go") or [])
        names = dict(re.findall(r'(\w+)\s+featuregate\.Feature\s*=\s*"(\w+)"', text))
        start = text.find("defaultVersionedFeatureGates = map")
        gates = {}
        for m in re.finditer(r"^\t(\w+): \{\n(.*?)^\t\},", text[start:], re.M | re.S):
            steps = []
            for spec in re.finditer(r'MustParse\("([\d.]+)"\), Default: (\w+), PreRelease: featuregate\.(\w+)(, LockToDefault: true)?', m[2]):
                step = f"{spec[1]} {spec[3]} {'on' if spec[2] == 'true' else 'off'}"
                steps.append(step + (" (locked)" if spec[4] else ""))
            gates[names.get(m[1], m[1])] = " → ".join(steps)
        return gates

    def _metrics(self):
        prefixes = {"KueueName": "kueue", "MultiKueueName": "multikueue"}
        out = set()
        for path in self.files:
            if path.startswith("pkg/") and path.endswith(".go") and not path.endswith("_test.go"):
                text = "\n".join(self.read("HEAD", path) or [])
                if "Subsystem:" not in text:
                    continue
                for m in re.finditer(r'Subsystem:\s*constants\.(\w+),\s*Name:\s*"(\w+)"', text):
                    out.add(f"{prefixes.get(m[1], m[1])}_{m[2]}")
        return out

    def url(self, path, line=None, rev=None):
        rev = rev or self.head
        return f"https://github.com/kubernetes-sigs/kueue/blob/{rev}/{path}" + (f"#L{line}" if line else "")

    def last_commit(self, path, pickaxe=None):
        """Return "[sha](url) subject" for the last commit that changed path (or the pickaxe string in it)."""
        args = ["log", "-1", "--format=%H%x09%s", "HEAD"]
        if pickaxe:
            args.append(f"-S{pickaxe}")
        out = self.git(*args, "--", path).strip()
        if not out:
            return ""
        sha, subject = out.split("\t", 1)
        return f"[{sha[:12]}](https://github.com/kubernetes-sigs/kueue/commit/{sha}) \"{subject}\""

    def gone_proof(self, path):
        last = self.last_commit(path)
        text = f"`{path}` is not in the tree of kueue@{self.head[:12]}."
        if last:
            text += f" The last commit that changed it is {last}."
        return text + f"\n\nCheck: `git -C raw/kueue ls-tree HEAD -- {path}` prints nothing."

    def symbol_files(self, symbol):
        out = subprocess.run(
            ["git", "-C", str(self.root), "grep", "-lw", symbol, "HEAD", "--", "*.go"],
            capture_output=True, text=True,
        ).stdout
        return [line.split(":", 1)[1] for line in out.splitlines()]

    def churn(self, base, paths):
        """Return the number of commits after base that changed one of paths.

        Commits that change only tests do not count: they do not change what a page says.
        """
        if not paths or not self.has_commit(base):
            return None
        return int(self.git("rev-list", "--count", f"{base}..HEAD", "--", *sorted(paths),
                            ":!*_test.go").strip())


def symbol_of(text, file):
    """Return the names that a code link points at, for example `Manager.Run` -> [Run].

    A field path such as `spec.fairSharing.weight` links the first field that
    the file has, so each part of the path counts.
    """
    m = SYMBOL_RE.fullmatch(text.strip())
    if not m or "/" in text or m[1] in file:
        return None
    if METRIC_RE.fullmatch(m[1]):
        # The code registers kueue_<name> as Subsystem "kueue" and Name "<name>".
        return [METRIC_SUFFIX_RE.sub("", m[1].split("_", 1)[1])]
    parts = m[1].split(".")
    if len(parts) > 1 and m[1][0].islower():
        return [p for p in parts if len(p) >= 3] or None
    return [parts[-1]] if len(parts[-1]) >= 3 else None


def near(lines, n, names, window=8):
    if not lines:
        return False
    flags = re.I if len(names) > 1 else 0
    word = re.compile("|".join(rf"\b{re.escape(s)}\b" for s in names), flags)
    return any(word.search(lines[i]) for i in range(max(0, n - 1 - window), min(len(lines), n + window)))


class Raw:
    """The states of issues and PRs in raw/github."""

    def __init__(self, root):
        self.root = root
        self.cache = {}

    def fields(self, kind, number):
        key = (kind, number)
        if key not in self.cache:
            path = self.root / f"{kind}-{number}.md"
            out = {}
            if path.exists():
                with path.open() as f:
                    for n, line in enumerate(f):
                        if n and line.startswith("---"):
                            break
                        if m := re.match(r"(state|closed|merged|base|url):\s*(.*)", line):
                            out[m[1]] = m[2].strip().strip('"')
            self.cache[key] = out
        return self.cache[key]

    def state(self, kind, number):
        return self.fields(kind, number).get("state")

    @staticmethod
    def old_state(wiki, commit, kind, number):
        """Return the state of an item in raw/github at an older commit of the wiki, or None."""
        for n, line in enumerate(wiki.read(commit, f"raw/github/{kind}-{number}.md") or []):
            if n and line.startswith("---"):
                break
            if m := re.match(r"state:\s*(\S+)", line):
                return m[1].strip('"')
        return None


    def proof(self, kind, number):
        f = self.fields(kind, number)
        name = f"PR #{number}" if kind == "pr" else f"issue #{number}"
        text = f"[{name}]({f.get('url')}) has `state: {f.get('state')}` in `raw/github/{kind}-{number}.md`"
        if f.get("merged") not in (None, "null"):
            text += f", merged at {f['merged']}"
        elif f.get("closed") not in (None, "null"):
            text += f", closed at {f['closed']}"
        if f.get("base"):
            text += f", base branch `{f['base']}`"
        return text + "."

class Releases:
    """The Kueue releases of each PR: CHANGELOG/ at HEAD, and the cherry-pick PRs in raw/github.

    A release branch often lists the cherry-pick PR, not the original PR. So the
    releases of a PR include the releases of its cherry-picks.
    """

    def __init__(self, code, raw_root):
        self.of = defaultdict(dict)  # PR number -> {version: CHANGELOG file}
        for f in sorted(code.files):
            if not re.fullmatch(r"CHANGELOG/CHANGELOG-\d+\.\d+\.md", f):
                continue
            version = None
            for line in code.read("HEAD", f) or []:
                if m := re.match(r"## (v\d+\.\d+\.\d+)\s*$", line):
                    version = m[1]
                elif version:
                    for pr in re.findall(r"#(\d+)", line):
                        self.of[pr][version] = f
        for path in raw_root.glob("pr-*.md") if raw_root.is_dir() else []:
            with path.open() as fh:
                head = "".join(line for _, line in zip(range(60), fh))
            if (m := re.search(r"automated cherry-pick of ((?:#\d+[, ]*)+)", head)) and path.stem[3:] in self.of:
                for pr in re.findall(r"#(\d+)", m[1]):
                    self.of[pr].update(self.of[path.stem[3:]])

    def minors(self, pr):
        return {v[1:].rsplit(".", 1)[0] for v in self.of.get(pr, {})}

    def backports(self, pr):
        """Return the minor versions of the backports: all except the newest, which has the PR from main."""
        minors = sorted(self.minors(pr), key=lambda m: [int(x) for x in m.split(".")])
        return set(minors[:-1])

    def proof(self, pr):
        found = self.of.get(pr, {})
        versions = sorted(found, key=lambda v: [int(x) for x in v[1:].split(".")])
        files = sorted(set(found.values()))
        return (f"PR #{pr} (or its cherry-pick) is in the release notes of {', '.join(versions)}."
                f"\n\nCheck: `git -C raw/kueue grep -n '#{pr}' HEAD -- {' '.join(files)}`")


def refs(regex, line):
    return {next(g for g in m.groups() if g) for m in regex.finditer(line)}


def check_facts(path, meta, body, first, code, raw):
    """Compare one page with the code at HEAD. Return (base commit, code paths)."""
    pins, paths, seen = Counter(), set(), set()
    for s in meta.get("sources") or []:
        if isinstance(s, dict) and (m := CODE_URL_RE.match(str(s.get("resource", "")))):
            pins[m[1]] += 1
            if m[2]:
                paths.add(m[2].rstrip("/"))

    lines = list(prose_lines(body, first, strip_code=False))
    for n, line in lines:
        history = bool(REMOVED_RE.search(line))
        # Code links: the file must exist at HEAD, and the symbol that the
        # link names must be at the linked line and still in the file.
        for text, url in TEXT_LINK_RE.findall(line):
            m = CODE_URL_RE.match(url)
            if not m or not m[2]:
                continue
            pin, file, lineno = m[1], unquote(m[2]).rstrip("/"), m[3]
            pins[pin] += 1
            paths.add(file)
            if not code.exists(file):
                if (n, file) not in seen and not history:
                    stale(path, n, "code-missing", f"`{file}` does not exist at HEAD", line, code.gone_proof(file))
                seen.add((n, file))
                continue
            symbol = symbol_of(text, file)
            if not symbol or not lineno:
                continue
            name = symbol[-1]
            old = code.read(pin, file) if SHA_RE.fullmatch(pin) else None
            if old and not near(old, int(lineno), symbol):
                target = old[int(lineno) - 1] if int(lineno) <= len(old) else "(the file is shorter)"
                hits = [i + 1 for i, t in enumerate(old) if re.search(rf"\b{re.escape(name)}\b", t)]
                proof = (f"Line {lineno} of `{file}` at {pin[:12]} ({code.url(file, lineno, pin)}) is:\n\n"
                         f"```\n{target.strip()}\n```\n\nIt does not name `{name}`, and no line within 8 lines does.")
                if hits:
                    proof += f" `{name}` is at line {hits[0]}: {code.url(file, hits[0], pin)}."
                stale(path, n, "bad-link", f"`{name}` is not at {file}#L{lineno} at {pin[:8]}: the link was wrong when the page was written", line, proof)
            head = code.read("HEAD", file)
            if head and not history and not near(head, 1, symbol, window=len(head)):
                elsewhere = code.symbol_files(name)
                where = f"; it is in `{elsewhere[0]}`" if len(elsewhere) == 1 else ""
                proof = (f"`git -C raw/kueue grep -n -w {name} HEAD -- {file}` finds nothing. The file at HEAD: {code.url(file)}."
                         + (f" The symbol is in {code.url(elsewhere[0])}." if len(elsewhere) == 1 else ""))
                stale(path, n, "symbol-missing", f"`{name}` is not in `{file}` at HEAD{where}", line, proof)

        # Inline code: file paths, labels and annotations, metrics.
        for span in INLINE_CODE_RE.findall(line):
            span = span.strip()
            if m := REPO_PATH_RE.fullmatch(re.sub(r"(:\d+(-\d+)?|#L\d+(-L\d+)?)$", "", span)):
                file = m[0]
                pkg = re.fullmatch(r"(.*/\w+)\.[A-Z]\w*", file)  # pkg/util/pod.Func
                if code.exists(file) or (pkg and code.exists(pkg[1])):
                    paths.add(pkg[1] if pkg and not code.exists(file) else file)
                elif (not any(x in span for x in ("*", "...", "_output")) and not history
                        and (n, file) not in seen and not code.exists_below(file)):
                    stale(path, n, "path-missing", f"`{file}` does not exist at HEAD", line, code.gone_proof(file))
                    seen.add((n, file))
            if history:
                continue
            for label in LABEL_RE.findall(span):
                if not any(c in span for c in "*<{") and label not in code.labels and not any(
                    label.startswith(c) for c in code.labels if c[-1] in "-/."
                ):
                    proof = (f"`git -C raw/kueue grep -F '{label}' HEAD -- '*.go' '*.yaml' ':!keps' ':!site'` finds nothing "
                             f"at kueue@{code.head[:12]}. KEPs and the site docs do not count, because they are not the code.")
                    stale(path, n, "label-missing", f"`{label}` is not in the Go or YAML code at HEAD", line, proof)
            for metric in METRIC_RE.findall(span):
                name = METRIC_SUFFIX_RE.sub("", metric)
                named = path.name == "metrics.md" or re.search(rf"metric\s+`{metric}`|`{metric}`\s+metric", line)
                if metric == span and named and name not in code.metrics and metric not in code.metrics:
                    short = name.split("_", 1)[1]
                    proof = (f"No `Subsystem` and `Name` pair in `pkg/` registers `{name}` at kueue@{code.head[:12]}. "
                             f"Check: `git -C raw/kueue grep -n 'Name: *\"{short}\"' HEAD -- pkg/`.")
                    stale(path, n, "metric-missing", f"metric `{metric}` is not registered at HEAD", line, proof)

        # Feature gates that the text names.
        if not history and not KUBERNETES_RE.search(line) and not GATE_HISTORY_RE.search(line):
            for m in GATE_MENTION_RE.finditer(line):
                gate = m[1] or m[2]
                if gate not in code.gates:
                    gates_file = "pkg/features/kube_features.go"
                    proof = f"`defaultVersionedFeatureGates` in {code.url(gates_file)} has no `{gate}`."
                    if last := code.last_commit(gates_file, gate):
                        proof += f" The last commit that added or removed the name is {last}."
                    proof += f"\n\nCheck: `git -C raw/kueue grep -n -w {gate} HEAD -- {gates_file}` finds nothing."
                    stale(path, n, "gate-missing", f"feature gate `{gate}` is not registered at HEAD", line, proof)

        # PR and issue states. A correction note ("this page previously said
        # that pr-1 is open") is history.
        if history:
            continue
        plain = CODE_SPAN_RE.sub("", line)
        for m in PR_OPEN_RE.finditer(plain):
            pr = next(g for g in m.groups() if g)
            state = raw.state("pr", pr)
            # "not merged" is true for a PR that was closed without a merge.
            if state == "merged" or (state == "closed" and "merged" not in m[0].lower()):
                stale(path, n, "pr-state", f"PR #{pr} is {state}; the text says that it is open", line, raw.proof("pr", pr))
        for pr in refs(PR_MERGED_RE, plain):
            if raw.state("pr", pr) in ("open", "closed"):
                stale(path, n, "pr-state", f"PR #{pr} is {raw.state('pr', pr)}, not merged; the text says that it is merged", line, raw.proof("pr", pr))
        for issue in refs(ISSUE_OPEN_RE, plain):
            if raw.state("issue", issue) == "closed":
                stale(path, n, "issue-state", f"issue #{issue} is closed; the text says that it is open", line, raw.proof("issue", issue))

    if path.name == "feature-gates.md":
        check_gate_table(path, lines, code)

    checked = meta.get("x-code-commit")
    base = str(checked) if checked else (pins.most_common(1)[0][0] if pins else None)
    return base, {p for p in paths if code.exists(p)}


def check_releases(path, body, first, releases):
    """Find claims that a PR is not released, or not backported, that CHANGELOG/ contradicts.

    The PR of a claim is a PR of the same sentence, else of the sentence before,
    else of the paragraph. A claim without a version uses the versions of its
    sentence ("not backported there" after "release-0.19").
    """
    for n, line in prose_lines(body, first, strip_code=False):
        if line.startswith("[^") or REMOVED_RE.search(line):
            continue
        sentences = SENTENCE_RE.split(line)
        prs_of = [[m[1] for m in GH_REF_RE.finditer(t) if m[1] and m[1] in releases.of] for t in sentences]
        for i, sentence in enumerate(sentences):
            claims = [("future", m) for m in FUTURE_RE.finditer(sentence)]
            claims += [("no-backport", m) for m in NO_BACKPORT_RE.finditer(sentence)]
            if not claims:
                continue
            prs = prs_of[i] or (prs_of[i - 1] if i else []) or sorted({pr for t in prs_of for pr in t})
            for kind, m in claims:
                minor = next((g for g in m.groups() if g), None)
                named = {minor} if minor else set(MINOR_RE.findall(sentence))
                if kind == "no-backport" and not named:
                    continue  # "not backported" without a branch: the script cannot tell which one.
                if kind == "no-backport":
                    wrong = [pr for pr in dict.fromkeys(prs) if releases.backports(pr) & named]
                else:
                    wrong = [pr for pr in dict.fromkeys(prs) if releases.minors(pr) & named or (not named and releases.of[pr])]
                if wrong:
                    what = "not released" if kind == "future" else "not backported"
                    where = f" in {', '.join(sorted(named))}" if named else ""
                    names = ", ".join(f"#{pr}" for pr in wrong)
                    stale(path, n, "release", f"the text says that PR {names} is {what}{where}; the release notes list it",
                          sentence, "\n\n".join(releases.proof(pr) for pr in wrong))


def check_github_changes(path, body, first, wiki, since, raw):
    """Find the PRs and issues that changed state after the page was last checked.

    since is the wiki commit of the last audit of the page, or of its last change.
    The page writer saw raw/github at that commit. A claim about an item that
    changed state since then can be stale, also when no state word is near it.
    """
    seen = set()
    for n, line in prose_lines(body, first, strip_code=False):
        if line.startswith("[^"):
            continue
        for m in GH_REF_RE.finditer(line):
            kind, number = ("pr", m[1]) if m[1] else ("issue", m[2])
            if (kind, number) in seen:
                continue
            seen.add((kind, number))
            if any(f[0] == n and f"#{number}" in f[2] for f in facts.get(path, [])):
                continue  # The state check found it already.
            now, old = raw.state(kind, number), Raw.old_state(wiki, since, kind, number)
            if now and old and now != old:
                name = f"PR #{number}" if kind == "pr" else f"issue #{number}"
                proof = (raw.proof(kind, number) + f"\n\nCheck: `git show {since[:12]}:raw/github/{kind}-{number}.md"
                         f" | grep -m1 '^state:'` prints `state: {old}`.")
                stale(path, n, f"{kind}-changed", f"{name} was {old} when the page was last checked "
                      f"(wiki commit {since[:8]}); it is {now} now. Check what the page says about it", line, proof)


def check_gate_table(path, lines, code):
    """Compare the full stage table with defaultVersionedFeatureGates."""
    rows = {}
    for n, line in lines:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 3 and "kube_features.go#L" in cells[2] and (m := re.fullmatch(r"`(\w+)`", cells[0])):
            rows[m[1]] = (n, line, re.sub(r"\*\*|\s+", " ", cells[1]).strip())
    if not rows:
        return
    gates_file = "pkg/features/kube_features.go"
    source = code.read("HEAD", gates_file) or []

    def spec(gate):
        hit = next((i + 1 for i, t in enumerate(source) if t.startswith(f"\t{gate}: {{")), None)
        return f"The spec of `{gate}` at HEAD: {code.url(gates_file, hit)}." if hit else ""

    for gate, (n, line, history) in rows.items():
        if gate not in code.gates:
            stale(path, n, "gate-table", f"`{gate}` is in the stage table, but not registered at HEAD", line,
                  f"`defaultVersionedFeatureGates` in {code.url(gates_file)} has no `{gate}`.")
        elif history.replace("->", "→") != code.gates[gate]:
            stale(path, n, "gate-table", f"`{gate}`: the table says {history!r}; the code says {code.gates[gate]!r}", line, spec(gate))
    for gate in sorted(set(code.gates) - set(rows)):
        stale(path, 0, "gate-table", f"`{gate}` is registered at HEAD, but not in the stage table", "", spec(gate))


# ---------------------------------------------------------------- report


def read_errata(folder, wiki):
    """Return {page path: [report file, ...]} for the open reports in errata/.

    errata/ is gitignored: it holds the local reports of the maintainer. A
    report names its page in the title or in the "Page" section. The audit
    sets "status: fixed" or "status: rejected" in the frontmatter when it is
    done with a report.
    """
    out = defaultdict(list)
    for report_file in sorted(folder.glob("*.md")) if folder.is_dir() else []:
        text = report_file.read_text()
        if ERRATA_DONE_RE.search(text.split("\n---\n", 1)[0]):
            continue
        pages = ERRATA_PAGE_RE.findall(text)
        if not pages:
            report("warning", report_file, 1, "the errata report names no wiki/<page>.md")
            continue
        page = wiki.parent / pages[0]
        if not page.exists():
            report("warning", report_file, 1, f"{pages[0]} does not exist")
        out[page].append(report_file)
    return out


def rank(pages, errata):
    """Sort the pages: errata reports, fact findings, changes after the audit, never audited, oldest audit."""
    def key(p):
        info = pages[p]
        return (-len(errata.get(p, [])), -len(facts.get(p, [])), -(info["churn"] or 0) - info["edits"],
                bool(info["checked"]), info["audited"], info["generated"], str(p))
    return sorted(pages, key=key)


def write_report(out, pages, errata, code, wiki):
    order = rank(pages, errata)
    checked = sum(1 for p in pages if pages[p]["checked"])
    n_facts = sum(len(v) for v in facts.values())
    kinds = Counter(f[1] for v in facts.values() for f in v)
    head = code.head
    rel = lambda p: Path(os.path.relpath(p.resolve(), Path(out).resolve().parent)).as_posix()

    lines = [
        "# Wiki status",
        "",
        "`scripts/lint_wiki.py --report` wrote this file. It is a local file: do not commit it.",
        "",
        "The wiki can contain errors. The code is the truth. This file lists what a script can find:",
        "code links, file paths, labels, metrics, feature gates, PR states and releases that disagree with the code at HEAD,",
        "and PRs and issues that changed state after the last check of the page.",
        "A page can be wrong also when this file lists nothing for it.",
        "",
        f"- Date: {datetime.now(timezone.utc).strftime('%Y-%m-%d')}",
        f"- Kueue commit: [`{head[:12]}`](https://github.com/kubernetes-sigs/kueue/commit/{head})",
        f"- Pages: {len(pages)}. Pages checked against the code (`x-code-commit`): {checked}.",
        f"- Fact findings: {n_facts} on {len(facts)} pages."
        + (" " + ", ".join(f"`{k}` {v}" for k, v in kinds.most_common()) + "." if kinds else ""),
        f"- Format: {findings['error']} errors, {findings['warning']} warnings.",
        "",
        "## Pages in audit order",
        "",
        "\"Checked at\" is the `x-code-commit` of the page: the Kueue commit that an audit checked the full page against.",
        "If an audit did not check the page, it shows the commit of the code links of the page.",
        "\"Code changes\" is the number of Kueue commits after that commit that changed the code of the page (tests do not count).",
        "\"Wiki edits\" is the number of wiki commits that changed the page after its audit: text that no audit checked.",
        "",
        "| Page | Checked at | Audited on | Code changes | Wiki edits | Fact findings |",
        "| :--- | :--- | :--- | ---: | ---: | ---: |",
    ]
    for p in order:
        info = pages[p]
        base = info["base"]
        if info["checked"]:
            at = f"`{base[:8]}`"
        else:
            at = f"not checked (links at `{base[:8]}`)" if base else "not checked (no code links)"
        churn = "" if info["churn"] is None else str(info["churn"])
        audited = datetime.fromtimestamp(info["audited"], timezone.utc).strftime("%Y-%m-%d") if info["audited"] else ""
        lines.append(f"| [{p.stem}]({rel(p)}) | {at} | {audited} | {churn} | {info['edits'] or ''} | {len(facts.get(p, []))} |")
    if facts:
        lines += ["", "## Fact findings", ""]
        for p in order:
            if facts.get(p):
                lines += [f"### [{p.stem}]({rel(p)})", ""]
                for n, kind, msg, quote, proof in sorted(facts[p]):
                    lines.append(f"- L{n} `{kind}`: {msg}")
                    if quote:
                        lines.append(f"  - Text: {quote.splitlines()[0][:200]}")
                    if proof:
                        lines.append("  - Proof: " + proof.replace("\n\n", " ").replace("\n", " "))
                lines.append("")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("\n".join(lines).rstrip() + "\n")


# ---------------------------------------------------------------- main


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("targets", nargs="*", default=["wiki"])
    ap.add_argument("--no-facts", action="store_true")
    ap.add_argument("--report")
    ap.add_argument("--queue", type=int)
    ap.add_argument("--code", default="raw/kueue")
    args = ap.parse_args()

    targets = [Path(t) for t in args.targets]
    if len(targets) == 1 and targets[0].is_dir():
        wiki = targets[0]
        files = sorted(wiki.rglob("*.md"))
    else:
        files = targets
        wiki = files[0].parent
    code = None
    if not args.no_facts:
        if (Path(args.code) / ".git").exists():
            code = Code(Path(args.code))
        else:
            print(f"warning: {args.code} is not a Git repository; the fact checks are off", file=sys.stderr)
    raw = Raw(wiki.parent / "raw" / "github")
    history = Wiki(wiki.parent) if code and (wiki.parent / ".git").exists() else None
    releases = Releases(code, raw.root) if code else None
    quiet = args.queue is not None
    if quiet:
        global report
        report = lambda level, *a: findings.__setitem__(level, findings[level] + 1)  # noqa: E731

    pages = {}
    for path in files:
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
            check_page(path, meta, body, first, code)
            if code:
                base, paths = check_facts(path, meta, body, first, code, raw)
                check_releases(path, body, first, releases)
                audit = history.last_audit(path) if history and meta.get("x-code-commit") else None
                since = audit[0] if audit else history and history.last_change(path)
                if since:
                    check_github_changes(path, body, first, history, since, raw)
                pages[path] = {
                    "base": base,
                    "checked": bool(meta.get("x-code-commit")),
                    "churn": code.churn(base, paths) if base and SHA_RE.fullmatch(base) else None,
                    # Commits that changed the page after its audit: text that no audit checked.
                    "edits": history.edits_after(audit[0], path) if audit else 0,
                    "audited": audit[1] if audit else 0,
                    "generated": str((meta.get("generated") or {}).get("at", "")),
                }

    errata = read_errata(wiki.parent / "errata", wiki)
    if quiet:
        order = rank(pages, errata)
        for p in order[: sum(1 for p in order if errata.get(p)) + args.queue]:
            print(p)
        return
    for p in sorted(facts):
        for n, kind, msg, *_ in sorted(facts[p]):
            print(f"stale: {p}:{n}: {kind}: {msg}")
    if args.report and code:
        write_report(args.report, pages, errata, code, wiki)
    n_facts = sum(len(v) for v in facts.values())
    summary = f"{findings['error']} errors, {findings['warning']} warnings"
    if code:
        summary += f", {n_facts} fact findings on {len(facts)} pages (code at {code.head[:8]})"
    print(summary)
    sys.exit(1 if findings["error"] else 0)


if __name__ == "__main__":
    main()
