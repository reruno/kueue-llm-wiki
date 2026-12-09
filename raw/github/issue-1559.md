---
kind: issue
number: 1559
title: "Flaky test for single pod integration"
url: "https://github.com/kubernetes-sigs/kueue/issues/1559"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-01-08T20:05:09Z
updated: 2024-01-09T00:04:02Z
closed: 2024-01-08T20:19:50Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor", "tenzen-y"]
mentioned: ["achernevskii", "alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #1559: Flaky test for single pod integration

## Description

**What happened**:

```
Expected pod to be deleted
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/pod/pod_controller_test.go:297 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc00102f5e0>: 
    pods "test-pod" not found
    {
        ErrStatus: {
            TypeMeta: {Kind: "", APIVersion: ""},
            ListMeta: {
                SelfLink: "",
                ResourceVersion: "",
                Continue: "",
                RemainingItemCount: nil,
            },
            Status: "Failure",
            Message: "pods \"test-pod\" not found",
            Reason: "NotFound",
            Details: {Name: "test-pod", Group: "", Kind: "pods", UID: "", Causes: nil, RetryAfterSeconds: 0},
            Code: 404,
        },
    }
```

**What you expected to happen**:

It looks like the Pod was actually deleted, but somehow the check is wrong.

**How to reproduce it (as minimally and precisely as possible)**:

https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-integration-main&width=20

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

- 2024-01-08T20:05:09Z · @alculquicondor labels: added `kind/bug`
- 2024-01-08T20:05:47Z · @alculquicondor referenced in PR [#1551](https://github.com/kubernetes-sigs/kueue/pull/1551)

### 2024-01-08T20:06:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1559#issuecomment-1881744931)

cc @achernevskii
/assign

- 2024-01-08T20:06:26Z · @k8s-ci-robot assigned @alculquicondor

### 2024-01-08T20:12:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1559#issuecomment-1881752980)

@alculquicondor Isn't this duplicated with #1501?

### 2024-01-08T20:13:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1559#issuecomment-1881754773)

And then, I fixed it in #1547

### 2024-01-08T20:19:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1559#issuecomment-1881762012)

Oops, sorry, I forgot to check for existing issues

/close

- 2024-01-08T20:19:51Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1559#issuecomment-1881762124)
- 2024-01-08T20:19:51Z · @k8s-ci-robot closed this (completed)

### 2024-01-09T00:04:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1559#issuecomment-1882010424)

/kind flake

- 2024-01-09T00:04:01Z · @k8s-ci-robot labels: added `kind/flake`
