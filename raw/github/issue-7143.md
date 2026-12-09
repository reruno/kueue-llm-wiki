---
kind: issue
number: 7143
title: "Manage tools version via dependabot"
url: "https://github.com/kubernetes-sigs/kueue/issues/7143"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-10-02T14:12:29Z
updated: 2025-10-03T14:43:01Z
closed: 2025-10-03T14:43:01Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["tenzen-y", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7158]
reactions: 0
comments: 2
---

# Issue #7143: Manage tools version via dependabot

## Description

**What would you like to be cleaned**:
I would like to investigate how to manage tool versions via dependabot.

**Why is this needed**:
Currently, we leverage Go tool directive to manage third-party tools like golangci-lint, but we don't manage those versions. So, currently, some of tools versions are already a bit of outdated. For example, our golangci-lint version is v2.2.1 (https://github.com/kubernetes-sigs/kueue/blob/f6b867fd6095af8deec80eb4318548d7de17e18f/hack/internal/tools/go.mod#L227), but the latest version is v2.5.0 (https://github.com/golangci/golangci-lint/releases/tag/v2.5.0)

Go tool directive: https://github.com/kubernetes-sigs/kueue/blob/f6b867fd6095af8deec80eb4318548d7de17e18f/hack/internal/tools/go.mod#L5-L21

Thus, if we can manage tool versions via depandabot (automatically updates), same as the root go.mod, it would be really helpful.

## Timeline

- 2025-10-02T14:12:31Z · @tenzen-y labels: added `kind/cleanup`

### 2025-10-02T21:42:34Z · @vladikkuzn commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7143#issuecomment-3363293119)

Let's wait for the support first
https://github.com/dependabot/dependabot-core/issues/12050

- 2025-10-03T12:47:09Z · @mbobrovskyi referenced in PR [#7158](https://github.com/kubernetes-sigs/kueue/pull/7158)

### 2025-10-03T13:30:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7143#issuecomment-3365693056)

> Let's wait for the support first [dependabot/dependabot-core#12050](https://github.com/dependabot/dependabot-core/issues/12050)

Thank you for letting us know!

- 2025-10-03T14:43:01Z · @k8s-ci-robot closed this (completed)
