---
kind: issue
number: 4285
title: "Allow running integration tests in vs-code without specifying PROJECT_DIR"
url: "https://github.com/kubernetes-sigs/kueue/issues/4285"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-17T11:34:38Z
updated: 2025-02-18T12:24:15Z
closed: 2025-02-18T12:24:15Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4296]
reactions: 0
comments: 1
---

# Issue #4285: Allow running integration tests in vs-code without specifying PROJECT_DIR

## Description

**What would you like to be cleaned**:

Currently to run integration tests in vs-code I need to specify PROJECT_DIR env variable under `go.testEnvVars` in my settings.json.

Maybe we could default the env. variable by walking up the tree of folders until we encounter a folder with `Makefile`, only as a fallback when `PROJECT_DIR` is not specified. On CI this fallback would not be needed because `PROJECT_DIR` is set by the makefile itself.

**Why is this needed**:

For the ease of local debugging and testing in vs-code. This was not required prior to introduction of PROJECT_DIR.

## Timeline

- 2025-02-17T11:34:38Z · @mimowo labels: added `kind/cleanup`

### 2025-02-17T11:34:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4285#issuecomment-2662852997)

/assign @mszadkow

- 2025-02-17T11:34:49Z · @k8s-ci-robot assigned @mszadkow
- 2025-02-18T11:03:06Z · @mszadkow referenced in PR [#4296](https://github.com/kubernetes-sigs/kueue/pull/4296)
- 2025-02-18T12:24:15Z · @k8s-ci-robot closed this (completed)
