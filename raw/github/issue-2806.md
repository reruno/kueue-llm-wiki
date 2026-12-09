---
kind: issue
number: 2806
title: "[kueuectl] Support filter by custom job type on the list pods command."
url: "https://github.com/kubernetes-sigs/kueue/issues/2806"
state: closed
state_reason: not_planned
author: mbobrovskyi
author_association: MEMBER
created: 2024-08-09T08:29:26Z
updated: 2025-03-07T17:33:03Z
closed: 2025-03-07T17:33:01Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["rainfd"]
participants: ["alculquicondor", "mbobrovskyi", "rainfd"]
mentioned: ["alculquicondor", "mbobrovskyi", "rainfd"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #2806: [kueuectl] Support filter by custom job type on the list pods command.

## Description

**What would you like to be added**:

**Why is this needed**:
We need to allow to support filtering pods by custom job type on the list pods command as discussed on https://github.com/kubernetes-sigs/kueue/pull/2280#discussion_r1654280733.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-08-09T08:29:26Z · @mbobrovskyi labels: added `kind/feature`
- 2024-08-09T08:30:35Z · @mbobrovskyi referenced in PR [#2280](https://github.com/kubernetes-sigs/kueue/pull/2280)

### 2024-08-15T08:34:17Z · @rainfd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2290891799)

/assign

- 2024-08-15T08:34:20Z · @k8s-ci-robot assigned @rainfd

### 2024-08-28T14:38:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2315526459)

@rainfd Do you want to take it?

### 2024-09-03T06:33:24Z · @rainfd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2325707328)

@mbobrovskyi The user case is that user have crd job type and use kueue to summit it, and you want to support to list their pod?
I'm a little confused. Because the code metioned in the discussed  https://github.com/kubernetes-sigs/kueue/pull/2280#discussion_r1654280733 don't block the case.

### 2024-09-03T13:27:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2326528466)

There is already support for arbitrary label selectors, but you can do the same using `kubectl get`. So, we wouldn't be adding much value.

Maybe something we can do is to do a client-side filtering using the owner references? But not all custom jobs own the pods directly, so it's not generally useful.

Thoughts?

### 2024-09-03T16:17:38Z · @rainfd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2326931380)

> There is already support for arbitrary label selectors, but you can do the same using `kubectl get`. So, we wouldn't be adding much value.
> 
> Maybe something we can do is to do a client-side filtering using the owner references? But not all custom jobs own the pods directly, so it's not generally useful.
> 
> Thoughts?

User's CRD -> Operator ->  Workload supported by kueue.

To support kueue, the custom operator should create a workload which is supported in kueue, like pod/job/jobset/...

If the workload is pod, we can filter using the owner references, but the user should provide the full crd name like `batch.kubernetes.io/job-name=xx` because we don't the relationship between `job/xx` and `batch.kubernetes.io/job-name=xx`. 

Another simpler way to find the pod is using the label selectors directly, because the pod must have a queue name in order to be managed by kueue.

If the workload is not a pod, we should look through all the workload supported by kueue to find the original reference workload , and then find the pods through that workload. But is there such a user case?

### 2024-09-27T13:07:47Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2379244217)

For built-in integration, users can build the `kueuectl` binary and use it. It should work if `JobWithPodLabelSelector` interface is implemented. However, for external integration, I’m honestly not sure.

### 2024-09-27T13:22:17Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2379275055)

I can see only one way to add some flag like `--selector` and use it instead of `JobWithPodLabelSelector` interface.

### 2024-09-27T13:54:42Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2379343509)

Looks like, we already have `--selector` flag for `kueuectl list pod` command.

https://github.com/kubernetes-sigs/kueue/blob/425ece197331d6b0c9b6d2bf4cc82326420c9f0a/cmd/kueuectl/app/list/list_pods.go#L72

Currently, the `--for` flag is required, and we can’t use the command without it. It might make sense to relax the validation and allow filtering Pods with the `--selector` flag, enabling users to filter custom jobs.

@alculquicondor WDYT?

### 2024-10-08T16:29:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2400330337)

but then it's just the same as `kubectl get pods`. Not very useful IMO.

- 2025-01-06T16:35:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2573475124)
- 2025-01-06T16:35:06Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-02-05T17:07:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2637525106)
- 2025-02-05T17:07:05Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-03-07T17:32:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2707023434)
- 2025-03-07T17:33:01Z · @k8s-ci-robot closed this (not_planned)
- 2025-03-07T17:33:02Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2806#issuecomment-2707023592)
