---
kind: issue
number: 5983
title: "Graduate ManagedJobsNamespaceSelector to GA"
url: "https://github.com/kubernetes-sigs/kueue/issues/5983"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-07-15T16:22:41Z
updated: 2025-07-17T05:28:25Z
closed: 2025-07-17T05:28:25Z
labels: []
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: ["kannon92", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5987]
reactions: 0
comments: 6
---

# Issue #5983: Graduate ManagedJobsNamespaceSelector to GA

## Description

This is a very useful feature and I like to discuss what would be needed to graduate this feature to GA.

## Timeline

- 2025-07-15T18:02:11Z · @kannon92 referenced in PR [#5638](https://github.com/kubernetes-sigs/kueue/pull/5638)
- 2025-07-16T02:54:42Z · @kannon92 referenced in PR [#5987](https://github.com/kubernetes-sigs/kueue/pull/5987)

### 2025-07-16T02:55:01Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5983#issuecomment-3076542136)

/assign

Opened up https://github.com/kubernetes-sigs/kueue/pull/5987.

- 2025-07-16T02:55:03Z · @k8s-ci-robot assigned @kannon92

### 2025-07-16T07:36:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5983#issuecomment-3077362234)

@kannon92 @mimowo Will we graduate only ManagedJobsNamespaceSelector to GA in v0.13, and drop ManagedJobsNamespaceSelectorAlwaysRespected in v0.14?

https://github.com/kubernetes-sigs/kueue/blob/f4a78e032c0d116860d7dff15d445952a65e6904/keps/3589-manage-jobs-selectively/kep.yaml#L26-L28

### 2025-07-16T08:09:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5983#issuecomment-3077475720)

I prefer to give users more time to provide feedback before GA-ing ManagedJobsNamespaceSelectorAlwaysRespected, so I would suggest 0.15.

### 2025-07-16T09:18:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5983#issuecomment-3077705988)

> I prefer to give users more time to provide feedback before GA-ing ManagedJobsNamespaceSelectorAlwaysRespected, so I would suggest 0.15.

SGTM

### 2025-07-16T10:13:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5983#issuecomment-3077892115)

I see them as different features. And given that we are building upon the OP feature I wanted to see if we should graduate this feature.

### 2025-07-16T13:34:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5983#issuecomment-3078654813)

> I see them as different features. And given that we are building upon the OP feature I wanted to see if we should graduate this feature.

IIUC, the ManagedJobsNamespaceSelectorAlwaysRespected was introduced for making migraion period.
So, I'm ok with removing it in the v0.15. If @kannon92 want to keep it for a while, it is also ok for me.

- 2025-07-17T05:28:25Z · @k8s-ci-robot closed this (completed)
- 2025-07-17T06:55:26Z · @mbobrovskyi referenced in PR [#6001](https://github.com/kubernetes-sigs/kueue/pull/6001)
