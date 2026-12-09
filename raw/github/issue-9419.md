---
kind: issue
number: 9419
title: "KubeRay e2e tests cleanup"
url: "https://github.com/kubernetes-sigs/kueue/issues/9419"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-23T11:38:45Z
updated: 2026-02-24T07:01:37Z
closed: 2026-02-24T07:01:37Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["hiboyang"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9430]
reactions: 0
comments: 1
---

# Issue #9419: KubeRay e2e tests cleanup

## Description

**What would you like to be cleaned**:

Couple of cleanups:
- use the new helpers for the pre-existing tests in `test/e2e/singlecluster/kuberay_test.go` as they were added here:  https://github.com/kubernetes-sigs/kueue/pull/9102/changes#diff-8e3047d39693f7182e27b043adafb5a76db1d44c8923c03f7c561d8a3ea194a6R478-R483
- align the requests and limits for the Pods, 1500m seems too much. Maybe we could standardize at 500m or so

**Why is this needed**:

To keep the test code clean and easy to maintain.

## Timeline

- 2026-02-23T11:38:46Z · @mimowo labels: added `kind/cleanup`

### 2026-02-23T11:38:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9419#issuecomment-3944258828)

cc @hiboyang

- 2026-02-23T11:39:08Z · @mimowo referenced in PR [#9102](https://github.com/kubernetes-sigs/kueue/pull/9102)
- 2026-02-23T17:13:07Z · @hiboyang referenced in PR [#9430](https://github.com/kubernetes-sigs/kueue/pull/9430)
- 2026-02-24T07:01:38Z · @k8s-ci-robot closed this (completed)
