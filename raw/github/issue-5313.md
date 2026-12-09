---
kind: issue
number: 5313
title: "Workloads requesting TAS cannot run via MultiKueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/5313"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-22T14:18:49Z
updated: 2025-11-07T09:34:50Z
closed: 2025-11-07T09:12:56Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg", "vladikkuzn"]
participants: ["CecileRobertMichon", "IrvingMg", "jessicaxiejw", "kerthcet", "mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["cecilerobertmichon", "irvingmg", "jessicaxiejw", "mszadkow", "mwielgus", "mwysokin", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5361]
reactions: 2
comments: 10
---

# Issue #5313: Workloads requesting TAS cannot run via MultiKueue

## Description

**What happened**:

We cannot run workloads requesting TAS via MultiKueue. This is problematic, because TAS workloads have dedicated annotations like "preferred: rack". However workloads with such annotations only match TAS ResourceFlavors.

**What you expected to happen**:

We can configure Kueue to schedule workloads requesting TAS via MultiKueue. They should execute on the workers, but we should have a way to run them.

The natural approach is to configure TAS RF on the management cluster (both on manager and worker). 

**How to reproduce it (as minimally and precisely as possible)**:

1. Setup MultiKueue and configure CQ using TAS ResourceFlavor. The CQ will get deactivated immediately because of the soft validation we have: https://github.com/kubernetes-sigs/kueue/blob/4bfc9a0ec7d6d32b8b29eeba9baf7b42cfdf3508/pkg/cache/clusterqueue.go#L243-L246

## Timeline

- 2025-05-22T14:18:50Z · @mimowo labels: added `kind/bug`

### 2025-05-22T14:19:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5313#issuecomment-2901410066)

/assign @IrvingMg 
who already started to look into running TAS workloads over MultiKueue and hit the issue.

cc @mwysokin @mwielgus @tenzen-y @mszadkow

- 2025-05-22T14:19:38Z · @k8s-ci-robot assigned @IrvingMg
- 2025-05-26T16:12:48Z · @IrvingMg referenced in PR [#5361](https://github.com/kubernetes-sigs/kueue/pull/5361)

### 2025-05-28T02:28:35Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5313#issuecomment-2914699720)

Hey, what's the current status with multiKueue + TAS? No updates on website I believe.

### 2025-05-28T03:26:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5313#issuecomment-2914779377)

> Hey, what's the current status with multiKueue + TAS? No updates on website I believe.

As described in this issue, TAS+MultiKueue does not work well even though you use Kueue v0.12.0.

### 2025-05-28T03:28:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5313#issuecomment-2914780851)

As a feature stage, TAS is alpha, and MultiKueue is Beta. However, we do not have any feature stage against that combination.

### 2025-05-28T04:02:33Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5313#issuecomment-2914834520)

Thanks.

- 2025-06-04T09:01:32Z · @mimowo referenced in PR [#5417](https://github.com/kubernetes-sigs/kueue/pull/5417)

### 2025-06-20T17:08:48Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5313#issuecomment-2992293621)

/assign @vladikkuzn

- 2025-06-20T17:08:50Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-06-24T06:47:00Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)
- 2025-08-11T12:26:53Z · @mimowo referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)

### 2025-09-02T16:44:23Z · @CecileRobertMichon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5313#issuecomment-3246073131)

Very interested in this feature

### 2025-09-02T16:49:10Z · @jessicaxiejw commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5313#issuecomment-3246087619)

same here, would be nice to have the feature

- 2025-10-13T12:34:52Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)
- 2025-11-07T09:12:57Z · @k8s-ci-robot closed this (completed)

### 2025-11-07T09:25:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5313#issuecomment-3501470853)

@jessicaxiejw @CecileRobertMichon @mwysokin I just merged the feature, and it will be released as part of 0.15, planned tentatively for 17th November, but may slit up to 2 weeks.

- 2025-11-07T09:33:38Z · @mimowo referenced in issue [#7579](https://github.com/kubernetes-sigs/kueue/issues/7579)

### 2025-11-07T09:34:43Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5313#issuecomment-3501507611)

I also opened a task to document it: https://github.com/kubernetes-sigs/kueue/issues/7579
