---
kind: issue
number: 2665
title: "How to avoid configuring a quota in ClusterQueue that exceeds the physical node quota？"
url: "https://github.com/kubernetes-sigs/kueue/issues/2665"
state: closed
state_reason: completed
author: "cho-chem"
author_association: NONE
created: 2024-07-22T12:35:40Z
updated: 2025-01-07T11:00:21Z
closed: 2024-07-24T03:45:03Z
labels: ["kind/support"]
milestone: null
assignees: []
participants: ["cho-chem", "dafu-wu", "mimowo", "trasc"]
mentioned: ["cho-chem", "mimowo", "trasc", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #2665: How to avoid configuring a quota in ClusterQueue that exceeds the physical node quota？

## Description

When this situation occurs, Kueue will successfully schedule the Job, but the Pod executing the Job will remain in a pending state due to the lack of available nodes. I understand that this is not quite as expected.

## Timeline

- 2024-07-22T12:35:40Z · @cho-chem labels: added `kind/support`

### 2024-07-22T14:00:03Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2665#issuecomment-2243038574)

Kueue is not implementing anything that checks the configuration at that level, so in case the available resources quota are static the administrator should make sure that the configured quota is not exceeding the resources that are physically available.

What can somehow be useful in this case is using the [Kubernetes cluster-autoscaler](https://github.com/kubernetes/autoscaler/tree/master/cluster-autoscaler) [Provisioning Requests integration](https://kueue.sigs.k8s.io/docs/admission-check-controllers/provisioning/).

### 2024-07-23T10:41:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2665#issuecomment-2244871216)

@cho-chem kueue generally aims to support autoscaling clusrers where the actual resources are provisioned. Even if you use a on-premise cluster without autoscaling you could still benefit by running ProvisioningRequest with the `check-capacity.autoscaling.x-k8s.io` mode, which would check the actual capacity before admitting. Would it work for you?

### 2024-07-24T03:44:47Z · @cho-chem commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2665#issuecomment-2246805454)

Hi @trasc @mimowo . Thank you for your reply. The information you provided is very helpful. I will do some research on it.

- 2024-07-24T03:45:04Z · @cho-chem closed this (completed)

### 2024-12-23T07:36:05Z · @dafu-wu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2665#issuecomment-2559076440)

@mimowo Hi,Has this function been implemented?

### 2025-01-07T11:00:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2665#issuecomment-2574996434)

Yes, the check-capacity is already supported in Kueue: https://kueue.sigs.k8s.io/docs/admission-check-controllers/provisioning/#provisioningrequestconfig. You will need to use ClusterAutoscaler which is new enough - probably 1.31 is enough, but let me cc @yaroslava-serdiuk who may know more precisely.
