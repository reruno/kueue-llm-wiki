#!/usr/bin/env python3
"""Mirror the issues and pull requests of a GitHub repository as Markdown.

The script works in two stages:

1. Fetch: the GitHub GraphQL API gives each item with its comments, reviews,
   review threads, timeline events and changed files. The script writes one
   gzipped JSON file for each item into the cache (gitignored).
2. Render: `render_gh.py` makes one Markdown file for each item from the cache,
   in `raw/github/{issue,pr}-<n>.md`.

Because the cache keeps the full API data, a change to the Markdown format
needs only `render`. It needs no new download.

Commands:

  sync      Default. Runs `seed`. Lists the items that changed after the
            last sync (REST, filtered by `since`; it skips the items that
            the state has at the same time). Adds all open PRs, and the
            items that new text mentions (see "What changes updatedAt"
            below). Fetches them and renders them.
  backfill  Fetches each known item that has no cache file of the current
            schema. You can stop it and start it again; it continues.
  render    Renders all Markdown files from the cache. Uses no network.
  seed      Downloads the latest cache release (see `pack`) and takes from it
            only the items that the local cache does not have, or has in an
            older version. `sync` and `backfill` run it first, so you do not
            need to run it by hand. It costs one API call when there is no
            new release. Set SEED=false to skip it.
  pack      Writes the cache as release assets (cache.tar and
            cache-manifest.json) into .cache/github/release/.
            scripts/publish_cache.sh uploads them.

Environment:

  GITHUB_TOKEN or GH_TOKEN   Required for GraphQL. `.env` in the repo root is read.
  REPO                       owner/name. Default: kubernetes-sigs/kueue. One
                             checkout mirrors one repository: raw/github/ and
                             the cache have no folder for each repository.
  CACHE_DIR                  Default: <repo root>/.cache/github.
  WORKERS                    Parallel GraphQL requests. Default: 2.
  BATCH                      Items in one GraphQL request. Default: 10.
  MAX_ITEMS                  Limit for one run (0 = no limit). A limited
                             sync does not move the high-water mark.
  REFRESH_OPEN               "false" stops the refresh of open PRs.
  CACHE_RELEASE_REPO         The repo with the cache releases.
                             Default: reruno/kueue-llm-wiki.
  SEED                       "false" stops `sync` and `backfill` from running `seed`.

What changes updatedAt (measured on 8,948 items on 2026-12-09):

  GitHub changes the `updatedAt` of an issue or PR for each new comment,
  comment edit, review, inline review comment, label, assignment, review
  request, title change, close, reopen, merge, force-push and draft change.
  The listing finds these items. The script never stops to watch an item,
  also when the item is closed or merged.

  GitHub does NOT change `updatedAt` for:
  - CI results (35% of the checks finished after the PR `updatedAt`).
  - A mention from another issue or PR (27% of "referenced in" events).
  - Some edits of inline review comments (10 of 3,808).
  - Resolving a review thread (not measurable: the API gives no time).
  Thus `sync` fetches all open PRs on each run, and the items that new text
  mentions. Inline-comment edits and thread resolutions on closed PRs
  appear at the next activity on that PR.

Example:

  python3 scripts/collect_gh.py sync
  python3 scripts/collect_gh.py backfill
  python3 scripts/collect_gh.py render
"""

from __future__ import annotations

import calendar
import gzip
import io
import json
import os
import re
import sys
import tarfile
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from http.client import IncompleteRead
from pathlib import Path
from typing import Any, Iterator

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_gh  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent

# Increase SCHEMA when the GraphQL query changes, so that `backfill` fetches
# each item again.
SCHEMA = 2

API = "https://api.github.com"
FILES_MAX_PAGES = 3  # Keep at most 300 changed files for one PR.


def load_dotenv() -> None:
    """Read KEY=VALUE lines from .env. Values in the environment win."""
    env = REPO_ROOT / ".env"
    if not env.exists():
        return
    for line in env.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        if key and key not in os.environ:
            os.environ[key] = value.strip().strip('"').strip("'")


load_dotenv()

