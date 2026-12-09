---
kind: issue
number: 3582
title: "[Multi Kueue] Client Connection Failures with removed integrations"
url: "https://github.com/kubernetes-sigs/kueue/issues/3582"
state: closed
state_reason: completed
author: "Bobbins228"
author_association: CONTRIBUTOR
created: 2024-11-18T14:45:14Z
updated: 2024-11-25T10:14:58Z
closed: 2024-11-25T10:14:58Z
labels: ["kind/bug"]
milestone: null
assignees: ["mszadkow"]
participants: ["Bobbins228", "mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "mszadkow", "mwielgus", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3603]
reactions: 5
comments: 3
---

# Issue #3582: [Multi Kueue] Client Connection Failures with removed integrations

## Description

**What happened**:
I set up Multi Kueue as per the [documentation](https://kueue.sigs.k8s.io/docs/tasks/manage/setup_multikueue/).
I removed `"jobset.x-k8s.io/jobset"` from the list of integrations in the kueue-manager-config Config Map as I did not intend on using JobSets. This was included in the application of the Kueue manifests.

After setting up my Multi Kueue environment I ran the example test commands to which I got the following errors:
```
CQ - Active: False Reason: AdmissionCheckInactive Message: Can't admit new workloads: references inactive AdmissionCheck(s): [sample-multikueue].
AC - Active: False Reason: NoUsableClusters Message: Inactive clusters: [multikueue-test-worker1]
MC - Active: False Reason: ClientConnectionFailed Message: no matches for kind "JobSet" in version "jobset.x-k8s.io/v1alpha2"
```

**What you expected to happen**:
I expected that when an integration is disabled in the Kueue manager config it should be reflected in MultiKueue meaning no additional CRDs should have to be installed for Job types the user has no intention on using.

**How to reproduce it (as minimally and precisely as possible)**:
* Setup your Clusters for Multi Kueue. (Ensure JobSet is removed from the list of integrations in the manager Config Map)
* Do not install the JobSet Controller/CRDs
* Remove JobSet Cluster Roles for the multikueue-sa
* Examine your Multi Kueue Cluster CR for the failure message.
 
**Anything else we need to know?**:
This same behaviour would happen if it was the MPI Operator that was not installed. 
See this [Slack thread](https://kubernetes.slack.com/archives/C032ZE66A2X/p1731687654180929) for more info.
**Environment**:
- Kubernetes version (use `kubectl version`): v1.28
- OpenShift version: 4.15.37
- Kueue version (use `git describe --tags --dirty --always`): v0.9.0
- Cloud provider or hardware configuration: AWS
- Install tools: kubectl
- Others:
- MPI Operator: v0.6.0
- KubeFlow Training Operator: v1.8.1

## Timeline

- 2024-11-18T14:45:14Z · @Bobbins228 labels: added `kind/bug`

### 2024-11-18T14:49:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3582#issuecomment-2483268612)

/assign @mszadkow

- 2024-11-18T14:49:05Z · @k8s-ci-robot assigned @mszadkow

### 2024-11-18T14:49:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3582#issuecomment-2483269179)

cc @mwielgus @tenzen-y

### 2024-11-18T14:49:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3582#issuecomment-2483269388)

cc @mbobrovskyi

- 2024-11-20T15:27:04Z · @mszadkow referenced in PR [#3603](https://github.com/kubernetes-sigs/kueue/pull/3603)
- 2024-11-25T10:14:58Z · @k8s-ci-robot closed this (completed)
