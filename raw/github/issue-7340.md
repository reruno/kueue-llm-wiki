---
kind: issue
number: 7340
title: "Make sure all e2e tests use valid images"
url: "https://github.com/kubernetes-sigs/kueue/issues/7340"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-22T07:53:52Z
updated: 2025-11-06T22:52:53Z
closed: 2025-11-06T22:52:53Z
labels: ["kind/bug"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "mykysha"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7551]
reactions: 0
comments: 2
---

# Issue #7340: Make sure all e2e tests use valid images

## Description

**What happened**:

Some e2e tests, eg metrics_test.go test/e2e/singlecluster/metrics_test.go are using images which cannot be pull. All such occurences should be replaced with the valid Agnhost image.

**What you expected to happen**:

No such lines in the logs: 
```
Oct 21 20:10:48 kind-worker kubelet[221]: E1021 20:10:48.335028     221 log.go:32] "PullImage from image service failed" err="rpc error: code = Unknown desc = failed to pull and unpack image \"docker.io/library/pause:latest\": failed to resolve reference \"docker.io/library/pause:latest\": pull access denied, repository does not exist or may require authorization: server message: insufficient_scope: authorization failed" image="pause:latest"
Oct 21 20:10:48 kind-worker kubelet[221]: E1021 20:10:48.335118     221 kuberuntime_image.go:43] "Failed to pull image" err="failed to pull and unpack image \"docker.io/library/pause:latest\": failed to resolve reference \"docker.io/library/pause:latest\": pull access denied, repository does not exist or may require authorization: server message: insufficient_scope: authorization failed" image="pause:latest"

```

**How to reproduce it (as minimally and precisely as possible)**:

CI: https://storage.googleapis.com/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-main-1-34/1980723728153055232/artifacts/run-test-e2e-singlecluster-1.34.0/kind-worker/kubelet.log

## Timeline

- 2025-10-22T07:53:53Z · @mimowo labels: added `kind/bug`

### 2025-10-22T07:54:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7340#issuecomment-3430906698)

cc @mykysha @mbobrovskyi

### 2025-11-05T13:51:45Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7340#issuecomment-3491334407)

/assign

- 2025-11-05T13:51:47Z · @k8s-ci-robot assigned @mszadkow
- 2025-11-06T08:58:30Z · @mszadkow referenced in PR [#7551](https://github.com/kubernetes-sigs/kueue/pull/7551)
- 2025-11-06T22:52:53Z · @k8s-ci-robot closed this (completed)
