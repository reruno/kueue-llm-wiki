---
kind: issue
number: 5106
title: "[Flaky test] Timeout and a tiny RecoveryTimeout should evict and requeue workload when pod failure causes recovery timeou"
url: "https://github.com/kubernetes-sigs/kueue/issues/5106"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-24T18:29:03Z
updated: 2025-12-10T16:17:36Z
closed: 2025-12-10T16:17:36Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mbobrovskyi", "mimowo", "sohankunkerkar"]
mentioned: ["mbobrovskyi", "pbundyra", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8109]
reactions: 0
comments: 11
---

# Issue #5106: [Flaky test] Timeout and a tiny RecoveryTimeout should evict and requeue workload when pod failure causes recovery timeou

## Description

**What happened**:

failure on unrelated branch https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5059/pull-kueue-test-e2e-customconfigs-main/1915465994071969792

**What you expected to happen**:

no failure

**How to reproduce it (as minimally and precisely as possible)**:

ci

**Anything else we need to know?**:

```

End To End Custom Configs handling Suite: kindest/node:v1.32.3: [It] WaitForPodsReady Job Controller E2E when WaitForPodsReady has default Timeout and a tiny RecoveryTimeout should evict and requeue workload when pod failure causes recovery timeout expand_less	1m16s
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/waitforpodsready_test.go:207 with:
Expected
    <*v1beta1.RequeueState | 0x0>: nil
not to be nil failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/waitforpodsready_test.go:207 with:
Expected
    <*v1beta1.RequeueState | 0x0>: nil
not to be nil
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/waitforpodsready_test.go:221 @ 04/24/25 18:13:11.195
}
```

## Timeline

- 2025-04-24T18:29:03Z · @mimowo labels: added `kind/bug`

### 2025-04-24T18:29:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5106#issuecomment-2828527185)

/kind flake

- 2025-04-24T18:29:13Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-04-24T18:29:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5106#issuecomment-2828527922)

cc @PBundyra @mbobrovskyi

- 2025-04-24T19:05:22Z · @mimowo referenced in PR [#5059](https://github.com/kubernetes-sigs/kueue/pull/5059)

### 2025-04-29T08:49:56Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5106#issuecomment-2837981638)

/assign

- 2025-04-29T08:49:58Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-05-05T13:18:48Z · @mbobrovskyi referenced in issue [#5164](https://github.com/kubernetes-sigs/kueue/issues/5164)

### 2025-06-19T14:16:46Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5106#issuecomment-2988263689)

Unfortunately, we missed the logs from `kueue-controller-manager`. This was already fixed in #5164. It would be great to catch one more failure and check the logs from `kueue-controller-manager`.

### 2025-06-19T14:22:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5106#issuecomment-2988281570)

Currently, the only possibility I see is that there's just enough time for the Pod to be rerun due to a tiny timeout.

https://github.com/kubernetes-sigs/kueue/blob/10fea3f1850bc2e88966668e36a4390af37e2565/test/e2e/customconfigs/waitforpodsready_test.go#L212

- 2025-09-17T14:48:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5106#issuecomment-3303372852)
- 2025-09-17T14:48:43Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-17T14:49:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5106#issuecomment-3303377724)

/remove-lifecycle stale

- 2025-09-17T14:49:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-05T03:14:50Z · @mbobrovskyi referenced in PR [#8063](https://github.com/kubernetes-sigs/kueue/pull/8063)

### 2025-12-05T03:37:23Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5106#issuecomment-3615172754)

One more https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8063/pull-kueue-test-e2e-customconfigs-main/1996583380052873216.

- 2025-12-05T12:00:01Z · @mimowo referenced in PR [#8068](https://github.com/kubernetes-sigs/kueue/pull/8068)

### 2025-12-05T12:00:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5106#issuecomment-3616600953)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8068/pull-kueue-test-e2e-customconfigs-main/1996555317856440320

### 2025-12-05T16:45:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5106#issuecomment-3617674168)

/unassign

- 2025-12-05T16:45:14Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2025-12-05T21:28:30Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5106#issuecomment-3618660582)

/assign @sohankunkerkar

- 2025-12-05T21:28:32Z · @k8s-ci-robot assigned @sohankunkerkar
- 2025-12-06T21:17:01Z · @sohankunkerkar referenced in PR [#8109](https://github.com/kubernetes-sigs/kueue/pull/8109)
- 2025-12-10T16:17:36Z · @k8s-ci-robot closed this (completed)