REPO = os.environ.get("REPO", "kubernetes-sigs/kueue")
CACHE_ROOT = Path(os.environ.get("CACHE_DIR", REPO_ROOT / ".cache" / "github"))
OUTPUT_ROOT = REPO_ROOT / "raw" / "github"
WORKERS = int(os.environ.get("WORKERS", "2"))  # More workers hit the secondary rate limit.
BATCH = int(os.environ.get("BATCH", "10"))
MAX_ITEMS = int(os.environ.get("MAX_ITEMS", "0"))
REFRESH_OPEN = os.environ.get("REFRESH_OPEN", "true").lower() != "false"
CACHE_RELEASE_REPO = os.environ.get("CACHE_RELEASE_REPO", "reruno/kueue-llm-wiki")
SEED = os.environ.get("SEED", "true").lower() != "false"
RELEASE_PREFIX = "cache-"


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


# ---------------------------------------------------------------------------
# GraphQL query
# ---------------------------------------------------------------------------

ACTOR = "author { login __typename } authorAssociation"
COMMENT_FIELDS = f"databaseId url {ACTOR} createdAt lastEditedAt body isMinimized minimizedReason"
REVIEW_FIELDS = f"databaseId url {ACTOR} state submittedAt createdAt body"
THREAD_COMMENT_FIELDS = (
    f"databaseId url {ACTOR} createdAt lastEditedAt body diffHunk isMinimized "
    "pullRequestReview { databaseId } replyTo { databaseId }"
)
THREAD_FIELDS = (
    "id isResolved isOutdated resolvedBy { login } path line originalLine startLine "
    f"diffSide subjectType comments(first: 50) {{ totalCount pageInfo {{ hasNextPage endCursor }} "
    f"nodes {{ {THREAD_COMMENT_FIELDS} }} }}"
)
FILE_FIELDS = "path additions deletions"
ISSUE_EVENTS = """__typename
  ... on LabeledEvent { createdAt actor { login } label { name } }
  ... on UnlabeledEvent { createdAt actor { login } label { name } }
  ... on CrossReferencedEvent { createdAt actor { login } source {
      ... on Issue { __typename number url repository { nameWithOwner } }
      ... on PullRequest { __typename number url repository { nameWithOwner } } } }
  ... on ClosedEvent { createdAt actor { login } stateReason }
  ... on ReopenedEvent { createdAt actor { login } }
  ... on AssignedEvent { createdAt actor { login } assignee { ... on User { login } ... on Bot { login } } }
  ... on UnassignedEvent { createdAt actor { login } assignee { ... on User { login } ... on Bot { login } } }
  ... on RenamedTitleEvent { createdAt actor { login } previousTitle currentTitle }
  ... on MarkedAsDuplicateEvent { createdAt actor { login } canonical {
      ... on Issue { number } ... on PullRequest { number } } }
  ... on MilestonedEvent { createdAt actor { login } milestoneTitle }"""
PR_EVENTS = ISSUE_EVENTS + """
  ... on MergedEvent { createdAt actor { login } }
  ... on ReviewRequestedEvent { createdAt actor { login } requestedReviewer {
      ... on User { login } ... on Team { slug } ... on Bot { login } } }
  ... on HeadRefForcePushedEvent { createdAt actor { login } }
  ... on ReadyForReviewEvent { createdAt actor { login } }
  ... on ConvertToDraftEvent { createdAt actor { login } }"""
ISSUE_EVENT_TYPES = (
    "LABELED_EVENT UNLABELED_EVENT CROSS_REFERENCED_EVENT CLOSED_EVENT REOPENED_EVENT "
    "ASSIGNED_EVENT UNASSIGNED_EVENT RENAMED_TITLE_EVENT MARKED_AS_DUPLICATE_EVENT MILESTONED_EVENT"
)
PR_EVENT_TYPES = ISSUE_EVENT_TYPES + (
    " MERGED_EVENT REVIEW_REQUESTED_EVENT HEAD_REF_FORCE_PUSHED_EVENT"
    " READY_FOR_REVIEW_EVENT CONVERT_TO_DRAFT_EVENT"
)


def item_types(types: str) -> str:
    return f", itemTypes: [{types.replace(' ', ', ')}]"


