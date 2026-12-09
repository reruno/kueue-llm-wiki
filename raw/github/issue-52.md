---
kind: issue
number: 52
title: "Publish kueue in GCR"
url: "https://github.com/kubernetes-sigs/kueue/issues/52"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-02-22T21:21:42Z
updated: 2022-03-04T20:59:47Z
closed: 2022-03-04T20:59:47Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: ["ArangoGutierrez"]
participants: ["alculquicondor", "ArangoGutierrez"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #52: Publish kueue in GCR

## Description

We don't necessarily need to wait for a production-ready version. We can publish alpha/beta builds

/kind feature

## Timeline

- 2022-02-22T21:21:43Z · @k8s-ci-robot labels: added `kind/feature`

### 2022-02-22T21:22:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/52#issuecomment-1048224081)

/priority important-longterm

- 2022-02-22T21:22:25Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2022-02-22T21:24:40Z · @alculquicondor referenced in PR [#51](https://github.com/kubernetes-sigs/kueue/pull/51)
- 2022-02-22T22:51:40Z · @ArangoGutierrez referenced in kubernetes/k8s.io PR [#3436](https://github.com/kubernetes/k8s.io/pull/3436)

### 2022-02-22T23:05:51Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/52#issuecomment-1048295426)

/assign

- 2022-02-22T23:05:52Z · @k8s-ci-robot assigned @ArangoGutierrez
- 2022-02-24T17:06:38Z · @ArangoGutierrez referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)
- 2022-03-01T22:23:45Z · @ArangoGutierrez referenced in PR [#84](https://github.com/kubernetes-sigs/kueue/pull/84)

### 2022-03-04T20:59:36Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/52#issuecomment-1059526444)

```bash
[eduardo@fedora-workstation ~]$ skopeo list-tags docker://gcr.io/k8s-staging-kueue
{
    "Repository": "gcr.io/k8s-staging-kueue",
    "Tags": []
}
```
Repo is up
/close

- 2022-03-04T20:59:47Z · @k8s-ci-robot (bot): @ArangoGutierrez: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/52#issuecomment-1059526537)
- 2022-03-04T20:59:47Z · @k8s-ci-robot closed this (completed)
- 2023-04-12T21:58:44Z · @ahg-g referenced in kubernetes-sigs/jobset issue [#22](https://github.com/kubernetes-sigs/jobset/issues/22)
