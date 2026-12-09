"""Render one GitHub issue or pull request (GraphQL JSON) as Markdown.

The output is for agents and people:

- YAML frontmatter with the metadata, so that a `grep` or `yq` query finds
  items (for example `participants:.*"reruno"` or `unresolved_threads: [1-9]`).
- One timeline in time order: comments, reviews and events. Each entry has
  its permalink.
- Review threads, each with its file and line, its status (resolved,
  outdated), the diff hunk one time, and all replies.

Bot comments become one line. Hidden (minimized) comments show no body.
The output is deterministic: the same input gives the same bytes, so a sync
with no real change makes no diff.
"""

from __future__ import annotations

import json
import re

# Logins of accounts that are bots but are not of the GraphQL type `Bot`.
BOT_LOGINS = {
    "k8s-ci-robot", "k8s-triage-robot", "k8s-infra-cherrypick-robot",
    "kubernetes-prow", "kubernetes-prow-robot", "fejta-bot", "k8s-github-robot",
}
# Bots whose comments carry no information for the wiki.
DROP_LOGINS = {"netlify"}
# Bots whose cross-references are noise. Event actors carry no type, so the
# script knows them only by login.
BOT_CROSS_REF_LOGINS = {"coderabbitai", "netlify", "dependabot", "github-actions"}

BOT_LINE_CHARS = 240     # Length of a bot comment on one line.
BOT_BODY_CHARS = 2000    # Length of a bot comment in a review thread.
HUNK_LINES = 12          # Last lines of the diff hunk to show.

FENCE = re.compile(r"^\s*(```|~~~)")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
DETAILS = re.compile(r"<details>.*?</details>", re.S | re.I)
HTML_TAG = re.compile(r"</?[A-Za-z][A-Za-z0-9]*\b[^>]*>")
MENTION = re.compile(r"(?<![\w@/.`-])@([A-Za-z0-9][A-Za-z0-9-]{0,38})(?![\w/-])")
INLINE_CODE = re.compile(r"`[^`\n]*`")


def render(item: dict, repo: str) -> str:
    is_pr = item["__typename"] == "PullRequest"
    parts = [frontmatter(item, is_pr), f"# {'PR' if is_pr else 'Issue'} #{item['number']}: {item['title'].strip()}", ""]
    parts += ["## Description", "", body_md(item.get("body")) or "_No description._", ""]
    if is_pr and item["state"] == "OPEN":
        parts += checks_md(item)
    if is_pr:
        parts += files_md(item)
    parts += timeline_md(item, repo)
    if is_pr:
        parts += threads_md(item)
    return "\n".join(parts).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Frontmatter
# ---------------------------------------------------------------------------

def frontmatter(item: dict, is_pr: bool) -> str:
    nodes = lambda c: (item.get(c) or {}).get("nodes") or []  # noqa: E731
    state = item["state"].lower()
    fm: dict = {
        "kind": "pr" if is_pr else "issue",
        "number": item["number"],
        "title": item["title"].strip(),
        "url": item["url"],
        "state": state,
    }
    if not is_pr and item.get("stateReason") and state == "closed":
        fm["state_reason"] = item["stateReason"].lower()
    if is_pr:
        fm["draft"] = item["isDraft"]
    fm |= {
        "author": login(item.get("author")),
        "author_association": item.get("authorAssociation"),
        "created": item["createdAt"],
        "updated": item["updatedAt"],
        "closed": item.get("closedAt"),
    }
    if is_pr:
        rollup = head_rollup(item)
        fm |= {
            "merged": item.get("mergedAt"),
            "merged_by": login(item.get("mergedBy")) if item.get("mergedBy") else None,
            "base": item.get("baseRefName"),
            "head": item.get("headRefName"),
            "head_sha": item.get("headRefOid"),
            "merge_commit": (item.get("mergeCommit") or {}).get("oid"),
        }
        if state == "open":
            fm |= {"mergeable": item.get("mergeable"), "ci": rollup.get("state"),
                   "ci_failing": [name for name, _ in failing_checks(rollup)],
                   "review_decision": item.get("reviewDecision")}
    fm |= {
        "labels": [n["name"] for n in nodes("labels")],
        "milestone": (item.get("milestone") or {}).get("title"),
        "assignees": [n["login"] for n in nodes("assignees")],
    }
    if is_pr:
        fm["requested_reviewers"] = [reviewer(n["requestedReviewer"]) for n in nodes("reviewRequests")
                                     if n.get("requestedReviewer")]
    fm["participants"] = sorted({n["login"] for n in nodes("participants")
                                 if n["login"] not in BOT_LOGINS | BOT_CROSS_REF_LOGINS | DROP_LOGINS},
                                key=str.lower)
    fm["mentioned"] = mentions(item)
    if is_pr:
        threads = nodes("reviewThreads")
        fm |= {
            "closes": [n["number"] for n in nodes("closingIssuesReferences")],
            "review_threads": len(threads),
            "unresolved_threads": sum(1 for t in threads if not t["isResolved"]),
            "changed_files": item.get("changedFiles"),
            "additions": item.get("additions"),
            "deletions": item.get("deletions"),
        }
    else:
        fm |= {
            "issue_type": (item.get("issueType") or {}).get("name"),
            "parent": (item.get("parent") or {}).get("number"),
            "sub_issues": [n["number"] for n in nodes("subIssues")],
            "closed_by": [n["number"] for n in nodes("closedByPullRequestsReferences")],
            "reactions": (item.get("reactions") or {}).get("totalCount", 0),
        }
    fm["comments"] = len(nodes("comments"))
    lines = ["---"] + [f"{k}: {yaml_value(v)}" for k, v in fm.items()] + ["---", ""]
    return "\n".join(lines)


