---
kind: issue
number: 5535
title: "Drop RELEASE_BRANCH from Makefile"
url: "https://github.com/kubernetes-sigs/kueue/issues/5535"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-06T09:20:12Z
updated: 2025-06-06T09:51:30Z
closed: 2025-06-06T09:51:28Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #5535: Drop RELEASE_BRANCH from Makefile

## Description

**What would you like to be cleaned**:

Drop the [RELEASE_BRANCH](https://github.com/kubernetes-sigs/kueue/blob/main/Makefile#L92) variable and replace with `BRANCH_NAME=git branch --show-current`.

**Why is this needed**:

The RELEASE_BRANCH variable in our Makefile adds [unnecessary step](https://github.com/kubernetes-sigs/kueue/blob/a413f4e30c56c4bc506691773ae350f46515e3c9/.github/ISSUE_TEMPLATE/NEW_RELEASE.md?plain=1#L24) during the release process to update it manually.

## Timeline

- 2025-06-06T09:20:14Z · @mimowo labels: added `kind/cleanup`

### 2025-06-06T09:20:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5535#issuecomment-2948626486)

cc @tenzen-y @mbobrovskyi wdyt?

### 2025-06-06T09:48:21Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5535#issuecomment-2948697869)

If I understood correctly, you're running `make prepare-release-branch` from the prepare-release branch (e.g., #5479). That won't work as expected, because in this case, BRANCH_NAME will be set to `prepare-v0.12.2`.

Instead, you need to explicitly specify the target release branch, like this:

```
make prepare-release-branch BRANCH_NAME=release-0.12
```

To be honest, I think this approach is more complicated.

### 2025-06-06T09:51:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5535#issuecomment-2948706432)

> That won't work as expected, because in this case, BRANCH_NAME will be set to prepare-v0.12.2.

Ah, yes, I missed this.

> To be honest, I think this approach is more complicated.

Agree, this could work, but both need manual step, so I'm ok as is. Thank you for catching that.

/close

- 2025-06-06T09:51:28Z · @k8s-ci-robot closed this (completed)
- 2025-06-06T09:51:29Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5535#issuecomment-2948707042)
- 2025-09-04T10:42:58Z · @mimowo referenced in kubernetes-sigs/jobset PR [#1005](https://github.com/kubernetes-sigs/jobset/pull/1005)
