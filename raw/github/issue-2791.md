---
kind: issue
number: 2791
title: "Mention in the installation docs a command for Kueue to be ready"
url: "https://github.com/kubernetes-sigs/kueue/issues/2791"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-08-07T11:20:40Z
updated: 2024-08-07T14:42:56Z
closed: 2024-08-07T14:08:52Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2793]
reactions: 1
comments: 2
---

# Issue #2791: Mention in the installation docs a command for Kueue to be ready

## Description

**What would you like to be added**:

A note in the installation docs to say:

To wait for Kueue to be fully available, run:
```
kubectl wait deploy/kueue-controller-manager -nkueue-system --for=condition=available --timeout=5m
```

Maybe this could even be part of the installation command.

**Why is this needed**:

Some users hit the issue as they start tutorial steps without waiting for Kueue to be fully ready.

The tutorial steps fail at different points, because webhooks are not ready, and result in confusion, and on-call churn.

Some users of Kubernetes don't know how to wait for Kueue to be fully available, and they build scripts without waiting.

**Completion requirements**:

- [x] Docs update

## Timeline

- 2024-08-07T11:20:40Z · @mimowo labels: added `kind/feature`

### 2024-08-07T11:21:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2791#issuecomment-2273237006)

/cc @tenzen-y @trasc @mbobrovskyi

### 2024-08-07T11:53:06Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2791#issuecomment-2273290132)

/assign

- 2024-08-07T11:53:08Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-08-07T12:03:29Z · @mbobrovskyi referenced in PR [#2793](https://github.com/kubernetes-sigs/kueue/pull/2793)
- 2024-08-07T14:08:52Z · @k8s-ci-robot closed this (completed)
