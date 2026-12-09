---
kind: issue
number: 1125
title: "Missmatch compatibilities with sigs.k8s.io/controller-runtime"
url: "https://github.com/kubernetes-sigs/kueue/issues/1125"
state: closed
state_reason: completed
author: raviand
author_association: NONE
created: 2023-09-15T17:20:07Z
updated: 2023-09-16T06:42:19Z
closed: 2023-09-16T06:42:18Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["raviand", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #1125: Missmatch compatibilities with sigs.k8s.io/controller-runtime

## Description

I'm trying to update all the versions in a controller and I found a compatibility issue between the latest stable version of this repo
sigs.k8s.io/kueue v0.4.1
vs the latest stable version of the controller-runtime
sigs.k8s.io/controller-runtime v016.1

**What happened**:
running the controller's test
```
rvidela@LG-W-RVID402:/mnt/c/Users/rvidela/GolangProject/src/microservice-controller$ go test ./... -v
# sigs.k8s.io/kueue/pkg/config
/home/rvidela/go/pkg/mod/sigs.k8s.io/kueue@v0.4.1/pkg/config/config.go:51:7: o.MetricsBindAddress undefined (type *manager.Options has no field or method MetricsBindAddress)
/home/rvidela/go/pkg/mod/sigs.k8s.io/kueue@v0.4.1/pkg/config/config.go:52:5: o.MetricsBindAddress undefined (type *manager.Options has no field or method MetricsBindAddress)
```

**What you expected to happen**:

all tests pass without failing

**How to reproduce it (as minimally and precisely as possible)**:

run go get -u in a kubebuilder controller repo
Check versions, should see this in go.mod
sigs.k8s.io/controller-runtime v016.1
sigs.k8s.io/kueue v0.4.1

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): local test
- Kueue version (use `git describe --tags --dirty --always`): v0.4.1
- Cloud provider or hardware configuration: wsl linux system on windows
- OS (e.g: `cat /etc/os-release`): Ubuntu 20.04.3 LTS
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:
/bug

## Timeline

- 2023-09-15T17:20:07Z · @raviand labels: added `kind/bug`

### 2023-09-16T06:42:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1125#issuecomment-1722153979)

This is not a bug. That error is caused by the breaking change in the controller-runtime v0.16.0. 
So, if you use kueue as a library, you must use the controller-runtime v0.15.x.

https://github.com/kubernetes-sigs/controller-runtime/releases/tag/v0.16.0

However, we will upgrade the controller-runtime version to v0.16.x in a few days, as I mentioned in https://github.com/kubernetes-sigs/kueue/issues/1054#issuecomment-1719824069.

/close

- 2023-09-16T06:42:18Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1125#issuecomment-1722153985)
- 2023-09-16T06:42:18Z · @k8s-ci-robot closed this (completed)