def conn(name: str, fields: str, args: str = "first: 100") -> str:
    return f"{name}({args}) {{ totalCount pageInfo {{ hasNextPage endCursor }} nodes {{ {fields} }} }}"


# Connections that can need more pages: {type: {name: (node fields, extra arguments)}}.
CONNECTIONS = {
    "Issue": {
        "comments": (COMMENT_FIELDS, ""),
        "timelineItems": (ISSUE_EVENTS, item_types(ISSUE_EVENT_TYPES)),
    },
    "PullRequest": {
        "comments": (COMMENT_FIELDS, ""),
        "timelineItems": (PR_EVENTS, item_types(PR_EVENT_TYPES)),
        "reviews": (REVIEW_FIELDS, ""),
        "reviewThreads": (THREAD_FIELDS, ""),
        "files": (FILE_FIELDS, ""),
    },
}

COMMON_FIELDS = f"""id number title url state createdAt updatedAt closedAt {ACTOR} body
  labels(first: 50) {{ nodes {{ name }} }}
  assignees(first: 20) {{ nodes {{ login }} }}
  milestone {{ title }}
  participants(first: 100) {{ nodes {{ login }} }}
  {conn("comments", COMMENT_FIELDS)}"""

ITEM_FRAGMENT = f"""fragment Item on IssueOrPullRequest {{
  __typename
  ... on Issue {{
    {COMMON_FIELDS}
    {conn("timelineItems", ISSUE_EVENTS, "first: 100" + item_types(ISSUE_EVENT_TYPES))}
    stateReason
    issueType {{ name }}
    parent {{ number }}
    subIssues(first: 50) {{ nodes {{ number }} }}
    closedByPullRequestsReferences(first: 10) {{ nodes {{ number }} }}
    reactions {{ totalCount }}
  }}
  ... on PullRequest {{
    {COMMON_FIELDS}
    {conn("timelineItems", PR_EVENTS, "first: 100" + item_types(PR_EVENT_TYPES))}
    isDraft mergedAt mergedBy {{ login }} mergeCommit {{ oid }}
    headRefName headRefOid baseRefName mergeable reviewDecision
    additions deletions changedFiles
    reviewRequests(first: 20) {{ nodes {{ requestedReviewer {{
      ... on User {{ login }} ... on Team {{ slug }} ... on Bot {{ login }} }} }} }}
    closingIssuesReferences(first: 10) {{ nodes {{ number }} }}
    commits(last: 1) {{ nodes {{ commit {{ statusCheckRollup {{ state contexts(first: 100) {{ nodes {{
      __typename ... on CheckRun {{ name conclusion detailsUrl }}
      ... on StatusContext {{ context state targetUrl }} }} }} }} }} }} }}
    {conn("reviews", REVIEW_FIELDS)}
    {conn("reviewThreads", THREAD_FIELDS)}
    {conn("files", FILE_FIELDS)}
  }}
}}"""


# ---------------------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------------------

class TransientError(Exception):
    """A timeout or a server error. A smaller batch can succeed."""


def token() -> str:
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not tok:
        sys.exit("GITHUB_TOKEN or GH_TOKEN is necessary (the GraphQL API needs a token).")
    return tok


