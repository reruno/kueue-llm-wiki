---
kind: issue
number: 8796
title: "Parameterize which PR to create in hack/releasing/prepare_pull.sh"
url: "https://github.com/kubernetes-sigs/kueue/issues/8796"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2026-01-26T15:16:37Z
updated: 2026-01-27T18:14:02Z
closed: 2026-01-27T18:14:02Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["ikchifo"]
participants: ["gabesaba", "ikchifo"]
mentioned: ["gabesaba", "ikchifo", "mbobrovskyi", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8802]
reactions: 1
comments: 3
---

# Issue #8796: Parameterize which PR to create in hack/releasing/prepare_pull.sh

## Description

**What would you like to be cleaned**:
The script currently creates both the release-branch and main-branch PR all at once. I would like an option to decide which of these (or both) to create

**Why is this needed**:
The main branch can't be updated until later in the process. E.g. we need to generate security insights first

## Timeline

- 2026-01-26T15:16:39Z · @gabesaba labels: added `kind/cleanup`

### 2026-01-26T15:17:15Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8796#issuecomment-3800123968)

cc @mimowo @tenzen-y @mbobrovskyi

### 2026-01-26T16:11:02Z · @ikchifo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8796#issuecomment-3800412828)

/assign

I'd like to work on this @gabesaba . Looking at the script, I'll add a `--target` flag (or similar) for options:
- `release` - only create the release branch PR
- `main` - only create the main branch PR
- `all` - create both (current default behavior)

This will allow the release manager to run the release branch PR first, then come back later to create the main branch PR after security insights are generated.

Let me know if you have a preference on the flag name or behavior.

- 2026-01-26T16:11:05Z · @k8s-ci-robot assigned @ikchifo

### 2026-01-26T16:23:05Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8796#issuecomment-3800471987)

Hi @ikchifo. That sounds good to me, thanks for picking this up!

- 2026-01-27T00:50:19Z · @ikchifo referenced in PR [#8802](https://github.com/kubernetes-sigs/kueue/pull/8802)
- 2026-01-27T18:14:02Z · @k8s-ci-robot closed this (completed)
