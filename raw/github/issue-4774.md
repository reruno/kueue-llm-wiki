---
kind: issue
number: 4774
title: "Kueue install via Helm not working."
url: "https://github.com/kubernetes-sigs/kueue/issues/4774"
state: closed
state_reason: completed
author: "LarsSven"
author_association: CONTRIBUTOR
created: 2025-03-24T13:15:41Z
updated: 2025-03-26T16:42:35Z
closed: 2025-03-26T16:42:35Z
labels: ["kind/documentation"]
milestone: null
assignees: ["KPostOffice"]
participants: ["kannon92", "KPostOffice", "LarsSven", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4791]
reactions: 0
comments: 7
---

# Issue #4774: Kueue install via Helm not working.

## Description

**What happened**:
I was trying to install kueue as a helm chart via
```
helm install kueue oci://us-central1-docker.pkg.dev/k8s-staging-images/kueue/charts/kueue --version="0.11.0" --create-namespace --namespace=kueue-system
```
as instructed here:
https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/README.md#install-chart-using-helm-v30

But I got:
```
Error: INSTALLATION FAILED: us-central1-docker.pkg.dev/k8s-staging-images/kueue/charts/kueue:0.11.0: not found
```

**What you expected to happen**:
I expected this command to succeed and install Kueue into my cluster

**How to reproduce it (as minimally and precisely as possible)**:
Run `helm install kueue oci://us-central1-docker.pkg.dev/k8s-staging-images/kueue/charts/kueue --version="0.11.0" --create-namespace --namespace=kueue-system` as described in the documentation

**Anything else we need to know?**:
I would like to install Kueue as a helm chart. I assume this is a documentation issue, so would it be possible to let me know what command would work for installing Kueue using an already published helm chart?

**Environment**:
- Kubernetes version (use `kubectl version`): v1.32.3
- Kueue version (use `git describe --tags --dirty --always`): v0.11.1
- Cloud provider or hardware configuration: Local (MiniKube)
- OS (e.g: `cat /etc/os-release`): Ubuntu 24.10
- Kernel (e.g. `uname -a`): 6.11.0-19-generic
- Install tools: Helm v3.17.2
- Others:

## Timeline

- 2025-03-24T13:15:41Z · @LarsSven labels: added `kind/bug`

### 2025-03-24T13:18:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4774#issuecomment-2748107719)

Try this: https://kueue.sigs.k8s.io/docs/installation/#install-by-helm for released versions

### 2025-03-24T13:20:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4774#issuecomment-2748113411)

I think this will work with "v": 
```
helm install kueue oci://us-central1-docker.pkg.dev/k8s-staging-images/kueue/charts/kueue --version="v0.11.1" --create-namespace --namespace=kueue-system
```
so it would be good to fix the docs, but we should also add a note to discourage use of staging registry for released versions.

### 2025-03-25T15:48:16Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4774#issuecomment-2751724340)

Just tested and made sure `0.11.0` is correct for `registry.k8s.io`. Do we want to update the [helm installation docs](https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/README.md#install-chart-using-helm-v30) to use official releases?

### 2025-03-25T16:33:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4774#issuecomment-2751860387)

Yes. feel free to submit a PR. We may also need to adjust the prepera-release-branch in the Makefile for updating this page when we do a new release.

### 2025-03-25T17:15:14Z · @LarsSven commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4774#issuecomment-2751986832)

> Try this: https://kueue.sigs.k8s.io/docs/installation/#install-by-helm for released versions

Just to confirm, this does indeed work, I did not find that link but only the one I linked when I was looking for a helm deployment. Thank you

### 2025-03-25T18:14:10Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4774#issuecomment-2752142509)

/assign

- 2025-03-25T18:14:13Z · @k8s-ci-robot assigned @KPostOffice
- 2025-03-25T18:35:40Z · @KPostOffice referenced in PR [#4791](https://github.com/kubernetes-sigs/kueue/pull/4791)

### 2025-03-26T13:18:36Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4774#issuecomment-2754375425)

/remove-kind bug
/kind documentation

- 2025-03-26T13:18:38Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/bug`
- 2025-03-26T16:42:35Z · @k8s-ci-robot closed this (completed)