def http(url: str, payload: dict | None = None) -> tuple[Any, dict[str, str]]:
    """Send one request. Wait on rate limits. Raise TransientError on 5xx."""
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token()}",
        "User-Agent": "kueue-llm-wiki-sync",
    }
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    for attempt in range(6):
        req = urllib.request.Request(url, data=data, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                return json.loads(resp.read()), dict(resp.headers)
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                wait = rate_limit_wait(e.headers)
                if wait:
                    reason = e.read()[:120].decode(errors="replace").replace("\n", " ")
                    log(f"  rate limited ({reason}); sleeping {wait}s")
                    time.sleep(wait)
                    continue
            if e.code in (502, 503, 504):
                raise TransientError(f"HTTP {e.code}") from e
            if e.code >= 500 and attempt < 5:
                time.sleep(2 ** attempt)
                continue
            raise
        except (urllib.error.URLError, TimeoutError, IncompleteRead) as e:
            # A cut-off response body is a network error too: retry it.
            if attempt < 5:
                time.sleep(2 ** attempt)
                continue
            raise TransientError(str(e)) from e
    raise TransientError(f"retries exhausted for {url}")


def rate_limit_wait(headers: Any) -> int:
    if headers.get("Retry-After"):
        return int(headers["Retry-After"]) + 1
    if headers.get("X-RateLimit-Remaining") == "0" and headers.get("X-RateLimit-Reset"):
        return min(3600, max(1, int(headers["X-RateLimit-Reset"]) - int(time.time())) + 1)
    return 60  # A secondary rate limit without a header.


def graphql(query: str, variables: dict | None = None) -> dict:
    """Run a GraphQL query. Returns `data`. Raises on errors other than NOT_FOUND."""
    body, _ = http(f"{API}/graphql", {"query": query, "variables": variables or {}})
    errors = [e for e in body.get("errors") or [] if e.get("type") != "NOT_FOUND"]
    if errors:
        text = json.dumps(errors)[:500]
        if any(w in text.lower() for w in ("timeout", "timed out", "resource limits", "something went wrong")):
            raise TransientError(text)
        raise RuntimeError(f"GraphQL errors: {text}")
    data = body.get("data") or {}
    rl = data.get("rateLimit")
    if rl and rl["remaining"] < 100:
        reset = calendar.timegm(time.strptime(rl["resetAt"], "%Y-%m-%dT%H:%M:%SZ"))
        wait = max(1, int(reset - time.time()) + 5)
        log(f"  GraphQL points low ({rl['remaining']}); sleeping {wait}s")
        time.sleep(wait)
    return data


def rest_paginate(path: str, params: dict) -> Iterator[dict]:
    url = f"{API}{path}?{urllib.parse.urlencode({**params, 'per_page': 100})}"
    while url:
        data, headers = http(url)
        yield from data
        url = None
        for link, rel in re.findall(r'<([^>]+)>;\s*rel="([^"]+)"', headers.get("Link", "")):
            if rel == "next":
                url = link


# ---------------------------------------------------------------------------
# Fetch
# ---------------------------------------------------------------------------

def fetch_batch(owner: str, name: str, numbers: list[int]) -> dict[int, dict | None]:
    """Fetch items by number. Splits the batch when GitHub times out.

    Returns {number: item}. The item is None if GitHub has no such issue or PR
    (for example, a transferred issue).
    """
    aliases = "\n".join(f"i{n}: issueOrPullRequest(number: {n}) {{ ...Item }}" for n in numbers)
    query = (
        "query($owner: String!, $name: String!) { rateLimit { cost remaining resetAt } "
        f"repository(owner: $owner, name: $name) {{ {aliases} }} }}\n{ITEM_FRAGMENT}"
    )
    try:
        repo = graphql(query, {"owner": owner, "name": name})["repository"]
    except TransientError as e:
        if len(numbers) == 1:
            raise
        log(f"  batch of {len(numbers)} failed ({str(e)[:80]}); splitting")
        half = len(numbers) // 2
        return {**fetch_batch(owner, name, numbers[:half]), **fetch_batch(owner, name, numbers[half:])}
    result = {}
    for n in numbers:
        item = repo.get(f"i{n}")
        if item:
            fetch_remaining_pages(item)
            compact(item)
        result[n] = item
    return result


def fetch_remaining_pages(item: dict) -> None:
    """Get the pages after the first 100 nodes of each connection."""
    for name, (fields, extra) in CONNECTIONS[item["__typename"]].items():
        c = item.get(name)
        pages = 1
        while c and c["pageInfo"]["hasNextPage"]:
            if name == "files" and pages >= FILES_MAX_PAGES:
                break
            more = node_connection(item["id"], item["__typename"], name, fields, extra, c["pageInfo"]["endCursor"])
            c["nodes"].extend(more["nodes"])
            c["pageInfo"] = more["pageInfo"]
            pages += 1
    for thread in (item.get("reviewThreads") or {}).get("nodes", []):
        c = thread["comments"]
        while c["pageInfo"]["hasNextPage"]:
            more = node_connection(thread["id"], "PullRequestReviewThread", "comments",
                                   THREAD_COMMENT_FIELDS, "", c["pageInfo"]["endCursor"])
            c["nodes"].extend(more["nodes"])
            c["pageInfo"] = more["pageInfo"]


def node_connection(node_id: str, typename: str, name: str, fields: str, extra: str, cursor: str) -> dict:
    query = (
        "query($id: ID!, $after: String) { rateLimit { cost remaining resetAt } "
        f"node(id: $id) {{ ... on {typename} {{ "
        f"{conn(name, fields, 'first: 100, after: $after' + extra)} }} }} }}"
    )
    return graphql(query, {"id": node_id, "after": cursor})["node"][name]


def compact(item: dict) -> None:
    """Drop data that the renderer does not use, to keep the cache small."""
    for thread in (item.get("reviewThreads") or {}).get("nodes", []):
        for comment in thread["comments"]["nodes"][1:]:
            comment.pop("diffHunk", None)  # All comments of a thread share the hunk.


# ---------------------------------------------------------------------------
# Cache and state
# ---------------------------------------------------------------------------

def key_of(item: dict) -> str:
    return f"{'pr' if item['__typename'] == 'PullRequest' else 'issue'}-{item['number']}"


class Store:
    """The JSON cache, the Markdown output and the sync state of one repo."""

    def __init__(self, repo: str):
        self.repo = repo
        self.cache = CACHE_ROOT
        self.out = OUTPUT_ROOT
        self.cache.mkdir(parents=True, exist_ok=True)
        self.out.mkdir(parents=True, exist_ok=True)
        self.state_path = self.out / ".sync-state.json"
        raw = json.loads(self.state_path.read_text()) if self.state_path.exists() else {}
        self.high_water: str = raw.get("high_water", "")
        self.items: dict[str, dict] = raw.get("items", {})

    def save(self) -> None:
        payload = {"high_water": self.high_water, "items": self.items}
        tmp = self.state_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        tmp.replace(self.state_path)

    def cache_path(self, key: str) -> Path:
        return self.cache / f"{key}.json.gz"

    def load(self, key: str) -> dict | None:
        path = self.cache_path(key)
        if not path.exists():
            return None
        with gzip.open(path, "rt") as f:
            return json.load(f)

    def versions(self) -> dict[str, tuple[int | None, str]]:
        """Return {key: (schema, updatedAt)} for each file in the cache."""
        out = {}
        for path in self.cache.glob("*.json.gz"):
            key = path.name.removesuffix(".json.gz")
            doc = self.load(key)
            out[key] = (doc.get("schema"), doc["item"]["updatedAt"])
        return out

    def write_cache(self, key: str, blob: bytes) -> None:
        """Write a gzipped cache file. Skip the write if the bytes are equal."""
        path = self.cache_path(key)
        if path.exists() and path.read_bytes() == blob:
            return
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(blob)
        tmp.replace(path)

    def write(self, item: dict) -> bool:
        """Cache and render one item. Returns True if the Markdown changed."""
        key = key_of(item)
        # Sorted keys, no time stamp and a fixed gzip mtime: the same data
        # always gives the same bytes, so cache releases can be compared.
        doc = {"schema": SCHEMA, "repo": self.repo, "item": item}
        data = json.dumps(doc, sort_keys=True, separators=(",", ":")).encode()
        self.write_cache(key, gzip.compress(data, mtime=0))
        changed = self.render(item)
        self.items[key] = {"updated_at": item["updatedAt"], "state": item["state"].lower()}
        return changed

    def render(self, item: dict) -> bool:
        path = self.out / f"{key_of(item)}.md"
        # Compare bytes: read_text() turns a "\r" in the item text into "\n".
        md = render_gh.render(item, self.repo).encode()
        if path.exists() and path.read_bytes() == md:
            return False
        path.write_bytes(md)
        return True

    def mark_missing(self, key: str) -> None:
        self.items.setdefault(key, {})["missing"] = True

    def known_numbers(self) -> dict[int, str]:
        keys = set(self.items) | {p.stem for p in self.out.glob("*-*.md")}
        return {int(k.split("-", 1)[1]): k for k in keys if re.fullmatch(r"(issue|pr)-\d+", k)}


def fetch_all(store: Store, numbers: list[int]) -> tuple[int, int, list[int]]:
    """Fetch items in parallel batches. Cache and render them in this thread.

    Returns (fetched, changed, failed numbers).
    """
    owner, name = store.repo.split("/", 1)
    batches = [numbers[i:i + BATCH] for i in range(0, len(numbers), BATCH)]
    fetched = changed = 0
    failed: list[int] = []
    started = time.time()
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(fetch_batch, owner, name, b): b for b in batches}
        for i, fut in enumerate(as_completed(futures), 1):
            batch = futures[fut]
            try:
                result = fut.result()
            except Exception as e:  # Keep going; the next run tries these again.
                log(f"  FAILED {batch}: {str(e)[:200]}")
                failed.extend(batch)
                continue
            for n, item in result.items():
                if item is None:
                    store.mark_missing(store.known_numbers().get(n, f"issue-{n}"))
                    continue
                fetched += 1
                changed += store.write(item)
            if i % 20 == 0 or i == len(batches):
                rate = fetched / max(1, time.time() - started)
                log(f"  {i}/{len(batches)} batches, {fetched} items, {changed} changed, {rate:.1f} items/s")
                store.save()
    store.save()
    return fetched, changed, failed


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def list_changed(store: Store) -> tuple[list[int], bool]:
    """List the items that changed after the high-water mark, newest first.

    GitHub returns only items with `updated_at` >= the high-water mark. The
    script skips each listed item that the state already has at that time.
    It does not stop at the first such item: an older item can still need a
    fetch, for example after a failed fetch.

    Returns (numbers, complete). `complete` is False if MAX_ITEMS cut the list.
    """
    params = {"state": "all", "sort": "updated", "direction": "desc"}
    if store.high_water:
        params["since"] = store.high_water
    numbers: list[int] = []
    for it in rest_paginate(f"/repos/{store.repo}/issues", params):
        key = f"{'pr' if 'pull_request' in it else 'issue'}-{it['number']}"
        known = store.items.get(key, {})
        if known.get("updated_at", "") >= it["updated_at"]:
            continue
        numbers.append(it["number"])
        if MAX_ITEMS and len(numbers) >= MAX_ITEMS:
            return numbers, False
    return numbers, True


