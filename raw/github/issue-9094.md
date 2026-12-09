---
kind: issue
number: 9094
title: "v1beta2 migration script - support large scale"
url: "https://github.com/kubernetes-sigs/kueue/issues/9094"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-10T13:10:31Z
updated: 2026-05-11T14:45:23Z
closed: 2026-05-11T14:45:22Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "mwielgus", "tenzen-y"]
mentioned: ["mbobrovskyi", "mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #9094: v1beta2 migration script - support large scale

## Description

**What would you like to be added**:

We have an issue using the mitigation script at large scale. https://raw.githubusercontent.com/kubernetes-sigs/kueue/main/hack/migrate-to-v1beta2.sh

The error we were getting:
```
Migrating workloads.kueue.x-k8s.io...
Error from server: conversion webhook for kueue.x-k8s.io/v1beta1, Kind=Workload failed: Post "[https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s](https://kueue-webhook-service.kueue-system.svc/convert?timeout=30s)": EOF
```

We were successful to migrate by splitting running the script namespace-by-namespace.

We may also need to do paging better, but maybe namespace-by-namespace is enough.

**Why is this needed**:

To support migrating to v1beta2 for large evironments.

## Timeline

- 2026-02-10T13:10:33Z · @mimowo labels: added `kind/feature`

### 2026-02-10T13:10:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9094#issuecomment-3877509790)

@mwielgus @mbobrovskyi

### 2026-02-10T13:27:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9094#issuecomment-3877607606)

/cc @mbobrovskyi 
tentatively, who is already familiar with that. We will sync on the next version of the script. Our patched version namespace-by-namespace must be cleaned up

### 2026-02-10T13:27:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9094#issuecomment-3877608586)

/assign @mbobrovskyi

- 2026-02-10T13:27:59Z · @k8s-ci-robot assigned @mbobrovskyi

### 2026-02-10T13:39:09Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9094#issuecomment-3877679422)

I can share my production cluster migration step in the following:

1. Update Kueue Controller Manager with `kustomize build "$KUEUE_V016_MANIFESTS_DIR" | kubectl apply --server-side --force-conflicts -f -`
2. Wait for all kueue-controller-managers ready (All replicas must be ready)
3. Execute `./migrate-to-v1beta2.sh`

I'm not sure if this is the expected approach. 
But, as I check your migration error (`Error from server: conversion webhook for kueue.x-k8s.io/v1beta1, Kind=Workload failed: Post "[https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s](https://kueue-webhook-service.kueue-system.svc/convert?timeout=30s)": EOF`), 2 possible errors are considered: (1 one of the kueue replicas is unavailable, or (2 a lack of replicas. In case of a large cluster, they should increase manager replicas as much as possible in advance because the concurrent webhook execution should be delegated to multiple kueue managers.

### 2026-02-10T13:42:27Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9094#issuecomment-3877696835)

> I can share my production cluster migration step in the following:

If it is not a secret how many workloads do you have?

### 2026-02-10T13:50:26Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9094#issuecomment-3877742263)

I think we need to add pagination to our script to allow batch updates instead of fetching all objects.

### 2026-02-10T14:03:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9094#issuecomment-3877838227)

> > I can share my production cluster migration step in the following:
> 
> If it is not a secret how many workloads do you have?

I shared my env in another space, then @mbobrovskyi confirmed that the error facing the env is far from my case.
So, I believe that batch processing would be worth it.

### 2026-02-10T14:28:03Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9094#issuecomment-3877980036)

The underlying problem is that conversion webhook needs to process the whole batch in 150 seconds. If the processing takes more, the list is dropped. How much Kueue can process and send back within these 150 seconds depends on the network and node performance but with workloads counted in XX k it definitely fails.

- 2026-02-11T17:00:59Z · @mimowo referenced in kubernetes/kubernetes issue [#136950](https://github.com/kubernetes/kubernetes/issues/136950)

### 2026-05-11T14:45:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9094#issuecomment-4421766106)

/close
I think at this point we have already converted most of the users to 0.16 with the script we have, using the approach of sharing batches by namespace.

We may revisit this topic of optimizing the script when we upgrade to v1beta3.

- 2026-05-11T14:45:22Z · @k8s-ci-robot closed this (completed)
- 2026-05-11T14:45:23Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9094#issuecomment-4421767017)
- 2026-10-08T21:01:23Z · @anguszzzz referenced in issue [#16983](https://github.com/kubernetes-sigs/kueue/issues/16983)
- 2026-10-08T21:05:01Z · @anguszzzz referenced in PR [#16984](https://github.com/kubernetes-sigs/kueue/pull/16984)
- 2026-10-14T00:14:55Z · @anguszzzz referenced in PR [#17159](https://github.com/kubernetes-sigs/kueue/pull/17159)
