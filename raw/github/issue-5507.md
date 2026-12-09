---
kind: issue
number: 5507
title: "Automatically synchronize FGs and documentation FGs list"
url: "https://github.com/kubernetes-sigs/kueue/issues/5507"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-06-04T17:47:58Z
updated: 2026-01-23T07:05:29Z
closed: 2026-01-23T07:05:29Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["mimowo", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7927]
reactions: 0
comments: 6
---

# Issue #5507: Automatically synchronize FGs and documentation FGs list

## Description

**What would you like to be added**:
We want to investigate the way to automatically synchronize FGs and the documentation FGs list:

- FGs: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/features/kube_features.go
- Documentation FGs list: https://github.com/kubernetes-sigs/kueue/blob/main/site/content/en/docs/installation/_index.md#feature-gates-for-alpha-and-beta-features

**Why is this needed**:
We want to avoid unsynchronized documentation.

**Completion requirements**:

Before we implement any Kueue repository specific scripts, we want to investigate if there are any existing tools.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-04T17:48:00Z · @tenzen-y labels: added `kind/feature`
- 2025-06-04T17:48:52Z · @tenzen-y referenced in PR [#5506](https://github.com/kubernetes-sigs/kueue/pull/5506)

### 2025-06-04T17:48:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5507#issuecomment-2940883214)

cc @mimowo

- 2025-09-02T17:51:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5507#issuecomment-3246277643)
- 2025-09-02T17:51:41Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-02T17:53:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5507#issuecomment-3246281917)

/remove-lifecycle stale

- 2025-09-02T17:53:17Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-10-01T15:38:28Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5507#issuecomment-3357011489)

I haven’t found a tool that automatically keeps feature gates in sync between code and documentation, and these issues suggest such a tool doesn’t exist yet:

- https://github.com/kubernetes/website/issues/50992
- https://github.com/kubernetes/website/issues/52425

However, there is a tool in the Kubernetes repo that might help: 

- https://github.com/kubernetes/kubernetes/tree/v1.34.0/test/compatibility_lifecycle

This tool appears to generate a YAML file with feature gate information from the source code, which could serve as the source of truth. An example of this generated YAML file can be found here:
https://github.com/kubernetes/kubernetes/blob/master/test/compatibility_lifecycle/reference/versioned_feature_list.yaml

One approach for Kueue could be to generate this YAML file and then create a script to update the documentation based on it. Alternatively, we could build a script that updates the documentation directly from the source code in one step, without the intermediate YAML file.

- 2025-11-05T08:34:34Z · @mbobrovskyi referenced in issue [#7535](https://github.com/kubernetes-sigs/kueue/issues/7535)

### 2025-11-05T08:38:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5507#issuecomment-3489949200)

> One approach for Kueue could be to generate this YAML file and then create a script to update the documentation based on it. Alternatively, we could build a script that updates the documentation directly from the source code in one step, without the intermediate YAML file.

sgtm, this is similar to what @vladikkuzn is working on for metrics.

### 2025-11-25T13:31:07Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5507#issuecomment-3575683429)

/assign

- 2025-11-25T13:31:09Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-11-27T01:37:03Z · @vladikkuzn referenced in PR [#7927](https://github.com/kubernetes-sigs/kueue/pull/7927)
- 2026-01-23T07:05:29Z · @k8s-ci-robot closed this (completed)
