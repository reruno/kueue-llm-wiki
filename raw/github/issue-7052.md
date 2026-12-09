---
kind: issue
number: 7052
title: "[flaky test] TrainJob controller interacting with scheduler Should schedule TrainJobs as they fit in their ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/7052"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-29T13:22:12Z
updated: 2025-09-29T14:46:21Z
closed: 2025-09-29T14:46:21Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: ["kaisoz", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7055]
reactions: 0
comments: 2
---

# Issue #7052: [flaky test] TrainJob controller interacting with scheduler Should schedule TrainJobs as they fit in their ClusterQueue

## Description

**What happened**:

failure on unreleated PR: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7051/pull-kueue-test-integration-baseline-main/1972648316483145728

**What you expected to happen**:
no failures
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
TrainJob Controller Suite: [It] TrainJob controller interacting with scheduler Should schedule TrainJobs as they fit in their ClusterQueue expand_less	0s
{Expected success, but got an error:
    <*errors.StatusError | 0xc00033ac80>: 
    clustertrainingruntimes.trainer.kubeflow.org "test" already exists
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
            Message: "clustertrainingruntimes.trainer.kubeflow.org \"test\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "test",
                Group: "trainer.kubeflow.org",
                Kind: "clustertrainingruntimes",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc00033ac80>: 
    clustertrainingruntimes.trainer.kubeflow.org "test" already exists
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
            Message: "clustertrainingruntimes.trainer.kubeflow.org \"test\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "test",
                Group: "trainer.kubeflow.org",
                Kind: "clustertrainingruntimes",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobs/trainjob/trainjob_controller_test.go:422 @ 09/29/25 13:15:13.077
}
[open stderropen_in_new](https://prow.k8s.io/spyglass/lens/junit/iframe?req=%7B%22artifacts%22%3A%5B%22artifacts%2Fjunit.xml%22%5D%2C%22index%22%3A2%2C%22src%22%3A%22gs%2Fkubernetes-ci-logs%2Fpr-logs%2Fpull%2Fkubernetes-sigs_kueue%2F7051%2Fpull-kueue-test-integration-baseline-main%2F1972648316483145728%22%7D&topURL=https%3A//prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7051/pull-kueue-test-integration-baseline-main/1972648316483145728&lensIndex=2#)
```

## Timeline

- 2025-09-29T13:22:14Z · @mimowo labels: added `kind/bug`

### 2025-09-29T13:22:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7052#issuecomment-3346927225)

cc @kaisoz @mbobrovskyi ptal, looks like possibly some missing cleanup in the AfterEach?
/kind flake

- 2025-09-29T13:22:44Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-09-29T13:24:08Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7052#issuecomment-3346933480)

/assign

- 2025-09-29T13:24:11Z · @k8s-ci-robot assigned @kaisoz
- 2025-09-29T14:18:51Z · @kaisoz referenced in PR [#7055](https://github.com/kubernetes-sigs/kueue/pull/7055)
- 2025-09-29T14:46:22Z · @k8s-ci-robot closed this (completed)
