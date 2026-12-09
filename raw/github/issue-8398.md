---
kind: issue
number: 8398
title: "Flaky Test: Failed to build images at main branch"
url: "https://github.com/kubernetes-sigs/kueue/issues/8398"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-12-23T17:12:05Z
updated: 2025-12-24T02:44:32Z
closed: 2025-12-24T02:44:32Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8401]
reactions: 0
comments: 2
---

# Issue #8398: Flaky Test: Failed to build images at main branch

## Description

**What happened**:
Building images at the main branch is always failing after we merge https://github.com/kubernetes-sigs/kueue/pull/8369

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/post-kueue-push-images/2002021275274317824

```shell
go: downloading google.golang.org/genproto/googleapis/rpc v0.0.0-20250303144028-a0af3efb3deb
DEST_CHART_DIR= \
HELM="/workspace/bin/helm" YQ="/workspace/bin/yq" GIT_TAG="v0.16.0-devel-151-g4722f21b" IMAGE_REGISTRY="us-central1-docker.pkg.dev/k8s-staging-images/kueue" \
HELM_CHART_PUSH=true \
./hack/helm-chart-package.sh
rm: can't remove 'cmd/experimental/kueue-populator/charts/kueue-populator/charts': No such file or directory
make: *** [Makefile:319: helm-chart-package] Error 1
ERROR
ERROR: build step 0 "gcr.io/k8s-staging-test-infra/gcb-docker-gcloud:v20250513-9264efb079" failed: step exited with non-zero status: 2
--------------------------------------------------------------------------------
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:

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

- 2025-12-23T17:12:06Z · @tenzen-y labels: added `kind/bug`

### 2025-12-23T17:13:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8398#issuecomment-3687382860)

cc @mbobrovskyi

### 2025-12-23T17:13:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8398#issuecomment-3687384991)

/kind flake

- 2025-12-23T17:13:41Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-12-24T01:45:06Z · @mbobrovskyi referenced in PR [#8401](https://github.com/kubernetes-sigs/kueue/pull/8401)
- 2025-12-24T02:44:32Z · @k8s-ci-robot closed this (completed)
