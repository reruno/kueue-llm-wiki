---
kind: issue
number: 8565
title: "[flaky test] Provisioning when Workload uses a provision admission check with BackoffLimitCount=1 Should retry when a ProvisioningRequest is in BookingExpired stated, then succeed if the second Provisioning request succeeds [slow]"
url: "https://github.com/kubernetes-sigs/kueue/issues/8565"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-13T16:41:58Z
updated: 2026-01-27T08:51:50Z
closed: 2026-01-27T08:51:50Z
labels: ["kind/bug", "priority/important-soon", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["mbobrovskyi", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8594]
reactions: 0
comments: 3
---

# Issue #8565: [flaky test] Provisioning when Workload uses a provision admission check with BackoffLimitCount=1 Should retry when a ProvisioningRequest is in BookingExpired stated, then succeed if the second Provisioning request succeeds [slow]

## Description

**Which test is flaking?**:

Provisioning when Workload uses a provision admission check with BackoffLimitCount=1 Should retry when a ProvisioningRequest is in BookingExpired stated, then succeed if the second Provisioning request succeeds [slow] 

**First observed in** (PR or commit, if known):
unknown
**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-15/2010705890105102336
**Failure message or logs**:
```

Provisioning admission check suite: [It] Provisioning when Workload uses a provision admission check with BackoffLimitCount=1 Should retry when a ProvisioningRequest is in BookingExpired stated, then succeed if the second Provisioning request succeeds [slow] expand_less	14s
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:1149 with:
Expected
    <*v1beta2.RequeueState | 0x0>: nil
not to be nil failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:1149 with:
Expected
    <*v1beta2.RequeueState | 0x0>: nil
not to be nil
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:1154 @ 01/12/26 13:39:29.02
}
```

## Timeline

- 2026-01-13T16:41:59Z · @mimowo labels: added `kind/bug`, `kind/flake`

### 2026-01-13T16:42:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8565#issuecomment-3745335413)

cc @sohankunkerkar @mbobrovskyi any ideas maybe?

### 2026-01-13T18:58:45Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8565#issuecomment-3745900527)

/assign

- 2026-01-13T18:58:48Z · @k8s-ci-robot assigned @sohankunkerkar

### 2026-01-14T13:30:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8565#issuecomment-3749579550)

/priority important-soon

- 2026-01-14T13:30:56Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2026-01-14T18:21:49Z · @sohankunkerkar referenced in PR [#8594](https://github.com/kubernetes-sigs/kueue/pull/8594)
- 2026-01-27T08:51:50Z · @k8s-ci-robot closed this (completed)
