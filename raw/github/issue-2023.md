---
kind: issue
number: 2023
title: "[MultiKueue] Report a ClusterQueue as inactive (misconfigured) if there is ProvReq used with MK"
url: "https://github.com/kubernetes-sigs/kueue/issues/2023"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-19T14:45:49Z
updated: 2025-12-19T08:00:30Z
closed: 2025-12-19T08:00:29Z
labels: ["kind/feature"]
milestone: null
assignees: ["bouaouda-achraf"]
participants: ["alculquicondor", "bouaouda-achraf", "mimowo", "samos123", "trasc", "vladikkuzn"]
mentioned: ["alculquicondor", "mbobrovskyi", "mimowo", "mszadkow", "samos123", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 25
---

# Issue #2023: [MultiKueue] Report a ClusterQueue as inactive (misconfigured) if there is ProvReq used with MK

## Description

**What would you like to be added**:

Validation for ClusterQueue, if there is a MK and ProvReq admission check configured.

**Why is this needed**:

Provisioning nodes on the management cluster does not make sense.
We want to fail fast, and warn user about possibly wasted money to scale-up the cluster.

**Proposed approach**:

Use a mechanism similar to the one here: https://github.com/kubernetes-sigs/kueue/pull/1635.

## Timeline

- 2024-04-19T14:45:49Z · @mimowo labels: added `kind/feature`

### 2024-04-19T14:46:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2066736663)

/assign @trasc 
/cc @alculquicondor

- 2024-04-19T14:46:06Z · @k8s-ci-robot assigned @trasc

### 2024-04-26T08:12:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2078868196)

I reviewed https://github.com/kubernetes-sigs/kueue/pull/2047, and I think we could follow the pattern here. 

The `AdmissionCheck` condition would be `CompatibleWithMultiKueue`, and the reason for inactive ClusterQueue could be `AdmissionCheckNonCompatibleWithMultiKueue`. We would do the check inside `updateWithAdmissionChecks` as for other checks.

### 2024-04-26T13:45:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2079428324)

The only problem is that the condition would be specific to MultiKueue. What if other checks need similar semantics against others?

I would rather sit on this one for now until we observe more admission checks, in-tree or out-of-tree.

### 2024-05-07T16:15:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2098831992)

> What if other checks need similar semantics against others?

Right, this approach cannot be used for arbitrary pairs of admission checks. However, MultiKueue seems more than an admission check. For example, it has a global configuration in the config map [link](https://github.com/kubernetes-sigs/kueue/blob/de1fe1f6ff69e88e62c51f89428a5addc00ffadc/apis/config/v1beta1/configuration_types.go#L71-L72).

> I would rather sit on this one for now until we observe more admission checks, in-tree or out-of-tree.

I see, but it can take a long time until we have other pairs of AdmissionChecks which don't like each other, and having some protection before graduating MK and ProvReq to Beta would be nice. 

The approach using the existing mechanism should be very quick to implement, and if one day we have a more generic mechanism, developed for the needs of other AC pairs, then we could switch to it.

### 2024-05-07T17:35:59Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2098968418)

Let's wait and see

### 2024-05-16T16:12:17Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2115653092)

/assign

- 2024-05-16T16:12:18Z · @k8s-ci-robot assigned @vladikkuzn

### 2024-05-17T07:08:24Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2116896000)

/unassign

- 2024-05-17T07:08:25Z · @k8s-ci-robot unassigned @vladikkuzn
- 2024-06-20T10:59:52Z · @trasc unassigned @trasc

### 2024-07-07T19:27:36Z · @bouaouda-achraf commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2212545754)

/assign

- 2024-07-07T19:27:38Z · @k8s-ci-robot assigned @bouaouda-achraf

### 2024-07-08T12:20:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2213909594)

@mimowo I think we don't have a proper design for this. And it hasn't proved to be very useful. Should we close it?

### 2024-07-08T13:21:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2214063395)

I'm ok to close it until we revisit the design or some evidence for users running into this issue.

### 2024-07-08T14:18:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2214209387)

/close

- 2024-07-08T14:19:00Z · @k8s-ci-robot closed this (completed)
- 2024-07-08T14:19:01Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2214209588)

### 2024-12-06T15:39:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2523518677)

/reopen
I believe with the recent changes (https://github.com/kubernetes-sigs/kueue/pull/3254) to make cache aware of the MultiKueue and ProvisioningRequest AdmissionChecks we can easily validate this conditions.
cc @mbobrovskyi @mszadkow

- 2024-12-06T15:39:12Z · @k8s-ci-robot reopened this
- 2024-12-06T15:39:13Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2523518843)
- 2025-03-06T16:01:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2704272512)
- 2025-03-06T16:01:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-06T16:08:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2704291427)

/remove-lifecycle stale

- 2025-03-06T16:08:35Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-04T16:10:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2940607867)
- 2025-06-04T16:10:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-16T21:52:30Z · @samos123 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-2978272016)

Hitting this and unsure why this is happening. Any insights?

Kubectl describe workload
```
Status:
  Conditions:
    Last Transition Time:  2025-06-16T21:48:02Z
    Message:               ClusterQueue cluster-queue is inactive
    Observed Generation:   1
    Reason:                Inadmissible
    Status:                False
    Type:                  QuotaReserved
```

```
k get clusterqueue
NAME            COHORT   PENDING WORKLOADS
cluster-queue            31

k get localqueue
NAME               CLUSTERQUEUE    PENDING WORKLOADS   ADMITTED WORKLOADS
multislice-queue   cluster-queue   31                  0
```

- 2025-07-16T22:49:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-3081608061)
- 2025-07-16T22:49:46Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-08-07T08:22:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-3163055307)

/remove-lifecycle rotten

- 2025-08-07T08:22:45Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-08-07T08:24:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-3163059028)

@samos123 what is your CQ configuration? Maybe provide the entire `kubectl describe` for the CQ

- 2025-11-05T08:30:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-3489919484)
- 2025-11-05T08:30:06Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-05T08:32:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-3489927207)

/remove-lifecycle stale

- 2025-11-05T08:32:26Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-12-19T08:00:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-3673995471)

/close
Let me reopen in the new context

- 2025-12-19T08:00:29Z · @k8s-ci-robot closed this (completed)
- 2025-12-19T08:00:30Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2023#issuecomment-3673995714)