PLAIN = re.compile(r"[A-Z][A-Z_]*|[a-z][a-z_]*|\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")
YAML_WORDS = {"null", "true", "false", "yes", "no", "on", "off", "y", "n"}


def yaml_value(v) -> str:
    """Write enums, words and timestamps plain. JSON quotes all other strings,
    and JSON is valid YAML for these values."""
    if isinstance(v, str) and PLAIN.fullmatch(v) and v.lower() not in YAML_WORDS:
        return v
    return json.dumps(v, ensure_ascii=False)


def mentions(item: dict) -> list[str]:
    texts = [(item.get("author"), item.get("body"))]
    texts += [(c.get("author"), c.get("body")) for c in (item.get("comments") or {}).get("nodes", [])]
    texts += [(r.get("author"), r.get("body")) for r in (item.get("reviews") or {}).get("nodes", [])]
    for t in (item.get("reviewThreads") or {}).get("nodes", []):
        texts += [(c.get("author"), c.get("body")) for c in t["comments"]["nodes"]]
    found = set()
    for author, text in texts:
        if text and not is_bot(author):
            found |= {m.lower() for m in MENTION.findall(INLINE_CODE.sub("", without_code(text)))}
    return sorted(found)


# ---------------------------------------------------------------------------
# Body text
# ---------------------------------------------------------------------------

def login(actor: dict | None) -> str:
    return (actor or {}).get("login") or "ghost"


def reviewer(r: dict) -> str:
    return r.get("login") or f"team:{r.get('slug')}"


def is_bot(actor: dict | None) -> bool:
    return bool(actor) and (actor.get("__typename") == "Bot" or actor.get("login") in BOT_LOGINS)


def outside_code(text: str):
    """Yield (line, in_code) for each line. Fenced code blocks count as code."""
    in_code = False
    for line in text.split("\n"):
        if FENCE.match(line):
            yield line, True
            in_code = not in_code
            continue
        yield line, in_code


def without_code(text: str) -> str:
    return "\n".join(line for line, code in outside_code(text) if not code)


def clean(text: str | None, bot: bool = False) -> str:
    """Remove HTML comments and, for bots, collapsible blocks and images."""
    if not text:
        return ""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = HTML_COMMENT.sub("", text)
    if bot:
        text = HTML_TAG.sub("", DETAILS.sub("", text))
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def body_md(text: str | None, bot: bool = False) -> str:
    """Clean a body and move its headings below the levels of this file."""
    out = []
    for line, code in outside_code(clean(text, bot)):
        heading = re.match(r"(#{1,3})\s", line)
        if not code and heading:
            line = "####" + line[len(heading.group(1)):]  # Levels 1 to 3 become level 4.
        out.append(line)
    return "\n".join(out).strip()


def one_line(text: str | None, limit: int = BOT_LINE_CHARS) -> str:
    text = re.sub(r"^[>\s]*(\[![A-Z]+\])?", "", clean(text, bot=True), flags=re.M)
    flat = " ".join(text.split())
    return flat if len(flat) <= limit else flat[: limit - 1].rstrip() + "…"


def indent(text: str, prefix: str = "  ") -> str:
    return "\n".join(prefix + line if line else line for line in text.split("\n"))


# ---------------------------------------------------------------------------
# Sections
# ---------------------------------------------------------------------------

def head_rollup(item: dict) -> dict:
    commits = (item.get("commits") or {}).get("nodes") or []
    return (commits[0]["commit"].get("statusCheckRollup") or {}) if commits else {}


