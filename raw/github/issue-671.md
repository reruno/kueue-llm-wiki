---
kind: issue
number: 671
title: "Docs on installing kueue from main branch fails on Zsh Terminals"
url: "https://github.com/kubernetes-sigs/kueue/issues/671"
state: closed
state_reason: completed
author: moficodes
author_association: MEMBER
created: 2023-04-03T17:17:31Z
updated: 2023-04-04T12:29:55Z
closed: 2023-04-04T12:29:55Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["moficodes"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [673]
reactions: 0
comments: 0
---

# Issue #671: Docs on installing kueue from main branch fails on Zsh Terminals

## Description

**What happened**:

When installing kueue from Github main branch

```bash
kubectl apply -k github.com/kubernetes-sigs/kueue/config/default?ref=main
```

On a mac with zsh terminal we get the output

```bash
zsh: no matches found: github.com/kubernetes-sigs/kueue/config/default?ref=main
```

**What you expected to happen**:

Install Kueue on the k8s cluster.

**How to reproduce it (as minimally and precisely as possible)**:

Any zsh terminal.

Adding the url in `""` would fix this.

## Timeline

- 2023-04-03T17:17:31Z · @moficodes labels: added `kind/bug`
- 2023-04-03T19:35:44Z · @moficodes referenced in PR [#673](https://github.com/kubernetes-sigs/kueue/pull/673)
- 2023-04-04T12:29:56Z · @k8s-ci-robot closed this (completed)
