---
kind: issue
number: 8782
title: "v1beta2: use for e2e performance testing"
url: "https://github.com/kubernetes-sigs/kueue/issues/8782"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-26T11:37:03Z
updated: 2026-08-07T07:34:55Z
closed: 2026-08-07T07:34:55Z
labels: ["lifecycle/stale", "kind/cleanup"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [13725]
reactions: 0
comments: 3
---

# Issue #8782: v1beta2: use for e2e performance testing

## Description

**What would you like to be cleaned**:

See example place: https://github.com/kubernetes-sigs/kueue/blob/main/test/performance/e2e/podgroups/templates/resource-flavor.yaml#L1

**Why is this needed**:

To migrate to v1beta2 consistently.

## Timeline

- 2026-01-26T11:37:04Z · @mimowo labels: added `kind/cleanup`

### 2026-01-26T11:53:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8782#issuecomment-3799189153)

Oh, this is used for test Configuration. We should probably postpone it and switch to v1beta2 after we fully remove v1beta1.

### 2026-04-14T09:44:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8782#issuecomment-4242921273)

> We should probably postpone it and switch to v1beta2 after we fully remove v1beta1.

Why do we need to wait until v1beta1 is removed? Currently all supported branches of Kueue use v1beta2 for storage and serving, and so I think we could use that for the performance tests, wdyt?

- 2026-07-13T10:00:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8782#issuecomment-4956749339)
- 2026-07-13T10:00:37Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-08-01T23:45:11Z · @YQ-Wang referenced in PR [#13725](https://github.com/kubernetes-sigs/kueue/pull/13725)
- 2026-08-07T07:34:55Z · @kubernetes-prow closed this (completed)