def list_open_prs(repo: str) -> list[int]:
    owner, name = repo.split("/", 1)
    query = """query($owner: String!, $name: String!, $after: String) {
      rateLimit { cost remaining resetAt }
      repository(owner: $owner, name: $name) {
        pullRequests(states: OPEN, first: 100, after: $after) {
          pageInfo { hasNextPage endCursor } nodes { number } } } }"""
    numbers, after = [], None
    while True:
        prs = graphql(query, {"owner": owner, "name": name, "after": after})["repository"]["pullRequests"]
        numbers += [n["number"] for n in prs["nodes"]]
        if not prs["pageInfo"]["hasNextPage"]:
            return numbers
        after = prs["pageInfo"]["endCursor"]


# The next sync lists again the last minutes before this run. Thus an item
# that changes during a run, or a small clock difference with GitHub, is
# not missed. Unchanged items in this overlap cost nothing: the state skips them.
OVERLAP_SECONDS = 600


def new_references(store: Store, numbers: list[int], since: str) -> set[int]:
    """Return the item numbers that new text in these items mentions.

    A mention makes a "referenced in" event on the mentioned item, but GitHub
    does not change the `updatedAt` of the mentioned item. Thus the sync
    fetches the mentioned items too. Only text created or edited after
    `since` counts, so old mentions do not cost a fetch on each run.
    """
    owner, name = store.repo.split("/", 1)
    ref = re.compile(rf"(?:(?<![\w/&])#|github\.com/{owner}/{name}/(?:issues|pull)/)(\d+)\b")
    keys = store.known_numbers()
    found: set[int] = set()
    for n in numbers:
        doc = store.load(keys.get(n, "")) if n in keys else None
        if not doc:
            continue
        item = doc["item"]
        texts = [item] + (item.get("comments") or {}).get("nodes", []) + (item.get("reviews") or {}).get("nodes", [])
        for t in (item.get("reviewThreads") or {}).get("nodes", []):
            texts += t["comments"]["nodes"]
        for t in texts:
            if max(t.get("createdAt") or "", t.get("lastEditedAt") or "") >= since:
                found |= {int(m) for m in ref.findall(t.get("body") or "")}
    return found - set(numbers)


