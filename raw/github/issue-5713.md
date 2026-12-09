---
kind: issue
number: 5713
title: "☂️ Release v0.13.0 requirements"
url: "https://github.com/kubernetes-sigs/kueue/issues/5713"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-23T09:37:34Z
updated: 2025-07-07T07:48:55Z
closed: 2025-07-07T07:48:54Z
labels: []
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: ["dgrove-oss", "gabesaba", "kannon92", "mimowo", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #5713: ☂️ Release v0.13.0 requirements

## Description

We are targeting the release on 14th July.

#### Priorities

- https://github.com/kubernetes-sigs/kueue/issues/5505
- https://github.com/kubernetes-sigs/kueue/issues/5439

#### Nice-to-haves

- https://github.com/kubernetes-sigs/kueue/issues/2941
- https://github.com/kubernetes-sigs/kueue/issues/5712
- https://github.com/kubernetes-sigs/kueue/issues/4531
- https://github.com/kubernetes-sigs/kueue/issues/5313
- https://github.com/kubernetes-sigs/kueue/issues/5704
- https://github.com/kubernetes-sigs/kueue/issues/5141
- https://github.com/kubernetes-sigs/kueue/issues/5528
- https://github.com/kubernetes-sigs/kueue/issues/1833
- https://github.com/kubernetes-sigs/kueue/issues/5424
- https://github.com/kubernetes-sigs/kueue/issues/5719
- https://github.com/kubernetes-sigs/kueue/issues/5260

## Timeline

### 2025-06-23T09:41:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5713#issuecomment-2995702779)

Hi folks, it is less than a month since the planned release so let me post the planned features so that we can prioritize reviews.

cc @tenzen-y @dgrove-oss @gabesaba @mwielgus @mwysokin

### 2025-06-23T19:47:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5713#issuecomment-2997751457)

Is there any information on when TAS can be promoted to beta?

### 2025-06-24T05:36:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5713#issuecomment-2998884760)

Good question. We have this issue https://github.com/kubernetes-sigs/kueue/issues/3450 but it seems that all points there are already addressed. So from the perspective of what was planned initially we could do it even in 0.13.

However we have some ongoing work like 2level scheduling for JobSet and LWS, or node hot swap, and so we may prefer to wait for feedback and graduate in 0.14. 

@kannon92 do you have any expectations here from your side?

cc @mwysokin @mwielgus in case you have an opinion here.

### 2025-06-24T10:34:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5713#issuecomment-2999740508)

I don’t have any expectations. I just wasn’t sure when that would happen.

### 2025-06-24T10:40:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5713#issuecomment-2999757237)

I'm with @mimowo (Beta in 0.14)

- 2025-06-25T17:12:05Z · @mimowo referenced in issue [#5260](https://github.com/kubernetes-sigs/kueue/issues/5260)

### 2025-07-07T07:48:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5713#issuecomment-3043848217)

/close 
To continue tracking the release progress in https://github.com/kubernetes-sigs/kueue/issues/5886

- 2025-07-07T07:48:54Z · @k8s-ci-robot closed this (completed)
- 2025-07-07T07:48:55Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5713#issuecomment-3043848439)