def failing_checks(rollup: dict) -> list[tuple[str, str]]:
    """Return (name, log URL) of each failed check of the head commit."""
    out = []
    for c in (rollup.get("contexts") or {}).get("nodes") or []:
        if c.get("__typename") == "CheckRun" and c.get("conclusion") in ("FAILURE", "TIMED_OUT", "STARTUP_FAILURE"):
            out.append((c["name"], c.get("detailsUrl") or ""))
        elif (c.get("__typename") == "StatusContext" and c.get("state") in ("FAILURE", "ERROR")
              and c["context"] != "tide"):  # `tide` is the Prow merge pool, not a test.
            out.append((c["context"], c.get("targetUrl") or ""))
    return sorted(out)


def checks_md(item: dict) -> list[str]:
    failing = failing_checks(head_rollup(item))
    if not failing:
        return []
    return ["## Failing checks", ""] + [f"- `{name}` · [log]({url})" if url else f"- `{name}`"
                                        for name, url in failing] + [""]


def files_md(item: dict) -> list[str]:
    files = (item.get("files") or {}).get("nodes") or []
    total = item.get("changedFiles") or len(files)
    out = [f"## Changed files ({total}, +{item.get('additions', 0)}/-{item.get('deletions', 0)})", ""]
    out += [f"- `{f['path']}` (+{f['additions']}/-{f['deletions']})" for f in files]
    if total > len(files):
        out.append(f"- … and {total - len(files)} more files")
    return out + [""]


def timeline_md(item: dict, repo: str) -> list[str]:
    """Merge comments, reviews and events into one list, oldest first."""
    entries: list[tuple[str, int, list[str]]] = []  # (time, order, lines)
    for c in (item.get("comments") or {}).get("nodes") or []:
        entries.append((c["createdAt"], 0, comment_entry(c)))
    for r in (item.get("reviews") or {}).get("nodes") or []:
        lines = review_entry(r)
        if lines:
            entries.append((r.get("submittedAt") or r["createdAt"], 1, lines))
    for group in group_label_events((item.get("timelineItems") or {}).get("nodes") or []):
        lines = event_entry(group, item, repo)
        if lines:
            entries.append((group[0]["createdAt"], 2, lines))
    if not entries:
        return []
    out = ["## Timeline", ""]
    for _, _, lines in sorted(entries, key=lambda e: (e[0], e[1])):
        if len(lines) == 2 and out[-1] == "" and out[-2].startswith("- "):
            out.pop()  # Keep one-line entries together as one list.
        out += lines
    return out


def comment_entry(c: dict) -> list[str]:
    who = login(c.get("author"))
    if who in DROP_LOGINS:
        return []
    if c.get("isMinimized"):
        return [f"- {c['createdAt']} · @{who} · comment hidden ({(c.get('minimizedReason') or 'minimized').lower()}) · [link]({c['url']})", ""]
    if is_bot(c.get("author")):
        return [f"- {c['createdAt']} · @{who} (bot): {one_line(c.get('body'))} · [link]({c['url']})", ""]
    edited = " · edited" if c.get("lastEditedAt") else ""
    return [f"### {c['createdAt']} · @{who} commented{edited} · [link]({c['url']})", "",
            body_md(c.get("body")) or "_Empty comment._", ""]


REVIEW_VERB = {
    "APPROVED": "approved", "CHANGES_REQUESTED": "requested changes",
    "COMMENTED": "reviewed", "DISMISSED": "reviewed (dismissed)", "PENDING": "has a pending review",
}


def review_entry(r: dict) -> list[str]:
    who = login(r.get("author"))
    verb = REVIEW_VERB.get(r["state"], r["state"].lower())
    when = r.get("submittedAt") or r["createdAt"]
    body = body_md(r.get("body"), bot=is_bot(r.get("author")))
    if r["state"] == "PENDING":
        return []
    if not body:
        # A review with no body and only inline comments: the threads show it.
        if r["state"] == "COMMENTED":
            return []
        return [f"- {when} · @{who} {verb} · [link]({r['url']})", ""]
    if is_bot(r.get("author")):
        return [f"- {when} · @{who} (bot) {verb}: {one_line(r.get('body'))} · [link]({r['url']})", ""]
    return [f"### {when} · @{who} {verb} · [link]({r['url']})", "", body, ""]


def group_label_events(events: list[dict]) -> list[list[dict]]:
    """Join label events of one actor within one minute into one group."""
    groups: list[list[dict]] = []
    for e in events:
        if not e or "createdAt" not in e:
            continue
        prev = groups[-1][-1] if groups else None
        if (prev and e["__typename"] in ("LabeledEvent", "UnlabeledEvent")
                and prev["__typename"] in ("LabeledEvent", "UnlabeledEvent")
                and login(e.get("actor")) == login(prev.get("actor"))
                and e["createdAt"][:16] == prev["createdAt"][:16]):
            groups[-1].append(e)
        else:
            groups.append([e])
    return groups


