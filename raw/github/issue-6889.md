---
kind: issue
number: 6889
title: "[flaky e2e tests] due to: error: timed out waiting for the condition on deployments/kubeflow-trainer-controller-manager"
url: "https://github.com/kubernetes-sigs/kueue/issues/6889"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-17T11:37:06Z
updated: 2025-09-18T10:48:05Z
closed: 2025-09-18T10:01:46Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mbobrovskyi", "mimowo"]
mentioned: ["kaisoz", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6909]
reactions: 0
comments: 7
---

# Issue #6889: [flaky e2e tests] due to: error: timed out waiting for the condition on deployments/kubeflow-trainer-controller-manager

## Description

**What happened**:

failures on unreleated branches, eg https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6876/pull-kueue-test-e2e-main-1-33/1968272284959379456

**What you expected to happen**:
no failures
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:

```
secret/kubeflow-trainer-webhook-cert serverside-applied
service/kubeflow-trainer-controller-manager serverside-applied
deployment.apps/kubeflow-trainer-controller-manager serverside-applied
validatingwebhookconfiguration.admissionregistration.k8s.io/validator.trainer.kubeflow.org serverside-applied
error: timed out waiting for the condition on deployments/kubeflow-trainer-controller-manager
Switched to context "kind-kind".
Exporting logs for cluster "kind" to:
/logs/artifacts/run-test-e2e-singlecluster-1.33.4
No resources found in kueue-system namespace.
No resources found in default namespace.
Deleting cluster "kind" ...
Deleted nodes: ["kind-control-plane" "kind-worker" "kind-worker2"]
make: *** [Makefile-test.mk:135: run-test-e2e-singlecluster-1.33.4] Error 1
+ EXIT_VALUE=2
+ set +o xtrace
Cleaning up after docker in docker.
```

## Timeline

- 2025-09-17T11:37:07Z · @mimowo labels: added `kind/bug`

### 2025-09-17T11:37:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6889#issuecomment-3302584582)

/kind flake

- 2025-09-17T11:37:17Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-09-17T11:38:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6889#issuecomment-3302587545)

cc @kaisoz @mbobrovskyi this "error: timed out waiting for the condition on deployments/kubeflow-trainer-controller-manager" suggests some timeout when starting the controller. I'm wondering if bumping the timeout could help.

Also, we may need to revisit the resources on the infra, maybe we need to increase 10 to 12 CPU?

### 2025-09-17T11:40:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6889#issuecomment-3302593830)

This seems related to the recently merged https://github.com/kubernetes-sigs/kueue/pull/6597. 

It does not seem to fail very often, so probably no reason to revert, but it would be good to prioritize fixing, as it may be affecting all branches before the release

### 2025-09-17T11:42:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6889#issuecomment-3302601259)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6876/pull-kueue-test-e2e-multikueue-main/1968272285160706048

- 2025-09-17T11:42:48Z · @mimowo referenced in PR [#6876](https://github.com/kubernetes-sigs/kueue/pull/6876)
- 2025-09-17T11:48:26Z · @mimowo changed the title from "[flaky e2e tests]"

### 2025-09-17T12:21:47Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6889#issuecomment-3302736297)

/assign

I have a hunch, let me have a look

- 2025-09-17T12:21:49Z · @k8s-ci-robot assigned @kaisoz

### 2025-09-17T13:31:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6889#issuecomment-3303031568)

Is this related to [https://github.com/kubernetes-sigs/kueue/issues/6879?](https://github.com/kubernetes-sigs/kueue/issues/6879?%E2%80%9D)

- 2025-09-18T07:14:22Z · @mbobrovskyi referenced in PR [#6885](https://github.com/kubernetes-sigs/kueue/pull/6885)
- 2025-09-18T09:34:14Z · @kaisoz referenced in PR [#6909](https://github.com/kubernetes-sigs/kueue/pull/6909)
- 2025-09-18T10:01:46Z · @k8s-ci-robot closed this (completed)
- 2025-09-18T10:47:22Z · @mimowo referenced in issue [#6879](https://github.com/kubernetes-sigs/kueue/issues/6879)

### 2025-09-18T10:48:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6889#issuecomment-3306775993)

> Is this related to [https://github.com/kubernetes-sigs/kueue/issues/6879?](https://github.com/kubernetes-sigs/kueue/issues/6879?%E2%80%9D)

I think these were duplicates, closed the other too after https://github.com/kubernetes-sigs/kueue/pull/6909
