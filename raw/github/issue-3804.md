---
kind: issue
number: 3804
title: "Allow for feature gates to be configured via the configuration API"
url: "https://github.com/kubernetes-sigs/kueue/issues/3804"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2024-12-10T20:47:46Z
updated: 2024-12-11T14:28:05Z
closed: 2024-12-11T14:28:05Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: ["dgrove-oss", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3805]
reactions: 0
comments: 3
---

# Issue #3804: Allow for feature gates to be configured via the configuration API

## Description

**What would you like to be added**:

Feature gates should also be configurable via configuration API.

**Why is this needed**:

I am working on an operator to manage upgrades/configuring of Kueue. Since Kueue deployment uses a configmap I am able to "configure" kueue via changing values in the config map for other personas. 

My hope is to avoid changing the deployment spec of Kueue so I can keep the configuring and upgrades of kueue separate from having to change the deployment.

If users would like to enable feature gates, they would have to modify the CLI arguments of Kueue.

It would be ideal to have a corresponding API for feature gates in the configuration so one can specify either the CLI or the component config.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-10T20:47:46Z · @kannon92 labels: added `kind/feature`
- 2024-12-10T21:51:22Z · @kannon92 referenced in PR [#3805](https://github.com/kubernetes-sigs/kueue/pull/3805)

### 2024-12-11T07:54:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3804#issuecomment-2534417920)

This is the generic K8s way. For example, the kubeadm [ClusterConfiguration](https://kubernetes.io/docs/reference/config-api/kubeadm-config.v1beta4/#kubeadm-k8s-io-v1beta4-ClusterConfiguration) has similar field.
So, we can accept this feature request.

### 2024-12-11T08:07:07Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3804#issuecomment-2534631913)

I can also see this useful. Currently adding the feature-gates to the Kueue Deployment in a script is a bit hacky, because it requires editing the command line "feature-gates" argument, which is not structured - so tricky to do with jq or yq.

### 2024-12-11T09:27:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3804#issuecomment-2535294464)

This change can also be used to adjust e2e configuration between suites, which can be helpful to finally e2e test manageJobsWithoutQueueName. cc @mbobrovskyi @dgrove-oss . In reference to https://github.com/kubernetes-sigs/kueue/issues/3767.

- 2024-12-11T14:28:05Z · @k8s-ci-robot closed this (completed)
- 2024-12-12T06:39:27Z · @mimowo referenced in issue [#3767](https://github.com/kubernetes-sigs/kueue/issues/3767)
