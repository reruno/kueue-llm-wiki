---
kind: issue
number: 5128
title: "Kueue batch admin/user roles do not reflect reality that Kueue is more than batch workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/5128"
state: closed
state_reason: not_planned
author: "kannon92"
author_association: MEMBER
created: 2025-04-25T19:12:11Z
updated: 2025-09-22T19:51:56Z
closed: 2025-09-22T19:51:55Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 7
---

# Issue #5128: Kueue batch admin/user roles do not reflect reality that Kueue is more than batch workloads

## Description

Can we rename these roles to kueue-admin or kueue-user? And avoid using batch for kueue?

## Timeline

### 2025-04-25T19:15:59Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5128#issuecomment-2831234601)

For reference I am referring to https://github.com/kubernetes-sigs/kueue/blob/main/config/components/rbac/batch_admin_role.yaml and https://github.com/kubernetes-sigs/kueue/blob/main/config/components/rbac/batch_user_role.yaml.

### 2025-04-25T19:16:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5128#issuecomment-2831236007)

Also https://kueue.sigs.k8s.io/docs/tasks/manage/rbac/.

### 2025-04-25T19:19:27Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5128#issuecomment-2831240979)

We want to handle this as part of https://github.com/kubernetes-sigs/kueue/issues/4286 since `batch admin` concept depends on the concept for `kueue is Job queueing system`.

I think we should change `Job` term, before.

- 2025-07-24T19:19:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5128#issuecomment-3114613831)
- 2025-07-24T19:19:51Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-08-23T19:40:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5128#issuecomment-3217289200)
- 2025-08-23T19:41:01Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-09-22T19:51:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5128#issuecomment-3321204559)
- 2025-09-22T19:51:55Z · @k8s-ci-robot closed this (not_planned)
- 2025-09-22T19:51:56Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5128#issuecomment-3321205147)
