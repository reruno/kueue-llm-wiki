---
kind: issue
number: 8780
title: "[Dev mode] Trying to reuse a newly created cluster fails"
url: "https://github.com/kubernetes-sigs/kueue/issues/8780"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-26T11:25:03Z
updated: 2026-02-09T15:27:26Z
closed: 2026-02-09T15:27:26Z
labels: ["kind/bug"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["kshalot", "mbobrovskyi", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8805]
reactions: 0
comments: 3
---

# Issue #8780: [Dev mode] Trying to reuse a newly created cluster fails

## Description

**What happened**:

I tried to run `E2E_MODE=dev make kind-image-build test-e2e` twice (with tests focused), but it fails on the second attempt.

**What you expected to happen**:

Re-run e2e tests on a cluster created by the previous run

**How to reproduce it (as minimally and precisely as possible)**:

1. Mark some test as focused using "FIt"
2. Run `E2E_MODE=dev make kind-image-build test-e2e` all good
3. Rerun `E2E_MODE=dev make kind-image-build test-e2e` fails with `error: SchemaError(sigs.k8s.io/kueue/apis/visibility/v1beta1.PendingWorkloadsSummary.items): unknown model in reference: "sigs.k8s.io~1kueue~1apis~1visibility~1v1beta1.PendingWorkload"`

**Anything else we need to know?**:

This is a follow up to https://github.com/kubernetes-sigs/kueue/issues/8093

## Timeline

- 2026-01-26T11:25:04Z · @mimowo labels: added `kind/bug`

### 2026-01-26T11:25:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8780#issuecomment-3799089559)

cc @vladikkuzn @kshalot @mbobrovskyi  ptal

### 2026-01-26T11:29:51Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8780#issuecomment-3799105412)

/assign @vladikkuzn

- 2026-01-26T11:29:53Z · @k8s-ci-robot assigned @vladikkuzn
- 2026-01-27T04:51:02Z · @vladikkuzn referenced in PR [#8805](https://github.com/kubernetes-sigs/kueue/pull/8805)
- 2026-01-29T16:57:32Z · @tenzen-y referenced in issue [#8873](https://github.com/kubernetes-sigs/kueue/issues/8873)

### 2026-01-29T17:00:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8780#issuecomment-3818993262)

This seems not only for development: https://github.com/kubernetes-sigs/kueue/issues/8873

- 2026-02-09T15:27:26Z · @k8s-ci-robot closed this (completed)
