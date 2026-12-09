---
kind: issue
number: 3737
title: "Action Required: Replace Deprecated gcr.io/kubebuilder/kube-rbac-proxy"
url: "https://github.com/kubernetes-sigs/kueue/issues/3737"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2024-12-04T14:14:14Z
updated: 2024-12-16T13:14:55Z
closed: 2024-12-16T13:14:55Z
labels: ["kind/feature"]
milestone: null
assignees: ["kannon92", "mbobrovskyi"]
participants: ["kannon92", "mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3760]
reactions: 1
comments: 3
---

# Issue #3737: Action Required: Replace Deprecated gcr.io/kubebuilder/kube-rbac-proxy

## Description

See https://github.com/kubernetes-sigs/kubebuilder/discussions/3907.

TLDR gcr.io/kubebuilder/kube-rbac-proxy is going away early next year.  We patch the kueue deployment with it [here](https://github.com/kubernetes-sigs/kueue/blob/main/config/default/manager_auth_proxy_patch.yaml)

## Timeline

- 2024-12-04T14:14:14Z · @kannon92 labels: added `kind/feature`
- 2024-12-04T14:15:31Z · @kannon92 referenced in kubernetes-sigs/jobset issue [#721](https://github.com/kubernetes-sigs/jobset/issues/721)

### 2024-12-04T18:03:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3737#issuecomment-2518168039)

/assign

I'm working on https://github.com/kubernetes-sigs/jobset/issues/721 to prove this out and then I can take this work.

- 2024-12-04T18:03:28Z · @k8s-ci-robot assigned @kannon92

### 2024-12-05T10:12:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3737#issuecomment-2519847757)

It would be great to fix before 0.10, but maybe we can also cherry-pick the fix for 0.10.1. 
cc @PBundyra @mbobrovskyi 
in case you have some ideas what might be fix here, for reference, the slack thread: https://kubernetes.slack.com/archives/CAR30FCJZ/p1733334367510749

### 2024-12-05T16:34:07Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3737#issuecomment-2520853937)

/assign

- 2024-12-05T16:34:10Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-12-05T17:07:40Z · @mbobrovskyi referenced in PR [#3747](https://github.com/kubernetes-sigs/kueue/pull/3747)
- 2024-12-06T15:58:36Z · @mbobrovskyi referenced in PR [#3760](https://github.com/kubernetes-sigs/kueue/pull/3760)
- 2024-12-06T16:46:03Z · @kannon92 referenced in PR [#3764](https://github.com/kubernetes-sigs/kueue/pull/3764)
- 2024-12-16T13:14:55Z · @k8s-ci-robot closed this (completed)