def cmd_sync(store: Store) -> int:
    run_started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - OVERLAP_SECONDS))
    if SEED:
        seed(store)
    log(f"Listing items updated since {store.high_water or 'the start'}…")
    changed_numbers, complete = list_changed(store)
    numbers = list(dict.fromkeys(changed_numbers))
    if REFRESH_OPEN:
        numbers = list(dict.fromkeys(numbers + list_open_prs(store.repo)))
    log(f"{len(changed_numbers)} changed items, {len(numbers)} to fetch (with open PRs).")
    fetched, changed, failed = fetch_all(store, numbers)
    if store.high_water:
        known = store.known_numbers()
        refs = sorted(n for n in new_references(store, numbers, store.high_water)
                      if not store.items.get(known.get(n, ""), {}).get("missing"))
        if refs:
            log(f"{len(refs)} items have new mentions from other items; fetching them.")
            more = fetch_all(store, refs)
            fetched, changed, failed = fetched + more[0], changed + more[1], failed + more[2]
    if complete and not failed:
        store.high_water = run_started
        store.save()
    log(f"Done: fetched={fetched} markdown_changed={changed} failed={len(failed)} "
        f"high_water={store.high_water or '-'}")
    return 1 if failed else 0


def cmd_backfill(store: Store) -> int:
    if SEED:
        seed(store)
    known = store.known_numbers()
    versions = store.versions()
    todo = sorted((n for n, k in known.items()
                   if not store.items.get(k, {}).get("missing")
                   and versions.get(k, (None, ""))[0] != SCHEMA), reverse=True)
    if MAX_ITEMS:
        todo = todo[:MAX_ITEMS]
    log(f"Backfill: {len(todo)} of {len(known)} known items need a fetch.")
    fetched, changed, failed = fetch_all(store, todo)
    log(f"Done: fetched={fetched} markdown_changed={changed} failed={len(failed)}")
    return 1 if failed else 0


