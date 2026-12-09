---
kind: issue
number: 7841
title: "Make verify fails if invoked twice locally due to kal-linter"
url: "https://github.com/kubernetes-sigs/kueue/issues/7841"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-24T10:40:38Z
updated: 2025-12-19T09:58:15Z
closed: 2025-12-19T09:58:14Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #7841: Make verify fails if invoked twice locally due to kal-linter

## Description

**What happened**:

`make verify` fails on 
```
❯ make verify
go mod tidy
git --no-pager diff --exit-code go.mod go.sum
find . -path ./site -prune -false -o -name go.mod -exec dirname {} \; | xargs -I {} sh -c 'cd "{}" && /xyz/go/src/sigs.k8s.io/kueue/bin/golangci-lint run  --timeout 15m0s --config "/xyz/go/src/sigs.k8s.io/kueue/.golangci.yaml"'
0 issues.
0 issues.
0 issues.
0 issues.
cd hack/kal-linter; /xyz/go/src/sigs.k8s.io/kueue/bin/golangci-lint custom; mv bin/golangci-lint-kube-api-linter /xyz/go/src/sigs.k8s.io/kueue/bin
Error: build process: clone golangci-lint: git clone --branch v2.4.0 --single-branch --depth 1 -c advice.detachedHead=false -q https://github.com/golangci/golangci-lint.git: exit status 128
The command is terminated due to an error: build process: clone golangci-lint: git clone --branch v2.4.0 --single-branch --depth 1 -c advice.detachedHead=false -q https://github.com/golangci/golangci-lint.git: exit status 128
make: *** [Makefile-deps.mk:77: golangci-lint-kal] Error 3
```

**What you expected to happen**:

It does not fail on the folder pre-existing. Either remove it each time, or just ignore if pre-existing.

**How to reproduce it (as minimally and precisely as possible)**:

Run `make verify` twice locally

## Timeline

- 2025-11-24T10:40:39Z · @mimowo labels: added `kind/bug`

### 2025-11-24T10:40:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7841#issuecomment-3570067051)

cc @kannon92

### 2025-11-24T20:07:07Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7841#issuecomment-3572520345)

/assign

- 2025-11-24T20:07:09Z · @k8s-ci-robot assigned @kannon92

### 2025-11-24T20:13:39Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7841#issuecomment-3572547071)

/unassign

I can't reproduce this.

I ran `make verify` twice and I got no error.

- 2025-11-24T20:13:41Z · @k8s-ci-robot unassigned @kannon92

### 2025-11-24T20:14:19Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7841#issuecomment-3572549324)

Your path seems odd.

```
/xyz/go/src/sigs.k8s.io/kueue/bin/golangci-lint
```

### 2025-11-25T10:30:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7841#issuecomment-3574933091)

Yeah, I just put /xyz instead my full path on the machine, other than that it looks normal, right?

- 2025-11-25T11:22:50Z · @jan--f referenced in prometheus-operator/prometheus-operator issue [#8117](https://github.com/prometheus-operator/prometheus-operator/issues/8117)

### 2025-12-19T09:58:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7841#issuecomment-3674371714)

/close
To avoid distactions, maybe this is just my env. I will investigate locally and report again maybe later

- 2025-12-19T09:58:14Z · @k8s-ci-robot closed this (completed)
- 2025-12-19T09:58:15Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7841#issuecomment-3674372201)
