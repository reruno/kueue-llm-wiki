---
kind: issue
number: 875
title: "Build images using kube-cross"
url: "https://github.com/kubernetes-sigs/kueue/issues/875"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-06-19T12:02:17Z
updated: 2023-06-26T12:35:49Z
closed: 2023-06-26T12:35:49Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [879]
reactions: 0
comments: 2
---

# Issue #875: Build images using kube-cross

## Description

**What would you like to be cleaned**:

Use image `registry.k8s.io/build-image/kube-cross` instead of golang.

**Why is this needed**:

The build/test bots are hitting a lot of quota issues with docker registry.

## Timeline

- 2023-06-19T12:02:17Z · @alculquicondor labels: added `kind/cleanup`

### 2023-06-19T12:24:26Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/875#issuecomment-1597094489)

/assign

- 2023-06-19T12:24:28Z · @k8s-ci-robot assigned @trasc
- 2023-06-20T13:24:39Z · @trasc referenced in PR [#879](https://github.com/kubernetes-sigs/kueue/pull/879)

### 2023-06-20T13:32:13Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/875#issuecomment-1598800179)

One problem with `registry.k8s.io/build-image/kube-cross` is the image size which is approximately 7X bigger that the one we are currently using. 
![Screenshot from 2023-06-19 17-37-22](https://github.com/kubernetes-sigs/kueue/assets/55734665/4bf8ddd1-66da-4acd-a3df-c985adc1b364)

An alternative could be to run all the e2e in a single job,  resulting in replacing 4x6min jobs with 1x10min. (#879)
[sample-run](https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/879/pull-kueue-test-e2e-main-1-27/1671143445764247552)

- 2023-06-20T14:48:31Z · @alculquicondor referenced in kubernetes/k8s.io issue [#5451](https://github.com/kubernetes/k8s.io/issues/5451)
- 2023-06-26T12:35:50Z · @k8s-ci-robot closed this (completed)