def event_entry(group: list[dict], item: dict, repo: str) -> list[str]:
    e = group[0]
    t = e["__typename"]
    who = login(e.get("actor"))
    if t in ("LabeledEvent", "UnlabeledEvent"):
        added = [f"`{g['label']['name']}`" for g in group if g["__typename"] == "LabeledEvent" and g.get("label")]
        removed = [f"`{g['label']['name']}`" for g in group if g["__typename"] == "UnlabeledEvent" and g.get("label")]
        what = "; ".join(s for s in (
            f"added {', '.join(added)}" if added else "",
            f"removed {', '.join(removed)}" if removed else "") if s)
        text = f"labels: {what}"
    elif t == "CrossReferencedEvent":
        src = e.get("source") or {}
        if not src.get("number") or who in BOT_CROSS_REF_LOGINS:
            return []  # Bots cross-reference many PRs in their summaries.
        kind = "PR" if src.get("__typename") == "PullRequest" else "issue"
        other = src["repository"]["nameWithOwner"]
        prefix = "" if other == repo else f"{other} "
        text = f"referenced in {prefix}{kind} [#{src['number']}]({src['url']})"
    elif t == "ClosedEvent":
        reason = f" ({e['stateReason'].lower()})" if e.get("stateReason") and item["__typename"] == "Issue" else ""
        text = f"closed this{reason}"
    elif t == "ReopenedEvent":
        text = "reopened this"
    elif t == "MergedEvent":
        text = "merged this"
    elif t == "ReviewRequestedEvent":
        if not e.get("requestedReviewer"):
            return []
        text = f"requested a review from @{reviewer(e['requestedReviewer'])}"
    elif t in ("AssignedEvent", "UnassignedEvent"):
        target = login(e.get("assignee"))
        text = f"{'assigned' if t == 'AssignedEvent' else 'unassigned'} @{target}"
    elif t == "HeadRefForcePushedEvent":
        text = "force-pushed the head branch"
    elif t == "ReadyForReviewEvent":
        text = "marked this ready for review"
    elif t == "ConvertToDraftEvent":
        text = "converted this to a draft"
    elif t == "RenamedTitleEvent":
        text = f"changed the title from {json.dumps(e.get('previousTitle', ''), ensure_ascii=False)}"
    elif t == "MarkedAsDuplicateEvent":
        canonical = (e.get("canonical") or {}).get("number")
        text = f"marked this as a duplicate of #{canonical}" if canonical else "marked this as a duplicate"
    elif t == "MilestonedEvent":
        text = f"set the milestone to {e.get('milestoneTitle')}"
    else:
        return []
    return [f"- {e['createdAt']} · @{who} {text}", ""]


def threads_md(item: dict) -> list[str]:
    threads = (item.get("reviewThreads") or {}).get("nodes") or []
    if not threads:
        return []
    threads = sorted(threads, key=lambda t: t["comments"]["nodes"][0]["createdAt"] if t["comments"]["nodes"] else "")
    open_count = sum(1 for t in threads if not t["isResolved"])
    out = [f"## Review threads ({len(threads)}, {open_count} unresolved)", ""]
    for t in threads:
        comments = t["comments"]["nodes"]
        if not comments:
            continue
        line = t.get("line") or t.get("originalLine")
        start = t.get("startLine")
        where = t["path"] + (f":{start}-{line}" if start and line and start != line else f":{line}" if line else "")
        status = ["resolved" + (f" by @{t['resolvedBy']['login']}" if t.get("resolvedBy") else "")
                  if t["isResolved"] else "unresolved"]
        if t["isOutdated"]:
            status.append("outdated")
        out += [f"### `{where}` · {' · '.join(status)} · [link]({comments[0]['url']})", ""]
        hunk = (comments[0].get("diffHunk") or "").split("\n")
        if hunk != [""]:
            out += ["```diff", *hunk[-HUNK_LINES:], "```", ""]
        for c in comments:
            out += thread_comment(c)
    return out


def thread_comment(c: dict) -> list[str]:
    who = login(c.get("author"))
    head = f"- {c['createdAt']} · @{who}"
    if c.get("isMinimized"):
        return [f"{head} · comment hidden · [link]({c['url']})", ""]
    bot = is_bot(c.get("author"))
    body = body_md(c.get("body"), bot=bot)
    if bot and len(body) > BOT_BODY_CHARS:
        body = body[:BOT_BODY_CHARS].rstrip() + " …"
    edited = " · edited" if c.get("lastEditedAt") and not bot else ""
    return [f"{head}{' (bot)' if bot else ''}{edited} · [link]({c['url']}):", "", indent(body or "_Empty comment._"), ""]
