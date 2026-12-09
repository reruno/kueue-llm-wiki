---
kind: issue
number: 3943
title: "Disabling VisibilityOnDemand feature gate blocks namespace deletion"
url: "https://github.com/kubernetes-sigs/kueue/issues/3943"
state: closed
state_reason: completed
author: "dgrove-oss"
author_association: MEMBER
created: 2025-01-08T17:04:47Z
updated: 2025-01-13T09:52:34Z
closed: 2025-01-13T09:52:34Z
labels: ["kind/support"]
milestone: null
assignees: []
participants: ["dgrove-oss", "tenzen-y"]
mentioned: ["varshaprasad96"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3947]
reactions: 0
comments: 5
---

# Issue #3943: Disabling VisibilityOnDemand feature gate blocks namespace deletion

## Description

**What happened**:

I installed Kueue with the VisbilityOnDemand feature disabled via ` --feature-gates=VisibilityOnDemand=false`.

I then created and attempted to delete a namespace.  The namespace deletion stalled indefinitely.

**What you expected to happen**:

I expected to be able to delete a namespace.

**How to reproduce it (as minimally and precisely as possible)**:

Deploy Kueue with  --feature-gates=VisibilityOnDemand=false.  I happened to install from master (bf4657adc) to verify
that #3908 didn't fix the problem, but I also saw the same incorrect behavior on Kueue 0.10 during the Christmas break.

`kubectl create ns test`

`kubectl delete ns test`

Namespace deletion will hang.

**Anything else we need to know?**:

Doing a get on the namespace gets:
```yaml
apiVersion: v1
kind: Namespace
metadata:
  creationTimestamp: "2025-01-08T16:29:06Z"
  deletionTimestamp: "2025-01-08T16:29:15Z"
  labels:
    kubernetes.io/metadata.name: test
  name: test
  resourceVersion: "2497"
  uid: 461a7652-ae28-4029-acf9-104800161b17
spec:
  finalizers:
  - kubernetes
status:
  conditions:
  - lastTransitionTime: "2025-01-08T16:29:20Z"
    message: 'Discovery failed for some groups, 1 failing: unable to retrieve the
      complete list of server APIs: visibility.kueue.x-k8s.io/v1beta1: stale GroupVersion
      discovery: visibility.kueue.x-k8s.io/v1beta1'
    reason: DiscoveryFailed
    status: "True"
    type: NamespaceDeletionDiscoveryFailure
  - lastTransitionTime: "2025-01-08T16:29:20Z"
    message: All legacy kube types successfully parsed
    reason: ParsedGroupVersions
    status: "False"
    type: NamespaceDeletionGroupVersionParsingFailure
  - lastTransitionTime: "2025-01-08T16:29:20Z"
    message: All content successfully deleted, may be waiting on finalization
    reason: ContentDeleted
    status: "False"
    type: NamespaceDeletionContentFailure
  - lastTransitionTime: "2025-01-08T16:29:20Z"
    message: All content successfully removed
    reason: ContentRemoved
    status: "False"
    type: NamespaceContentRemaining
  - lastTransitionTime: "2025-01-08T16:29:20Z"
    message: All content-preserving finalizers finished
    reason: ContentHasNoFinalizers
    status: "False"
    type: NamespaceFinalizersRemaining
  phase: Terminating

```

## Timeline

- 2025-01-08T17:04:47Z · @dgrove-oss labels: added `kind/bug`

### 2025-01-08T17:05:04Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3943#issuecomment-2578182973)

/cc @varshaprasad96

### 2025-01-08T20:38:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3943#issuecomment-2578615637)

I suspect that you installed the APIService resource (https://github.com/kubernetes-sigs/kueue/blob/main/config/components/visibility/apiservice_v1beta1.yaml). Could you check if your cluster has Kueue APIService resources. If your cluster has it, what if you remove that?

### 2025-01-08T20:44:35Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3943#issuecomment-2578628756)

Good guess :)

Yes, it installed:
```
(base) dgrove@Dave's IBM Mac kueue % kubectl get APIService 
NAME                                   SERVICE                                AVAILABLE                      AGE
...
v1beta1.visibility.kueue.x-k8s.io      kueue-system/kueue-visibility-server   False (FailedDiscoveryCheck)   3h11m
...
```

After I do `kubectl delete APIService v1beta1.visibility.kueue.x-k8s.io`, then namespace deletion works as expected.

I guess this is mainly a documentation issue then?   Disabling the feature requires more than just setting the feature flag to false.

### 2025-01-08T20:52:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3943#issuecomment-2578643596)

Thank you for checking that.

> I guess this is mainly a documentation issue then? Disabling the feature requires more than just setting the feature flag to false.

I think so, too. Would you mind opening PR to add notifications for APIService manifest in case of situations where they disable the VisibilityOndemand feature gate? I think we can add it to https://kueue.sigs.k8s.io/docs/tasks/manage/monitor_pending_workloads/pending_workloads_on_demand/.

After we remove the VisibilityOnDemand feature gate, we can remove the notification as well. We typically remove the GA feature gates after the GA feature has been two minor releases.

### 2025-01-08T20:53:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3943#issuecomment-2578645278)

/remove-kind bug
/kind support

- 2025-01-08T20:53:24Z · @k8s-ci-robot labels: added `kind/support`; removed `kind/bug`
- 2025-01-08T21:07:51Z · @dgrove-oss referenced in PR [#3947](https://github.com/kubernetes-sigs/kueue/pull/3947)
- 2025-01-13T09:52:34Z · @k8s-ci-robot closed this (completed)
- 2025-06-10T17:11:50Z · @xiongzubiao referenced in issue [#5610](https://github.com/kubernetes-sigs/kueue/issues/5610)
