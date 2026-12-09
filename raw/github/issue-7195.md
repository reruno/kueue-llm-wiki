---
kind: issue
number: 7195
title: "TrainJob is missing rbac for batch-admin or batch-user"
url: "https://github.com/kubernetes-sigs/kueue/issues/7195"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-10-07T14:17:55Z
updated: 2025-10-07T16:37:02Z
closed: 2025-10-07T16:37:02Z
labels: []
milestone: null
assignees: ["kannon92"]
participants: ["andreyvelich", "kannon92", "mimowo"]
mentioned: ["andreyvelich", "astefanutti", "kaisoz", "kannon92", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7196]
reactions: 0
comments: 10
---

# Issue #7195: TrainJob is missing rbac for batch-admin or batch-user

## Description

When we onboard a new controller, we need to add rbac for admin and user roles.

We should add TrainJob rbac [here](https://github.com/kubernetes-sigs/kueue/tree/main/config/components/rbac).

## Timeline

### 2025-10-07T14:18:16Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7195#issuecomment-3377117475)

cc @tenzen-y @kaisoz @mimowo @astefanutti @andreyvelich

### 2025-10-07T14:22:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7195#issuecomment-3377135363)

Oh, good spot! Would you like to provide a fix?

### 2025-10-07T14:29:51Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7195#issuecomment-3377173725)

Does a kueue admin just need TrainJob permissions?

I wasn't sure about clustertrainingruntimes or traininingruntimes.

### 2025-10-07T14:33:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7195#issuecomment-3377187436)

Good question. I'm also not clear about users if they should see the cluster scope resources.

I guess we could start on the conservative side and only allow seeing namespaced objects.

### 2025-10-07T14:33:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7195#issuecomment-3377188841)

/assign

- 2025-10-07T14:33:26Z · @k8s-ci-robot assigned @kannon92
- 2025-10-07T14:39:11Z · @kannon92 referenced in PR [#7196](https://github.com/kubernetes-sigs/kueue/pull/7196)

### 2025-10-07T14:39:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7195#issuecomment-3377213210)

PR is up. https://github.com/kubernetes-sigs/kueue/pull/7196

We should carry this to 0.14.

### 2025-10-07T14:46:51Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7195#issuecomment-3377245546)

Thanks for reporting this @kannon92!

>Good question. I'm also not clear about users if they should see the cluster scope resources.

Any concerns to give users read permission over ClusterTrainingRuntime even tho it is cluster-scoped ?
Yes, we will require to create ClusterRoleBinding for that.

### 2025-10-07T14:50:32Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7195#issuecomment-3377265777)

> Any concerns to give users read permission over ClusterTrainingRuntime even tho it is cluster-scoped ?

Generally cluster resources are cluster admin restricted. We don't give users read permissions for Kueue cluster resources either.

A kueue admin usually only has the rights to view cluster resources (see https://github.com/kubernetes-sigs/kueue/blob/main/config/components/rbac/clusterqueue_viewer_role.yaml)

### 2025-10-07T14:54:35Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7195#issuecomment-3377289055)

So it looks like we can leverage `clusterqueue-viewer-role` to read information from the ClusterTrainingRuntime, right ?

### 2025-10-07T15:02:36Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7195#issuecomment-3377326999)

> So it looks like we can leverage `clusterqueue-viewer-role` to read information from the ClusterTrainingRuntime, right ?

No, that role only gives a batch-admin access to read ClusterQueues.

- 2025-10-07T16:37:02Z · @k8s-ci-robot closed this (completed)