def cmd_render(store: Store) -> int:
    count = changed = 0
    for path in sorted(store.cache.glob("*.json.gz")):
        doc = store.load(path.name.removesuffix(".json.gz"))
        changed += store.render(doc["item"])
        count += 1
    log(f"Rendered {count} items, {changed} changed.")
    expected = sum(1 for k in store.known_numbers().values()
                   if not store.items.get(k, {}).get("missing"))
    if count < expected:
        log("The cache does not have all items. Run `seed` or `backfill` to get them.")
    return 0


# ---------------------------------------------------------------------------
# Cache releases
# ---------------------------------------------------------------------------

MANIFEST_ASSET = "cache-manifest.json"
TAR_ASSET = "cache.tar"


def download(url: str, dest: Path | None = None) -> bytes:
    """Download a public release asset. Sends no token to the download host."""
    req = urllib.request.Request(url, headers={"User-Agent": "kueue-llm-wiki-sync"})
    with urllib.request.urlopen(req, timeout=300) as resp:
        if dest is None:
            return resp.read()
        with open(dest, "wb") as f:
            while chunk := resp.read(1 << 20):
                f.write(chunk)
    return b""


def latest_cache_release() -> dict | None:
    """Return the newest release that has the cache assets."""
    for release in rest_paginate(f"/repos/{CACHE_RELEASE_REPO}/releases", {}):
        names = {a["name"] for a in release["assets"]}
        if release["tag_name"].startswith(RELEASE_PREFIX) and {MANIFEST_ASSET, TAR_ASSET} <= names:
            return release
    return None


