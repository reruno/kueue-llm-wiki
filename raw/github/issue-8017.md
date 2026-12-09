---
kind: issue
number: 8017
title: "Duplicated reference docs"
url: "https://github.com/kubernetes-sigs/kueue/issues/8017"
state: closed
state_reason: completed
author: "MichalZylinski"
author_association: MEMBER
created: 2025-12-01T09:46:42Z
updated: 2025-12-01T15:58:27Z
closed: 2025-12-01T15:58:27Z
labels: ["kind/bug"]
milestone: null
assignees: ["mszadkow"]
participants: ["mbobrovskyi", "MichalZylinski", "mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8023]
reactions: 1
comments: 3
---

# Issue #8017: Duplicated reference docs

## Description

**What happened**: Current reference documentation (https://kueue.sigs.k8s.io/docs/reference/) has duplicated articles covering Kueue API and Kueue Configuration API for beta v1 and beta v2.

**What you expected to happen**:

There should be only one article for each of these items, presenting only the most recent (beta v2) version of the API.

**How to reproduce it (as minimally and precisely as possible)**:

See: https://kueue.sigs.k8s.io/docs/reference/

## Timeline

- 2025-12-01T09:46:44Z · @MichalZylinski labels: added `kind/bug`

### 2025-12-01T09:47:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8017#issuecomment-3595567872)

@mbobrovskyi @mszadkow

### 2025-12-01T11:04:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8017#issuecomment-3595926175)

/assign @mszadkow

- 2025-12-01T11:04:29Z · @k8s-ci-robot assigned @mszadkow
- 2025-12-01T15:07:14Z · @mszadkow referenced in PR [#8023](https://github.com/kubernetes-sigs/kueue/pull/8023)

### 2025-12-01T15:12:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8017#issuecomment-3597095654)

I propose for a while to maintain v1beta1 reference, posted the comment there: https://github.com/kubernetes-sigs/kueue/pull/8023#discussion_r2577484029

- 2025-12-01T15:58:27Z · @k8s-ci-robot closed this (completed)
