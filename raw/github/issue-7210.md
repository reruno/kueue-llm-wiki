---
kind: issue
number: 7210
title: "Kueue manifest for v0.13.6 has incorrect image reference for kueue-controller-manager"
url: "https://github.com/kubernetes-sigs/kueue/issues/7210"
state: closed
state_reason: completed
author: varunsyal
author_association: CONTRIBUTOR
created: 2025-10-08T17:47:13Z
updated: 2025-10-10T16:34:49Z
closed: 2025-10-10T10:02:23Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y", "varunsyal"]
mentioned: ["mimowo", "tenzen-y", "varunsyal"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #7210: Kueue manifest for v0.13.6 has incorrect image reference for kueue-controller-manager

## Description

**What happened**:
While using the new manifest with the 0.13.6 release, Kueue controller pods fail due to `ImagePullBackoffError`
Manifest: https://github.com/kubernetes-sigs/kueue/releases/download/v0.13.6/manifests.yaml
`image: registry.k8s.io/kueue/kueue:0.13.6`

**What you expected to happen**:
The new image should be:
`image: registry.k8s.io/kueue/kueue:v0.13.6`

**Environment**:
- Kubernetes version (use `kubectl version`): v1.32.8
- Kueue version (use `git describe --tags --dirty --always`): v0.13.6
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-10-08T17:47:14Z · @varunsyal labels: added `kind/bug`

### 2025-10-09T01:47:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7210#issuecomment-3383763726)

@varunsyal Thank you for reporting that. I fixed the release artifacts, and now they should work well.
Could you check those?

```shell
$ kubectl get pod -n kueue-system
NAME                                        READY   STATUS    RESTARTS   AGE
kueue-controller-manager-674c65d574-6wsh4   1/1     Running   0          99s
$ kubectl  get deployments.apps -n kueue-system kueue-controller-manager -ojsonpath="{.spec.template.spec.containers[0].image}"
registry.k8s.io/kueue/kueue:v0.13.6
```

- 2025-10-09T09:02:25Z · @mimowo referenced in issue [#7215](https://github.com/kubernetes-sigs/kueue/issues/7215)

### 2025-10-09T09:03:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7210#issuecomment-3384879156)

I opened https://github.com/kubernetes-sigs/kueue/issues/7215 to prevent similar mistakes in the future

### 2025-10-10T10:02:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7210#issuecomment-3389164575)

/close
I checked the artifacts are fixed using `image: registry.k8s.io/kueue/kueue:v0.13.6`, and did sanity testing on a live cluster.

We can open another issue if something is still missed.

- 2025-10-10T10:02:23Z · @k8s-ci-robot closed this (completed)
- 2025-10-10T10:02:24Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7210#issuecomment-3389164921)

### 2025-10-10T16:34:49Z · @varunsyal commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7210#issuecomment-3391095700)

Yes, I have confirmed that this is fixed. Thanks @tenzen-y @mimowo!
