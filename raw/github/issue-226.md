---
kind: issue
number: 226
title: "Rename image to registry.k8s.io/kueue/kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/226"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-04-20T15:01:27Z
updated: 2022-05-09T19:44:34Z
closed: 2022-05-09T19:44:34Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["ArangoGutierrez"]
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez"]
mentioned: ["arangogutierrez"]
issue_type: null
parent: null
sub_issues: []
closed_by: [255]
reactions: 0
comments: 3
---

# Issue #226: Rename image to registry.k8s.io/kueue/kueue

## Description

**What would you like to be cleaned**:

Rename images from `k8s.gcr.io/kueue/kueue` to `registry.k8s.io/kueue/kueue` for the next release.

**Why is this needed**:

https://groups.google.com/a/kubernetes.io/g/dev/c/DYZYNQ_A6_c/m/oD9_Q8Q9AAAJ?utm_medium=email&utm_source=footer

## Timeline

- 2022-04-20T15:01:27Z · @alculquicondor labels: added `kind/cleanup`
- 2022-04-20T15:02:05Z · @alculquicondor referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)

### 2022-05-07T17:23:29Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/226#issuecomment-1120245047)

/assign @ArangoGutierrez 

Eduardo, do you want to take this one?

- 2022-05-07T17:23:30Z · @k8s-ci-robot assigned @ArangoGutierrez

### 2022-05-09T13:58:03Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/226#issuecomment-1121137610)

Hey sure, an easy one to return after a long PTO

### 2022-05-09T14:41:55Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/226#issuecomment-1121194943)

Step 1, verify:

```bash
[eduardo@fedora-workstation k8s.io]$ skopeo list-tags docker://k8s.gcr.io/kueue/kueue
{
    "Repository": "k8s.gcr.io/kueue/kueue",
    "Tags": [
        "sha256-430bb4d26a05e4de56e3e10d8bc5ebb8de28f77d575d99a4cacc8edadcf7567b.sig",
        "v0.1",
        "v0.1.0"
    ]
}
[eduardo@fedora-workstation k8s.io]$ skopeo list-tags docker://registry.k8s.io/kueue/kueue
{
    "Repository": "registry.k8s.io/kueue/kueue",
    "Tags": [
        "sha256-430bb4d26a05e4de56e3e10d8bc5ebb8de28f77d575d99a4cacc8edadcf7567b.sig",
        "v0.1",
        "v0.1.0"
    ]
}
```

- 2022-05-09T14:55:15Z · @ArangoGutierrez referenced in PR [#255](https://github.com/kubernetes-sigs/kueue/pull/255)
- 2022-05-09T19:44:34Z · @k8s-ci-robot closed this (completed)
