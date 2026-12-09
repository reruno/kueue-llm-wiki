---
kind: issue
number: 4377
title: "Allow one to use cert manager to secure prometheus endpoints"
url: "https://github.com/kubernetes-sigs/kueue/issues/4377"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-02-24T14:21:02Z
updated: 2025-03-13T17:19:51Z
closed: 2025-03-13T17:19:51Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kannon92"]
mentioned: ["mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4385]
reactions: 2
comments: 1
---

# Issue #4377: Allow one to use cert manager to secure prometheus endpoints

## Description

**What would you like to be added**:
We would like to use cert manager with our metrics endpoint.

**Why is this needed**:
Metrics are only secure by using https and requiring the service account access. 

We want to make sure that our metrics endpoint has tls options as this is a recommended approach for our organization.

**Plan**:

https://book.kubebuilder.io/reference/metrics#recommended-enabling-certificates-for-production-disabled-by-default

We will need to add more options to the metrics config api object to reference the certicates for metrics server configs.

See [here](https://github.com/kubernetes-sigs/kubebuilder/blob/master/testdata/project-v4/cmd/main.go#L84)

## Timeline

- 2025-02-24T14:21:03Z · @kannon92 labels: added `kind/feature`
- 2025-02-24T14:21:54Z · @kannon92 referenced in issue [#4164](https://github.com/kubernetes-sigs/kueue/issues/4164)
- 2025-02-24T14:35:49Z · @kannon92 referenced in openshift/kueue-operator PR [#31](https://github.com/openshift/kueue-operator/pull/31)
- 2025-02-24T22:13:26Z · @kannon92 referenced in PR [#4385](https://github.com/kubernetes-sigs/kueue/pull/4385)
- 2025-02-25T20:45:17Z · @kannon92 referenced in PR [#4404](https://github.com/kubernetes-sigs/kueue/pull/4404)

### 2025-02-26T00:20:58Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4377#issuecomment-2683583408)

@mimowo and @tenzen-y suggested I draft a KEP for this so we can clear up the supported options.

Opened https://github.com/kubernetes-sigs/kueue/pull/4404

- 2025-03-13T17:19:51Z · @k8s-ci-robot closed this (completed)
- 2025-03-14T20:46:38Z · @kannon92 referenced in issue [#4575](https://github.com/kubernetes-sigs/kueue/issues/4575)
- 2025-05-09T10:58:25Z · @mimowo referenced in issue [#3259](https://github.com/kubernetes-sigs/kueue/issues/3259)
