---
kind: issue
number: 3830
title: "[Flaky test]  Provisioning when Workload uses a provision admission check with BackoffLimitCount=1 Should retry if a ProvisioningRequest fails, then succeed if the second Provisioning request succeeds"
url: "https://github.com/kubernetes-sigs/kueue/issues/3830"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-13T07:39:13Z
updated: 2025-05-12T13:16:49Z
closed: 2025-05-12T13:16:47Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra", "tenzen-y"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #3830: [Flaky test]  Provisioning when Workload uses a provision admission check with BackoffLimitCount=1 Should retry if a ProvisioningRequest fails, then succeed if the second Provisioning request succeeds

## Description

/kind flake

**What happened**:

Test failure on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3729/pull-kueue-test-integration-main/1867281092143222784

**What you expected to happen**:

no random failures

**How to reproduce it (as minimally and precisely as possible)**:

Repeat on CI

**Anything else we need to know?**:

```
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/admissionchecks/provisioning/provisioning_test.go:1640 with:
Expected
    <v1beta1.CheckState>: Retry
to equal
    <v1beta1.CheckState>: Pending failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/admissionchecks/provisioning/provisioning_test.go:1640 with:
Expected
    <v1beta1.CheckState>: Retry
to equal
    <v1beta1.CheckState>: Pending
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/admissionchecks/provisioning/provisioning_test.go:1644 @ 12/12/24 18:56:27.215
}
```

## Timeline

- 2024-12-13T07:39:13Z · @mimowo labels: added `kind/bug`
- 2024-12-13T07:39:17Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-12-13T07:39:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2540789270)

cc @mbobrovskyi

@PBundyra (who recently worked on the ProvReq retries)

- 2025-03-13T07:53:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2720277955)
- 2025-03-13T07:53:06Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-13T09:14:28Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2720527721)

I think it may be connected with other flakes we currently experience in Kueue, as this test flaked due to workload controller not working properly. This function didn't work as intended
https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/workload_controller.go#L208

- 2025-04-12T09:51:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2798764192)
- 2025-04-12T09:51:36Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-05-12T10:32:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2871988974)
- 2025-05-12T10:32:26Z · @k8s-ci-robot closed this (not_planned)
- 2025-05-12T10:32:27Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2871989203)

### 2025-05-12T12:52:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2872444545)

I don't see any resolving PRs.
/reopen

- 2025-05-12T12:52:11Z · @k8s-ci-robot reopened this
- 2025-05-12T12:52:12Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2872444798)

### 2025-05-12T12:52:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2872445002)

/remove-lifecycle rotten

- 2025-05-12T12:52:18Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-05-12T13:05:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2872499187)

> I don't see any resolving PRs.

that's right but I would prefer to close issues like this which have no reoccurred for something like 90days. 

First, we lost logs to investigate. Second the issue might have been already fixed by a PR which was not directly attributed to it, for example the increasing of Timeout to 10s. 

We can always reopen when it reoccurs. WDYT?

### 2025-05-12T13:16:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2872541869)

> > I don't see any resolving PRs.
> 
> that's right but I would prefer to close issues like this which have no reoccurred for something like 90days.
> 
> First, we lost logs to investigate. Second the issue might have been already fixed by a PR which was not directly attributed to it, for example the increasing of Timeout to 10s.
> 
> We can always reopen when it reoccurs. WDYT?

SGTM

/close

- 2025-05-12T13:16:47Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3830#issuecomment-2872542435)
- 2025-05-12T13:16:47Z · @k8s-ci-robot closed this (completed)