def seed(store: Store) -> int:
    """Fill the cache from the newest cache release. Returns the files added.

    `sync` and `backfill` call this function first, so that a person never
    has to run it by hand. It is cheap when there is nothing new:

    1. One API call finds the newest release with a "cache-" tag.
    2. If the file .cache/github/.seeded-release already names that
       release, the function stops.
    3. Else it downloads the small manifest and compares it with the local
       cache. It downloads the tar file only if the release has items that
       the local cache does not have, or has in an older version.

    A failure here never stops a sync: the sync then fetches from GitHub.
    """
    marker = store.cache / ".seeded-release"
    try:
        release = latest_cache_release()
        if not release:
            log(f"Seed: {CACHE_RELEASE_REPO} has no cache release for {store.repo}.")
            return 0
        tag = release["tag_name"]
        if marker.exists() and marker.read_text().strip() == tag:
            log(f"Seed: the cache already includes {tag}.")
            return 0
        added = apply_release(store, release)
        marker.write_text(tag + "\n")
        return added
    except Exception as e:  # The seed is optional; fetching still works.
        log(f"Seed: skipped ({type(e).__name__}: {str(e)[:120]}).")
        return 0


def apply_release(store: Store, release: dict) -> int:
    """Take the newer items of one cache release into the local cache."""
    tag = release["tag_name"]
    assets = {a["name"]: a for a in release["assets"]}
    manifest = json.loads(download(assets[MANIFEST_ASSET]["browser_download_url"]))
    if manifest.get("schema") != SCHEMA or manifest.get("repo") != store.repo:
        log(f"Seed: {tag} is for {manifest.get('repo')} schema {manifest.get('schema')}, "
            f"not {store.repo} schema {SCHEMA}. Skipped.")
        return 0
    local = store.versions()
    wanted = {key for key, updated in manifest["items"].items()
              if local.get(key, (None, ""))[0] != SCHEMA or local[key][1] < updated}
    if not wanted:
        log(f"Seed: the local cache already has all items of {tag}.")
        return 0
    size = assets[TAR_ASSET]["size"] / 1e6
    log(f"Seed: downloading {tag} ({size:.0f} MB) for {len(wanted)} items…")
    part = CACHE_ROOT / f".{TAR_ASSET}.part"
    added = 0
    try:
        download(assets[TAR_ASSET]["browser_download_url"], part)
        with tarfile.open(part) as tar:
            for member in tar:
                m = re.fullmatch(r"((?:issue|pr)-\d+)\.json\.gz", member.name)
                if m and member.isfile() and m.group(1) in wanted:
                    store.write_cache(m.group(1), tar.extractfile(member).read())
                    added += 1
    finally:
        part.unlink(missing_ok=True)
    log(f"Seed: added {added} items from {tag} to the cache.")
    return added


def cmd_seed(store: Store) -> int:
    seed(store)
    return 0


def cmd_pack(store: Store) -> int:
    """Write the release assets: a tar of the cache files and a manifest."""
    out = CACHE_ROOT / "release"
    out.mkdir(parents=True, exist_ok=True)
    items = {k: updated for k, (schema, updated) in sorted(store.versions().items()) if schema == SCHEMA}
    with tarfile.open(out / TAR_ASSET, "w") as tar:
        for key in items:
            data = store.cache_path(key).read_bytes()
            info = tarfile.TarInfo(f"{key}.json.gz")
            info.size, info.mtime, info.mode = len(data), 0, 0o644
            tar.addfile(info, io.BytesIO(data))
    manifest = {"schema": SCHEMA, "repo": store.repo, "items": items}
    (out / MANIFEST_ASSET).write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n")
    log(f"Packed {len(items)} items into {out / TAR_ASSET} and {out / MANIFEST_ASSET}.")
    return 0


def main(argv: list[str]) -> int:
    command = argv[1] if len(argv) > 1 else "sync"
    commands = {"sync": cmd_sync, "backfill": cmd_backfill, "render": cmd_render,
                "seed": cmd_seed, "pack": cmd_pack}
    if command not in commands or "/" not in REPO:
        print(__doc__, file=sys.stderr)
        return 2
    return commands[command](Store(REPO))


if __name__ == "__main__":
    sys.exit(main(sys.argv))
