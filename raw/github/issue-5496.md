---
kind: issue
number: 5496
title: "[flaky e2e test] TopologyAwareScheduling for StatefulSet when Creating a StatefulSet Should place pods based on the ranks-ordering"
url: "https://github.com/kubernetes-sigs/kueue/issues/5496"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-04T09:26:41Z
updated: 2025-12-01T10:49:52Z
closed: 2025-12-01T10:49:51Z
labels: ["kind/bug", "lifecycle/stale", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #5496: [flaky e2e test] TopologyAwareScheduling for StatefulSet when Creating a StatefulSet Should place pods based on the ranks-ordering

## Description

/kind flake

**What happened**:

failure on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5495/pull-kueue-test-e2e-tas-release-0-12/1930189621610680320

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
TopologyAwareScheduling for StatefulSet when Creating a StatefulSet Should place pods based on the ranks-ordering
/home/prow/go/src/sigs.k8s.io/kueue/test/e2e/tas/statefulset_test.go:75
  "level"=0 "msg"="Created namespace" "namespace"="e2e-tas-sts-zjpl4"
  STEP: Creating a StatefulSet @ 06/04/25 09:22:35.442
  STEP: Waiting for replicas to be ready @ 06/04/25 09:22:35.451
  STEP: ensure all pods are scheduled @ 06/04/25 09:22:41.28
  STEP: verify the assignment of pods are as expected with rank-based ordering @ 06/04/25 09:22:41.284
  [FAILED] in [It] - /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/tas/statefulset_test.go:120 @ 06/04/25 09:22:41.287
  2025-06-04T09:22:41.627779295Z	INFO	KubeAPIWarningLogger	log/warning_handler.go:65	unknown field "spec.podSets[0].template.metadata.creationTimestamp"
• [FAILED] [8.284 seconds]
TopologyAwareScheduling for StatefulSet when Creating a StatefulSet [It] Should place pods based on the ranks-ordering
/home/prow/go/src/sigs.k8s.io/kueue/test/e2e/tas/statefulset_test.go:75
  [FAILED] Expected object to be comparable, diff:   map[string]string{
  - 	"0": "kind-worker",
  + 	"0": "kind-worker5",
  - 	"1": "kind-worker2",
  + 	"1": "kind-worker6",
  - 	"2": "kind-worker3",
  + 	"2": "kind-worker7",
    }
  
  In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/tas/statefulset_test.go:120 @ 06/04/25 09:22:41.287
------------------------------
[DeferCleanup (Suite)] 
/home/prow/go/src/sigs.k8s.io/kueue/test/e2e/tas/suite_test.go:56
[DeferCleanup (Suite)] PASSED [0.000 seconds]
```
**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-06-04T09:26:43Z · @mimowo labels: added `kind/bug`
- 2025-06-04T09:26:45Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-06-04T09:26:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5496#issuecomment-2939289560)

cc @mbobrovskyi @mszadkow ptal

- 2025-06-04T09:27:10Z · @mimowo referenced in PR [#5495](https://github.com/kubernetes-sigs/kueue/pull/5495)
- 2025-09-02T09:45:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5496#issuecomment-3244592588)
- 2025-09-02T09:45:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-02T09:48:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5496#issuecomment-3244602822)

/remove-lifecycle stale

- 2025-09-02T09:48:05Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-01T10:45:27Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5496#issuecomment-3595851799)
- 2025-12-01T10:45:30Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-01T10:49:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5496#issuecomment-3595868833)

/close
we no longer have logs, and there have been many fixes to stability of the tests so maybe already resolved. If not resolved we anyway need to  wait for new occurrence to investigate, we will re-open then.

- 2025-12-01T10:49:51Z · @k8s-ci-robot closed this (completed)
- 2025-12-01T10:49:52Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5496#issuecomment-3595869237)
