---
kind: issue
number: 9006
title: "periodic-kueue-test-e2e-k8s-main-was  is failing"
url: "https://github.com/kubernetes-sigs/kueue/issues/9006"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-05T14:41:20Z
updated: 2026-02-06T10:32:34Z
closed: 2026-02-06T10:32:34Z
labels: ["kind/bug", "kind/failing-test"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [36398]
reactions: 0
comments: 3
---

# Issue #9006: periodic-kueue-test-e2e-k8s-main-was  is failing

## Description

**What happened**:
periodic-kueue-test-e2e-k8s-main-was is failing 
**What you expected to happen**:
not failing 
**How to reproduce it (as minimally and precisely as possible)**:
https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-e2e-k8s-main-was
**Anything else we need to know?**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-k8s-main-was/2019369300455854080

```
Loading image 'us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.17.0-devel-71-g7210ffd8e' to cluster 'kind'
  Loading image to node: kind-worker
Error response from daemon: reference does not exist
ctr: unrecognized image format
Failed to load image 'us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.17.0-devel-71-g7210ffd8e' to node 'kind-worker'
Switched to context "kind-kind".
Exporting logs for cluster "kind" to:
/logs/artifacts/run-test-e2e-k8s-main-was
No resources found in kueue-system namespace.
No resources found in default namespace.
Switched to context "kind-kind".
Deleting cluster "kind" ...
Deleted nodes: ["kind-worker" "kind-worker2" "kind-control-plane"]
make: *** [Makefile-test.mk:307: run-test-e2e-k8s-main-was] Error 1
+ EXIT_VALUE=2
+ set +o xtrace
```

## Timeline

- 2026-02-05T14:41:22Z · @mimowo labels: added `kind/bug`

### 2026-02-05T14:41:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9006#issuecomment-3854114714)

/kind failing-test

- 2026-02-05T14:41:32Z · @k8s-ci-robot labels: added `kind/failing-test`

### 2026-02-05T14:42:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9006#issuecomment-3854120765)

cc @IrvingMg ptal

### 2026-02-05T15:31:54Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9006#issuecomment-3854409782)

/assign

- 2026-02-05T15:31:56Z · @k8s-ci-robot assigned @IrvingMg
- 2026-02-06T09:57:15Z · @IrvingMg referenced in kubernetes/test-infra PR [#36398](https://github.com/kubernetes/test-infra/pull/36398)
- 2026-02-06T10:32:35Z · @k8s-ci-robot closed this (completed)
