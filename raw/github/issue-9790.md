---
kind: issue
number: 9790
title: "Temporarily restore the FlavorFungibilityImplicitPreferenceDefault feature gate to allow upgrades"
url: "https://github.com/kubernetes-sigs/kueue/issues/9790"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-10T16:25:37Z
updated: 2026-03-12T07:05:43Z
closed: 2026-03-12T07:05:43Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["mimowo", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9814, 9829]
reactions: 0
comments: 4
---

# Issue #9790: Temporarily restore the FlavorFungibilityImplicitPreferenceDefault feature gate to allow upgrades

## Description

**What would you like to be added**:

I would like to temporarily restore the  FlavorFungibilityImplicitPreferenceDefault feature gate to allow easier upgrade to 0.16 without changing in modelling.

**Why is this needed**:

To allow users an upgrade to 0.16 asap, and only later to drop the feature gate.

## Timeline

- 2026-03-10T16:25:38Z · @mimowo labels: added `kind/feature`

### 2026-03-10T16:26:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9790#issuecomment-4032776558)

/assign @vladikkuzn 
who worked on the feature gate and the preference field. 
cc @tenzen-y

- 2026-03-10T16:26:27Z · @k8s-ci-robot assigned @vladikkuzn

### 2026-03-10T16:54:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9790#issuecomment-4032960799)

Note that using the `flavorFungability.preference` in 0.15 is tricky also due to the bug: https://github.com/kubernetes-sigs/kueue/pull/9464. So now the users need to essentially move to 0.16 and use `flavorFungability.preference` in one change. Clearly, stepwise upgrade is better experience - first keep feature gate and upgrade to 0.16.3, then use the field, then drop the feature gate.

### 2026-03-10T17:04:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9790#issuecomment-4033038950)

I synced with @mimowo offline, then we reached to agreement.

### 2026-03-10T17:09:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9790#issuecomment-4033070438)

The primary reason why I agreed this decision is that the preference field had very critical bugs for a while.

This means that this field behavior was unstable, and users probably not to introduce such unstable feature when they upgrade Kueue version because they want to minimize the risk at Kueue updates.

- 2026-03-11T17:43:53Z · @vladikkuzn referenced in PR [#9814](https://github.com/kubernetes-sigs/kueue/pull/9814)
- 2026-03-12T07:05:43Z · @k8s-ci-robot closed this (completed)
- 2026-03-12T09:44:16Z · @vladikkuzn referenced in PR [#9829](https://github.com/kubernetes-sigs/kueue/pull/9829)
