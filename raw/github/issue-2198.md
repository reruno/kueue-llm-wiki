---
kind: issue
number: 2198
title: "Reformat all imports using gci linter"
url: "https://github.com/kubernetes-sigs/kueue/issues/2198"
state: closed
state_reason: completed
author: alexandear
author_association: MEMBER
created: 2024-05-14T18:25:53Z
updated: 2024-09-30T07:10:04Z
closed: 2024-09-30T07:10:04Z
labels: ["lifecycle/stale", "kind/cleanup"]
milestone: null
assignees: []
participants: ["alculquicondor", "alexandear", "trasc", "vladikkuzn"]
mentioned: ["vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3159]
reactions: 1
comments: 8
---

# Issue #2198: Reformat all imports using gci linter

## Description

**What would you like to be cleaned**:

Reformat all imports using [`gci`](https://golangci-lint.run/usage/linters/#gci) linter once the issue daixiang0/gci#135 is resolved.

Disable `goimports` because `gci` does the same work.

**Why is this needed**:

`gci` ensures consistency of the import order.

See discussions in #2069 and #2184.

## Timeline

- 2024-05-14T18:25:53Z · @alexandear labels: added `kind/cleanup`
- 2024-05-14T18:27:40Z · @alexandear referenced in PR [#2184](https://github.com/kubernetes-sigs/kueue/pull/2184)
- 2024-05-14T18:28:40Z · @alexandear changed the title from "Enable gci linter and clean up lint import order issues"

### 2024-05-14T19:52:02Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2198#issuecomment-2111029019)

Maybe I'm missing something, why do we need this `gci` ?

### 2024-05-15T14:41:47Z · @alexandear commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2198#issuecomment-2112735299)

We need `gci` because it was introduced by PR #2069.

### 2024-06-25T20:34:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2198#issuecomment-2189919426)

If the PR merged, doesn't it mean that we have no violations?

### 2024-06-27T09:02:03Z · @alexandear commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2198#issuecomment-2194162474)

> If the PR merged, doesn't it mean that we have no violations?

The PR #2069 didn't enable `gci` due to incorrect configuration, but the author and reviewers thought it was enabled. See the description in #2184 for a detailed explanation.

### 2024-06-27T13:29:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2198#issuecomment-2194698307)

gotcha, so we can't re-enable `gci` just yet.

OTOH, we don't really use kube-builder scaffolding.

How reliable is this `gci` linter? The fact that it belongs to a person's github instead of an organization seems a bit worrisome.

### 2024-06-27T13:56:54Z · @alexandear commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2198#issuecomment-2194756352)

`gci` has been included in golangci-lint since [v1.30.0](https://github.com/golangci/golangci-lint/blob/a62f1f13aa0a2b355ddd4a94448f22cbe6c0534c/pkg/lint/lintersdb/builder_linter.go#L309-L310), so it's quite stable.

But let's ask the author of the original PR who wants to enable `gci`. @vladikkuzn, is it worth replacing `goimports` with `gci`?

### 2024-06-30T22:22:33Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2198#issuecomment-2198782267)

My opinion is that if it's stable with comments (which is the issue I didn't caught unfortunately) and it won't cause any further problems, then yes. It would make imports ordered the way everybody orders them, but automatically

- 2024-09-28T22:50:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2198#issuecomment-2381015897)
- 2024-09-28T22:50:25Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-09-29T08:31:46Z · @mbobrovskyi referenced in PR [#3159](https://github.com/kubernetes-sigs/kueue/pull/3159)
- 2024-09-30T07:10:04Z · @k8s-ci-robot closed this (completed)
- 2026-03-17T12:04:38Z · @alexandear referenced in kubernetes/org issue [#6218](https://github.com/kubernetes/org/issues/6218)
