---
kind: issue
number: 3976
title: "Examples directory not where README says it is"
url: "https://github.com/kubernetes-sigs/kueue/issues/3976"
state: closed
state_reason: completed
author: cortadocodes
author_association: CONTRIBUTOR
created: 2025-01-15T15:40:27Z
updated: 2025-01-16T11:46:34Z
closed: 2025-01-16T11:46:34Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["cortadocodes", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["cortadocodes", "kannon92", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3982]
reactions: 0
comments: 6
---

# Issue #3976: Examples directory not where README says it is

## Description

**What happened**:
The link to the examples in the [README usage](https://github.com/kubernetes-sigs/kueue?tab=readme-ov-file#usage) section takes me to [this](https://github.com/kubernetes-sigs/kueue/blob/main/examples). Relatedly, the usage code snippets also assume an `examples` directory at the top level which is a link to the same place instead of (what I think is) the [actual examples directory](https://github.com/kubernetes-sigs/kueue/tree/main/site/static/examples).

**What you expected to happen**:
I think it's supposed to link [here](https://github.com/kubernetes-sigs/kueue/tree/main/site/static/examples).

**How to reproduce it (as minimally and precisely as possible)**:
Click on the "examples" link in the "Usage" section of the README (see above).

## Timeline

- 2025-01-15T15:40:27Z · @cortadocodes labels: added `kind/bug`

### 2025-01-15T22:18:07Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3976#issuecomment-2594051783)

It may have went away with the move to the site. Do the links in the website work for you?

### 2025-01-15T22:33:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3976#issuecomment-2594074195)

https://github.com/kubernetes-sigs/kueue/blob/main/examples is a symbolic link, and that is our expectation.
I'm open to replacing the README link with the actual place.

### 2025-01-16T09:06:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3976#issuecomment-2594951085)

Indeed, the link from the README page does not work in a browser. Replacing the link with `https://github.com/kubernetes-sigs/kueue/tree/main/site/static/examples` sgtm. Would you like to submit a PR @cortadocodes ?

### 2025-01-16T09:07:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3976#issuecomment-2594952571)

/kind documentation
/remove-kind bug

- 2025-01-16T09:07:19Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/bug`

### 2025-01-16T09:20:58Z · @cortadocodes commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3976#issuecomment-2594981489)

@kannon92 I looked in the docs but couldn't find the page corresponding to that part of the README

@mimowo I'll make one now

- 2025-01-16T09:33:24Z · @cortadocodes referenced in PR [#3982](https://github.com/kubernetes-sigs/kueue/pull/3982)

### 2025-01-16T09:34:03Z · @cortadocodes commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3976#issuecomment-2595011292)

Here's the PR! https://github.com/kubernetes-sigs/kueue/pull/3982

- 2025-01-16T11:46:34Z · @k8s-ci-robot closed this (completed)
