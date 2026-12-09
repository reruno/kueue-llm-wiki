---
kind: issue
number: 8362
title: "KueuePopulator lock for helm charts complicates the release steps"
url: "https://github.com/kubernetes-sigs/kueue/issues/8362"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-19T10:53:48Z
updated: 2025-12-19T14:20:41Z
closed: 2025-12-19T14:20:41Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["j-skiba", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8369]
reactions: 0
comments: 1
---

# Issue #8362: KueuePopulator lock for helm charts complicates the release steps

## Description

**What happened**:

When following the release script I hit this issue:

```
❯ make artifacts IMAGE_REGISTRY=registry.k8s.io/kueue GIT_TAG=$VERSION
if [ -d artifacts ]; then rm -rf artifacts; fi
DEST_CHART_DIR="artifacts" \
HELM="/usr/local/google/home/michalwozniak/go/src/sigs.k8s.io/kueue/bin/helm" YQ="/usr/local/google/home/michalwozniak/go/src/sigs.k8s.io/kueue/bin/yq" GIT_TAG="v0.15.2" IMAGE_REGISTRY="registry.k8s.io/kueue" \
HELM_CHART_PUSH= \
./hack/helm-chart-package.sh
Successfully packaged chart and saved it to: artifacts/kueue-0.15.2.tgz
Error: the lock file (Chart.lock) is out of sync with the dependencies file (Chart.yaml). Please update the dependencies
make: *** [Makefile:317: helm-chart-package] Error 1

```
and I need to manually remove the Chart.lock file

**What you expected to happen**:

No need to manually remove it

**How to reproduce it (as minimally and precisely as possible)**:

Follow the release steps.

## Timeline

- 2025-12-19T10:53:49Z · @mimowo labels: added `kind/bug`

### 2025-12-19T10:54:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8362#issuecomment-3674594474)

/priority important-soon
cc @mbobrovskyi @j-skiba

- 2025-12-19T10:54:05Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2025-12-19T13:24:22Z · @mbobrovskyi referenced in PR [#8369](https://github.com/kubernetes-sigs/kueue/pull/8369)
- 2025-12-19T14:20:42Z · @k8s-ci-robot closed this (completed)
