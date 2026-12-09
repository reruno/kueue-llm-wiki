---
kind: issue
number: 9477
title: "make test-e2e not parsing GINKGO_ARGS properly"
url: "https://github.com/kubernetes-sigs/kueue/issues/9477"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2026-02-25T15:05:49Z
updated: 2026-03-05T10:28:28Z
closed: 2026-03-05T10:28:28Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["gabesaba", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9646]
reactions: 0
comments: 1
---

# Issue #9477: make test-e2e not parsing GINKGO_ARGS properly

## Description

**What would you like to be cleaned**:

```
E2E_MODE=dev GINKGO_ARGS="--focus='should ensure the eviction'" make test-e2e
```
Results in the following failure:

```
ginkgo run failed
  Malformed arguments - detected a flag after the package liste
    Make sure all flags appear after the Ginkgo subcommand and before your list of
    packages (or './...').
    e.g. 'ginkgo run -p my_package' is valid but `ginkgo -p run my_package` is
    not.
    e.g. 'ginkgo -p -vet="" ./...' is valid but 'ginkgo -p ./... -vet=""' is not
```

LLM claims it is due to inability to parse spaces, and proposes the following solution: https://github.com/kubernetes-sigs/kueue/commit/50986834c7533f8cdfccc881dd6c8cae25929f5e

## Timeline

- 2026-02-25T15:05:51Z · @gabesaba labels: added `kind/cleanup`

### 2026-03-03T04:44:59Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9477#issuecomment-3988629755)

Cause: GINKGO_ARGS was used unquoted ($GINKGO_ARGS). With:
GINKGO_ARGS="--focus='should ensure the eviction'"
the shell splits on spaces, so ginkgo sees:
--focus='should
ensure
the
eviction'
then --junit-report=..., etc.
then ./test/e2e/...

Fix: Use GINKGO_ARGS as a single argument so the focus string is not split

/assign

- 2026-03-03T04:45:01Z · @k8s-ci-robot assigned @vladikkuzn
- 2026-03-03T04:48:10Z · @vladikkuzn referenced in PR [#9646](https://github.com/kubernetes-sigs/kueue/pull/9646)
- 2026-03-05T10:28:28Z · @k8s-ci-robot closed this (completed)
