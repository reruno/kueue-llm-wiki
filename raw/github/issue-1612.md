---
kind: issue
number: 1612
title: "The cloudbuild doesn't include the git version and commit"
url: "https://github.com/kubernetes-sigs/kueue/issues/1612"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-01-18T20:42:34Z
updated: 2024-02-07T21:21:54Z
closed: 2024-02-07T20:32:19Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 5
---

# Issue #1612: The cloudbuild doesn't include the git version and commit

## Description

**What happened**:

From the cloudbuild logs:
```
#16 [linux/amd64 builder 7/7] RUN make build GO_BUILD_ENV='CGO_ENABLED=0 GOOS=linux GOARCH=${TARGETARCH}'
#16 0.159 fatal: not a git repository (or any of the parent directories): .git
#16 0.169 fatal: not a git repository (or any of the parent directories): .git
#16 0.170 CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -ldflags="-X 'sigs.k8s.io/kueue/pkg/version.GitVersion=' -X 'sigs.k8s.io/kueue/pkg/version.GitCommit='" -o bin/manager cmd/kueue/main.go
#16 ...
```

Whereas when building locally, the information is properly passed:

```
 => [linux/amd64->arm64 builder 7/7] RUN make build GO_BUILD_ENV='CGO_ENABLED=${CGO_ENABLED} GOOS=linux GOARCH=${TARGETARCH}'                                                                                                                                                                     9.1s
 => => # CGO_ENABLED=0 GOOS=linux GOARCH=arm64 go build -ldflags="-X 'sigs.k8s.io/kueue/pkg/version.GitVersion=v0.6.0-devel-184-g155d225' -X 'sigs.k8s.io/kueue/pkg/version.GitCommit=155d22540caf241ff45dda36a5591e50d98b4f2f'" -o bin/manager cmd/kueue/main.g
```

**What you expected to happen**:

The cloudbuild to include the git information

**How to reproduce it (as minimally and precisely as possible)**:

https://storage.googleapis.com/kubernetes-jenkins/logs/post-kueue-push-images/1748070353755705344/artifacts/build.log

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

- 2024-01-18T20:42:34Z · @alculquicondor labels: added `kind/bug`

### 2024-02-07T09:35:11Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1612#issuecomment-1931640389)

I see two ways to try and fix this:

1. add  `--with-git-dir` in the args lit of https://github.com/kubernetes/test-infra/blob/master/config/jobs/image-pushing/k8s-staging-kueue.yaml.
2.  try to push the git info as Dokerfile args

1 is the easiest, the only downsize being that the content of the source tar will be aprox. 2x larger. If you are OK with this unhold kubernetes/test-infra#31870

- 2024-02-07T11:52:53Z · @trasc referenced in kubernetes/test-infra PR [#31870](https://github.com/kubernetes/test-infra/pull/31870)

### 2024-02-07T16:45:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1612#issuecomment-1932457409)

> 1 is the easiest, the only downsize being that the content of the source tar will be aprox. 2x larger.

That should be fine... The tar is not part of the final image.

### 2024-02-07T20:32:14Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1612#issuecomment-1932818324)

/close
Solved by https://github.com/kubernetes/test-infra/pull/31870

https://storage.googleapis.com/kubernetes-jenkins/logs/post-kueue-push-images/1755324624721154048/artifacts/build.log

```
Step #0: 
Step #0: #16 [linux/amd64->arm64 builder 7/7] RUN make build GO_BUILD_ENV='CGO_ENABLED=${CGO_ENABLED} GOOS=linux GOARCH=${TARGETARCH}'
Step #0: #16 0.251 CGO_ENABLED=0 GOOS=linux GOARCH=arm64 go build -ldflags="-X 'sigs.k8s.io/kueue/pkg/version.GitVersion=v0.6.0-rc.1-38-g90fa327' -X 'sigs.k8s.io/kueue/pkg/version.GitCommit=90fa327609f86cd8e1b875e6307db28c51a22dd5'" -o bin/manager cmd/kueue/main.go
Step #0: #16 ...
Step #0: 
Step #0: #17 [linux/amd64 builder 7/7] RUN make build GO_BUILD_ENV='CGO_ENABLED=${CGO_ENABLED} GOOS=linux GOARCH=${TARGETARCH}'
Step #0: #0 0.253 CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -ldflags="-X 'sigs.k8s.io/kueue/pkg/version.GitVersion=v0.6.0-rc.1-38-g90fa327' -X 'sigs.k8s.io/kueue/pkg/version.GitCommit=90fa327609f86cd8e1b875e6307db28c51a22dd5'" -o bin/manager cmd/kueue/main.go
Step #0: #17 ...
Step #0: 
```

- 2024-02-07T20:32:19Z · @k8s-ci-robot closed this (completed)
- 2024-02-07T20:32:20Z · @k8s-ci-robot (bot): @trasc: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1612#issuecomment-1932818441)

### 2024-02-07T21:21:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1612#issuecomment-1932955197)

```sh
$ docker run --rm gcr.io/k8s-staging-kueue/kueue:v0.6.0-rc.2                                                     
{"level":"info","ts":"2024-02-07T21:21:17.325515508Z","logger":"setup","caller":"kueue/main.go:122","msg":"Initializing","gitVersion":"v0.6.0-rc.2","gitCommit":"90fa327609f86cd8e1b875e6307db28c51a22dd5"}
```

😄
