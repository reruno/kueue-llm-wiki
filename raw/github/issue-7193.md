---
kind: issue
number: 7193
title: "[pull-kueue-test-unit-main] flakes"
url: "https://github.com/kubernetes-sigs/kueue/issues/7193"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-07T13:21:14Z
updated: 2026-05-11T07:24:32Z
closed: 2026-05-11T07:24:31Z
labels: ["kind/bug", "kind/flake", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #7193: [pull-kueue-test-unit-main] flakes

## Description

/kind flake

**What happened**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7192/pull-kueue-test-unit-main/1975548359393415168

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:

```
✓  pkg/visibility/api/v1beta1 (4.917s) (coverage: 1.7% of statements in ./...)
✓  pkg/workload (5.104s) (coverage: 3.4% of statements in ./...)
✓  pkg/workloadslicing (5.128s) (coverage: 1.7% of statements in ./...)
✓  pkg/scheduler (1m27.613s) (coverage: 18.6% of statements in ./...)
=== Errors
go tool covdata: fork/exec /root/.cache/go-build/c1/c1707552bde119e88452d113c7246675a793dfb74fec88738715040232b0eab9-d/covdata: text file busy
DONE 9666 tests, 1 error in 270.700s
make: *** [Makefile-test.mk:68: test] Error 1
```

## Timeline

- 2025-10-07T13:21:15Z · @mimowo labels: added `kind/bug`
- 2025-10-07T13:21:17Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-10-07T13:21:33Z · @mimowo referenced in PR [#7192](https://github.com/kubernetes-sigs/kueue/pull/7192)

### 2025-12-19T10:47:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7193#issuecomment-3674574590)

/priority important-longterm

- 2025-12-19T10:47:09Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T12:48:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7193#issuecomment-4089901419)
- 2026-03-19T12:48:23Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T13:17:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7193#issuecomment-4273737982)
- 2026-04-18T13:17:55Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-05-11T07:24:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7193#issuecomment-4418403828)

/close
I haven't seen this re-occur since the time of creation. Let's open if this re-occurs.

- 2026-05-11T07:24:31Z · @k8s-ci-robot closed this (completed)
- 2026-05-11T07:24:32Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7193#issuecomment-4418404463)
