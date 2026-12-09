---
kind: issue
number: 7684
title: "According to the documentation, the `kueue.x-k8s.io/v1beta1` CRD will be installed."
url: "https://github.com/kubernetes-sigs/kueue/issues/7684"
state: closed
state_reason: completed
author: "kennygt51"
author_association: CONTRIBUTOR
created: 2025-11-17T02:07:03Z
updated: 2025-11-17T05:09:38Z
closed: 2025-11-17T05:09:38Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["kennygt51", "mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7685]
reactions: 0
comments: 1
---

# Issue #7684: According to the documentation, the `kueue.x-k8s.io/v1beta1` CRD will be installed.

## Description

**What happened**:

to follow readme kubectl apply single-clusterqqueue-setup.yaml, so there is below error messages.
I think the reason why this is a diff CRD version example yaml and CRD applied.

According to the [docs](https://kueue.sigs.k8s.io/docs/installation/), I ran `kubectl apply -f single-clusterqueue-setup.yaml`, but I got the following error messages.  
I think the issue is caused by a difference between the CRD version in the example YAML and the one that was actually applied.

```bash
> kubectl apply -f single-clusterqueue-setup.yaml
resource mapping not found for name: "default-flavor" namespace: "" from "single-clusterqueue-setup.yaml": no matches for kind "ResourceFlavor" in version "kueue.x-k8s.io/v1beta2"
ensure CRDs are installed first
resource mapping not found for name: "cluster-queue" namespace: "" from "single-clusterqueue-setup.yaml": no matches for kind "ClusterQueue" in version "kueue.x-k8s.io/v1beta2"
ensure CRDs are installed first
resource mapping not found for name: "user-queue" namespace: "default" from "single-clusterqueue-setup.yaml": no matches for kind "LocalQueue" in version "kueue.x-k8s.io/v1beta2"
ensure CRDs are installed first
```

**What you expected to happen**:

The correct kind/version (kueue.x-k8s.io/v1beta2) will be installed through the getting started procedure.

**How to reproduce it (as minimally and precisely as possible)**:

Install it according to the documentation.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-11-17T02:07:04Z · @kennygt51 labels: added `kind/bug`

### 2025-11-17T04:13:03Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7684#issuecomment-3539878932)

It’s because we updated the examples on the main branch to use the `v1beta2` version (see https://github.com/kubernetes-sigs/kueue/pull/7409). You can apply it using the `release-0.14` branch or the `website` branch.

We should probably update the links to use version-agnostic URLs, similar to what we do here: https://kueue.sigs.k8s.io/docs/installation/#install-by-kubectl.

- 2025-11-17T04:54:35Z · @mbobrovskyi referenced in PR [#7685](https://github.com/kubernetes-sigs/kueue/pull/7685)
- 2025-11-17T05:09:38Z · @k8s-ci-robot closed this (completed)
