---
kind: issue
number: 3653
title: "Move Pod group labels and annotations to `apis/` package"
url: "https://github.com/kubernetes-sigs/kueue/issues/3653"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-11-26T13:49:31Z
updated: 2025-06-23T08:13:09Z
closed: 2025-06-23T08:13:09Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "PBundyra", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #3653: Move Pod group labels and annotations to `apis/` package

## Description

**What would you like to be added**:
Move consts

```
GroupNameLabel               = "kueue.x-k8s.io/pod-group-name"
GroupTotalCountAnnotation    = "kueue.x-k8s.io/pod-group-total-count"
GroupFastAdmissionAnnotation = "kueue.x-k8s.io/pod-group-fast-admission"
RoleHashAnnotation           = "kueue.x-k8s.io/role-hash"
RetriableInGroupAnnotation   = "kueue.x-k8s.io/retriable-in-group"
```

from `pkg/controller/jobs/pod/pod_webhook.go` to `apis` package

**Why is this needed**:
To improve code quality and API visibility

## Timeline

- 2024-11-26T13:49:31Z · @PBundyra labels: added `kind/feature`
- 2024-11-26T13:49:50Z · @PBundyra referenced in PR [#3649](https://github.com/kubernetes-sigs/kueue/pull/3649)

### 2024-11-26T14:03:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3653#issuecomment-2500887486)

I think that we should not move those labels to apis package since those are not for a whole of Kueue projects.

Instead of that, I think that creating dedicated constants package or restructure the Pod, Deployment, and StatefulSet packages. For example, we might be able to restructure those packages based on the Pod directory.

This is a similar concept to KubeflowJobs.

- 2025-02-24T14:37:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3653#issuecomment-2678623654)
- 2025-02-24T14:37:18Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-25T09:31:42Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3653#issuecomment-2681307782)

/remove-lifecycle stale

- 2025-02-25T09:31:46Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-02-26T08:32:15Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3653#issuecomment-2684275998)

/assign

- 2025-02-26T08:32:17Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-02-26T10:38:29Z · @mbobrovskyi referenced in PR [#4412](https://github.com/kubernetes-sigs/kueue/pull/4412)
- 2025-03-04T09:03:44Z · @mbobrovskyi referenced in PR [#4472](https://github.com/kubernetes-sigs/kueue/pull/4472)
- 2025-05-27T09:09:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3653#issuecomment-2911773200)
- 2025-05-27T09:10:03Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-27T09:34:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3653#issuecomment-2911851696)

/remove-lifecycle stale

- 2025-05-27T09:34:06Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-06-23T08:13:09Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3653#issuecomment-2995400773)

This issue has been resolved by the PR linked above

- 2025-06-23T08:13:09Z · @PBundyra closed this (completed)
