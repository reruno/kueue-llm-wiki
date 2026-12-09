---
kind: issue
number: 3363
title: "[kjobctl] Make the output of the \"describe job\" command a viable yaml"
url: "https://github.com/kubernetes-sigs/kueue/issues/3363"
state: closed
state_reason: completed
author: "BluValor"
author_association: NONE
created: 2024-10-29T15:47:56Z
updated: 2024-11-12T12:49:59Z
closed: 2024-11-12T12:49:57Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["BluValor", "mbobrovskyi"]
mentioned: ["mimowo", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #3363: [kjobctl] Make the output of the "describe job" command a viable yaml

## Description

**What would you like to be added**:
Make the output of the "describe job" command a viable yaml (parsable while maintaining the same intended structure).

**Why is this needed**:
The output of this command is currently human readable but cannot be used with scripts easily. 

**Completion requirements**:
The output of the "describe job" command should be parsable by yaml. The listings should be parsed properly.
It would also be fine it this option is hidden under a flag (like "-o yaml").

## Timeline

- 2024-10-29T15:47:56Z · @BluValor labels: added `kind/feature`

### 2024-10-29T15:50:19Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3363#issuecomment-2444677203)

Did you try `kjobctl list job name -o yaml`?

### 2024-10-29T15:58:33Z · @BluValor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3363#issuecomment-2444700862)

> Did you try `kjobctl list job name -o yaml`?

Haven't found this one, thank you. :)

It would still be nice to have this option for the "describe job", but it seems this will be enough for my use case.

Feel free to close this issue as resolved.

### 2024-10-29T16:02:06Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3363#issuecomment-2444710495)

We are aiming to make `kjobctl` as similar to `kubectl` as possible. Note that `kubectl describe` does not support the `-o yaml` option.

cc: @mimowo @mwysokin

### 2024-11-12T12:49:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3363#issuecomment-2470449496)

/close

- 2024-11-12T12:49:57Z · @k8s-ci-robot closed this (completed)
- 2024-11-12T12:49:58Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3363#issuecomment-2470449691)
