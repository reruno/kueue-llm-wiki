# Kueue LLM Wiki

A knowledge base about [Kueue](https://github.com/kubernetes-sigs/kueue), the Kubernetes-native job queueing system. AI agents write the wiki from the GitHub history and the source code of Kueue. People and agents use it to learn how Kueue works and why it works that way.

> [!NOTE]
> This is a community project. It is not an official project of Kubernetes, SIG Scheduling or Kueue. AI agents write most pages, so expect errors. Each page shows its sources, who wrote it, and the Kueue commit that an audit checked it against. If `x-code-commit` is missing, no audit checked the full page yet. Examine the sources before you depend on a fact.

## What is in the wiki

- About 80 pages: the API objects, admission, preemption, fair sharing, Topology-Aware Scheduling, MultiKueue, DRA, the integrations (Job, JobSet, RayJob, Spark and more), the internals, testing, security, and the release process.
- A [glossary](wiki/glossary.md) of about 170 Kueue terms.
- Facts that come from issues and PRs: why a behaviour exists, which bug made a rule, and which edge cases matter. The Kueue docs often do not have this information.

Start at [`wiki/index.md`](wiki/index.md).

## How it works

```text
GitHub issues/PRs ─┐
Kueue source code ─┼─ collect_data.sh ─► raw/ ─ gen_wiki.sh (AI agent) ─► wiki/
NVD CVEs ──────────┘
```

1. `collect_data.sh` copies the sources into `raw/` and commits them as `[data-collection]`.
   - `scripts/collect_gh.py` uses the GitHub GraphQL API. It gets each issue and PR with its comments, reviews, review threads (with the resolved state), timeline events, changed files and CI state. It keeps the API data in a local cache and renders one Markdown file for each item. Each comment in that file has its permalink.
   - The Kueue repository is a submodule in `raw/kueue`.
   - `scripts/collect_cve.py` gets the CVEs of related projects from NVD.
2. `gen_wiki.sh` gives the raw files that changed after the last `[wiki-update]` commit to an AI agent, each file one time, in parts of at most 120 files. The agent updates the pages in `wiki/`, and the script commits them as `[wiki-update]`. The script works with Claude Code, Codex, OpenCode, or any command that reads a prompt on stdin.
3. `scripts/lint_wiki.py` checks the format, and compares the pages with the current Kueue code. Its findings tell the audit which pages to check first.
4. `audit_wiki.sh` gives the pages that need it most to an AI agent: all pages with open errata reports, plus 3 more pages. The agent checks each claim against the code, fixes the wrong ones, and commits the page as `[wiki-audit]`.

The maintainer runs these steps each morning: data collection, audit, wiki update and lint. Then the maintainer pushes the result.

## How the wiki handles errors

The wiki documents what the Kueue code on main does. The code is the truth: if a KEP or a PR description says something different, the wiki writes what the code does, and notes the difference.

AI agents make mistakes, and the code changes every day. So the wiki expects errors and finds them in four ways:

- **Sources.** Each fact has a footnote. Code links use a fixed commit, so you can see what the writer read.
- **Fact checks.** After each data collection, `lint_wiki.py` compares the pages with the code: code links and the functions that they name, file paths, labels, metrics, feature gates, PR states, and releases. It also reports PRs and issues that changed state after the last check of a page. Each finding comes with a proof that you can check. It also counts the Kueue commits (not tests) and the wiki commits that changed each page after its last audit. The audit gets these findings.
- **Audit.** An agent checks the pages with the most problems against the code, and sets `x-code-commit` on each page that it checked.
- **Errata.** People and agents report each wrong fact with proof from the code, in an [errata issue](https://github.com/reruno/kueue-llm-wiki/issues/new?template=errata.md). The maintainer reviews the reports, and the audit fixes those pages first.

## Format: Open Knowledge Format

`wiki/` is an [Open Knowledge Format (OKF) v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) bundle. Each page is Markdown with YAML frontmatter:

- `type`, `title` and `description` tell what the page is about.
- `sources` lists the GitHub URLs of the facts. Footnotes in the text point to these entries.
- `generated` tells which agent changed the page last, and when.
- `verified` tells which person checked the page, and when.
- `x-code-commit` tells which Kueue commit an audit checked the full page against.

Tools that read OKF can use the wiki directly. Any Markdown viewer can show it, also GitHub and Obsidian.

## Use the wiki with an AI agent

- Open this repository in your agent. [`AGENTS.md`](AGENTS.md) tells the agent how to use and update the wiki. `CLAUDE.md` imports it.
- The [`kueue-wiki`](.agents/skills/kueue-wiki/SKILL.md) skill answers Kueue questions from the wiki.
- You can also point an agent at `wiki/` from another repository, for example from a clone of Kueue.
- To make your agent use the wiki in your Kueue clone, add a rule like this one to the `AGENTS.md` of that clone (change the path):

  ```markdown
  Before you review, fix, design or explain Kueue code, read the page for that
  area in `<path>/kueue-llm-wiki/wiki/` (start at `index.md`). Do not only grep
  the wiki. Use the page for the "why", the history and the code map, then check
  the facts that matter in the code. If the page and the code disagree, the code
  is correct: say so. Then write an errata report and suggest that I open it as
  an issue on reruno/kueue-llm-wiki (see "Errata" in its AGENTS.md). Do not
  open the issue without my OK.
  ```

## Update the wiki yourself

Requirements: Git, Python 3.9 or later, PyYAML (only for `lint_wiki.py`), a GitHub token, and an AI agent CLI for `gen_wiki.sh`.

```sh
git clone --recurse-submodules <this repository>
cd kueue-llm-wiki
gh auth login                          # or: echo 'GITHUB_TOKEN=...' > .env

./collect_data.sh                      # collect and commit new data
./gen_wiki.sh                          # update the wiki with Claude Code
./gen_wiki.sh --agent codex            # or with another agent
python3 scripts/lint_wiki.py           # check the format and the facts
./audit_wiki.sh                        # an agent checks the pages with errata, plus 3 more
```

A fresh clone does not need to fetch all issues and PRs: `collect_data.sh` fetches only the items that changed after the last committed sync. If you change `scripts/render_gh.py` and want to render all items again, get the JSON cache first:

```sh
python3 scripts/collect_gh.py seed     # download the latest cache release (sync also does this)
python3 scripts/collect_gh.py render   # render all items from the cache
```

Without the cache release, `python3 scripts/collect_gh.py backfill` fetches all items. That takes a few hours because of the GitHub rate limits. The maintainer publishes the cache with `scripts/publish_cache.sh`.

## Help with the wiki

- If a page is wrong, open an [errata issue](https://github.com/reruno/kueue-llm-wiki/issues/new?template=errata.md): one issue for each wrong fact, with the exact quote, the proof from the code, and the correct text. You can also send a PR that fixes the page.
- If you checked a page against its sources, add a `verified` entry with your GitHub login, for example `verified: { by: "human:<login>", at: "2026-12-10T09:00:00Z" }`.
- Write in [ASD-STE100 Simplified Technical English](AGENTS.md#writing-style).

## License

The wiki and the scripts use the [Apache License 2.0](LICENSE), the same license as Kueue.

The files in `raw/` are copies of third-party content. `raw/github/` contains issues, PRs and comments from GitHub, and their authors own them. `raw/cve/` contains data from the NVD. `raw/kueue/` is the Kueue repository, under its own license. The license of this repository does not apply to the content in `raw/`.
