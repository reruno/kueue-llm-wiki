---
kind: issue
number: 1101
title: "OLM release so project is listed in operatorhub"
url: "https://github.com/kubernetes-sigs/kueue/issues/1101"
state: closed
state_reason: not_planned
author: knelasevero
author_association: MEMBER
created: 2023-09-08T15:15:12Z
updated: 2024-03-28T01:34:08Z
closed: 2024-03-28T01:34:05Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["knelasevero"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #1101: OLM release so project is listed in operatorhub

## Description

**What would you like to be added**:
A new release process so kueue is listed in the operatorhub portal: https://operatorhub.io/

**Why is this needed**:
This is a nice to have. Openshift users or people that have OLM installed in their cluster would have this additional way to install the project and manage the life-cycle of this controller

**Description:**
The easier way to publish something on operatorhub is if your controller/operator was already developed with Operator SDK, as it makes it easier to generate the required artifacts to create the pull request at: https://github.com/operator-framework/community-operators

Having an operator on top of everything benefits some projects, if they are difficult to install and maintain, or if you want to limit what users can do, exposing less stuff through this operator. This is not the case for kueue (I think). So I think it would make sense to figure out a way to just publish kueue controller directly on operatorhub. More discussion about this on slack: https://kubernetes.slack.com/archives/C09TP78DV/p1694106488946969?thread_ts=1693221954.320929&cid=C09TP78DV

Would be great if all tooling that helps assembling/testing olm bundles were independent of operator-sdk, but what we can do is follow similar approach to what cert-manager folks did in https://github.com/cert-manager/cert-manager-olm#readme. They install OperatorSDK and use some hacks to generate the valid bundle/catalog images to be published at the community operatorhub. 

I created a POC here from a fork of that repo and the bundle generation seems to be ok: https://github.com/knelasevero/kueue-olm/commit/4b24b9cd448670f7146976cff506439a961feedc

To properly test this or create a new test release we first need to figure out how much of this will be possible to be automated through CI, and how much will be manual. Probably creating the PR to https://github.com/operator-framework/community-operators would be manual. We also need to figure out where to publish these bundle/catalog images (registry.k8s.io/kueue/  I assume) then we need to reference them in that PR.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
We can add the design doc (if needed) after having an initial discussion here in this issue.
- [ ] Docs update
- [ ] Figure out where we are going to push the bundle/catalog images

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-09-08T15:15:12Z · @knelasevero labels: added `kind/feature`
- 2024-01-27T23:52:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1101#issuecomment-1913373504)
- 2024-01-27T23:52:55Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-02-27T00:41:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1101#issuecomment-1965586806)
- 2024-02-27T00:41:30Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-03-28T01:34:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1101#issuecomment-2024243046)
- 2024-03-28T01:34:06Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1101#issuecomment-2024243088)
- 2024-03-28T01:34:06Z · @k8s-ci-robot closed this (not_planned)
