---
kind: issue
number: 5202
title: "[release-0.10] Flaky E2E Test: TopologyAwareScheduling for JobSet when Creating a JobSet Should place pods based on the ranks-ordering"
url: "https://github.com/kubernetes-sigs/kueue/issues/5202"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-05-08T10:41:20Z
updated: 2025-08-06T11:31:03Z
closed: 2025-08-06T11:31:02Z
labels: ["kind/bug", "lifecycle/stale", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #5202: [release-0.10] Flaky E2E Test: TopologyAwareScheduling for JobSet when Creating a JobSet Should place pods based on the ranks-ordering

## Description

/kind flake

**What happened**:

End To End TAS Suite: kindest/node:v1.32.3: [It] TopologyAwareScheduling for JobSet when Creating a JobSet Should place pods based on the ranks-ordering

```
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/tas/jobset_test.go:135 with:
Expected
    <[]v1.Pod | len:4, cap:4>: [
        {
            TypeMeta: {Kind: "", APIVersion: ""},
            ObjectMeta: {
                Name: "ranks-jobset-replicated-job-1-0-1-qx9t6",
                GenerateName: "ranks-jobset-replicated-job-1-0-1-",
                Namespace: "e2e-tas-jobset-cllmk",
                SelfLink: "",
                UID: "a41ca18a-1005-4ffc-a636-7d98e31bacc0",
                ResourceVersion: "2715",
                Generation: 0,
                CreationTimestamp: {
                    Time: 2025-05-08T09:56:51Z,
                },
                DeletionTimestamp: nil,
                DeletionGracePeriodSeconds: nil,
                Labels: {
                    "jobset.sigs.k8s.io/replicatedjob-name": "replicated-job-1",
                    "batch.kubernetes.io/controller-uid": "8a6d2126-e95b-4b71-8c7e-d31028581536",
                    "jobset.sigs.k8s.io/job-global-index": "0",
                    "jobset.sigs.k8s.io/replicatedjob-replicas": "3",
                    "kueue.x-k8s.io/tas": "true",
                    "batch.kubernetes.io/job-name": "ranks-jobset-replicated-job-1-0",
                    "kueue.x-k8s.io/podset": "replicated-job-1",
                    "controller-uid": "8a6d2126-e95b-4b71-8c7e-d31028581536",
                    "jobset.sigs.k8s.io/job-index": "0",
                    "jobset.sigs.k8s.io/jobset-name": "ranks-jobset",
                    "jobset.sigs.k8s.io/restart-attempt": "0",
                    "batch.kubernetes.io/job-completion-index": "1",
                    "job-name": "ranks-jobset-replicated-job-1-0",
                    "jobset.sigs.k8s.io/global-replicas": "3",
                    "jobset.sigs.k8s.io/job-key": "1c87ef58126b6c7bd3178fbab379374a34d37ec4",
                },
                Annotations: {
                    "jobset.sigs.k8s.io/replicatedjob-name": "replicated-job-1",
                    "kueue.x-k8s.io/workload": "jobset-ranks-jobset-b8ed4",
                    "batch.kubernetes.io/job-completion-index": "1",
                    "jobset.sigs.k8s.io/job-global-index": "0",
                    "jobset.sigs.k8s.io/job-index": "0",
                    "jobset.sigs.k8s.io/job-key": "1c87ef58126b6c7bd3178fbab379374a34d37ec4",
                    "jobset.sigs.k8s.io/jobset-name": "ranks-jobset",
                    "jobset.sigs.k8s.io/replicatedjob-replicas": "3",
                    "jobset.sigs.k8s.io/restart-attempt": "0",
                    "kueue.x-k8s.io/podset-preferred-topology": "cloud.provider.com/topology-block",
                    "jobset.sigs.k8s.io/global-replicas": "3",
                },
                OwnerReferences: [
                    {
                        APIVersion: "batch/v1",
                        Kind: "Job",
                        Name: "ranks-jobset-replicated-job-1-0",
                        UID: "8a6d2126-e95b-4b71-8c7e-d31028581536",
                        Controller: true,
                        BlockOwnerDeletion: true,
                    },
                ],
                Finalizers: [
                    "batch.kubernetes.io/job-tracking",
                ],
                ManagedFields: [
                    {
                        Manager: "kube-controller-manager",
                        Operation: "Update",
                        APIVersion: "v1",
                        Time: {
                            Time: 2025-05-08T09:56:51Z,
                        },
                        FieldsType: "FieldsV1",
                        FieldsV1: {
                            Raw: "{\"f:metadata\":{\"f:annotations\":{\".\":{},\"f:batch.kubernetes.io/job-completion-index\":{},\"f:jobset.sigs.k8s.io/global-replicas\":{},\"f:jobset.sigs.k8s.io/job-global-index\":{},\"f:jobset.sigs.k8s.io/job-index\":{},\"f:jobset.sigs.k8s.io/job-key\":{},\"f:jobset.sigs.k8s.io/jobset-name\":{},\"f:jobset.sigs.k8s.io/replicatedjob-name\":{},\"f:jobset.sigs.k8s.io/replicatedjob-replicas\":{},\"f:jobset.sigs.k8s.io/restart-attempt\":{},\"f...

Gomega truncated this representation as it exceeds 'format.MaxLength'.
Consider having the object provide a custom 'GomegaStringer' representation
or adjust the parameters in Gomega's 'format' package.

Learn more here: https://onsi.github.io/gomega/#adjusting-output

to have length 6 failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/tas/jobset_test.go:135 with:
Expected
    <[]v1.Pod | len:4, cap:4>: [
        {
            TypeMeta: {Kind: "", APIVersion: ""},
            ObjectMeta: {
                Name: "ranks-jobset-replicated-job-1-0-1-qx9t6",
                GenerateName: "ranks-jobset-replicated-job-1-0-1-",
                Namespace: "e2e-tas-jobset-cllmk",
                SelfLink: "",
                UID: "a41ca18a-1005-4ffc-a636-7d98e31bacc0",
                ResourceVersion: "2715",
                Generation: 0,
                CreationTimestamp: {
                    Time: 2025-05-08T09:56:51Z,
                },
                DeletionTimestamp: nil,
                DeletionGracePeriodSeconds: nil,
                Labels: {
                    "jobset.sigs.k8s.io/replicatedjob-name": "replicated-job-1",
                    "batch.kubernetes.io/controller-uid": "8a6d2126-e95b-4b71-8c7e-d31028581536",
                    "jobset.sigs.k8s.io/job-global-index": "0",
                    "jobset.sigs.k8s.io/replicatedjob-replicas": "3",
                    "kueue.x-k8s.io/tas": "true",
                    "batch.kubernetes.io/job-name": "ranks-jobset-replicated-job-1-0",
                    "kueue.x-k8s.io/podset": "replicated-job-1",
                    "controller-uid": "8a6d2126-e95b-4b71-8c7e-d31028581536",
                    "jobset.sigs.k8s.io/job-index": "0",
                    "jobset.sigs.k8s.io/jobset-name": "ranks-jobset",
                    "jobset.sigs.k8s.io/restart-attempt": "0",
                    "batch.kubernetes.io/job-completion-index": "1",
                    "job-name": "ranks-jobset-replicated-job-1-0",
                    "jobset.sigs.k8s.io/global-replicas": "3",
                    "jobset.sigs.k8s.io/job-key": "1c87ef58126b6c7bd3178fbab379374a34d37ec4",
                },
                Annotations: {
                    "jobset.sigs.k8s.io/replicatedjob-name": "replicated-job-1",
                    "kueue.x-k8s.io/workload": "jobset-ranks-jobset-b8ed4",
                    "batch.kubernetes.io/job-completion-index": "1",
                    "jobset.sigs.k8s.io/job-global-index": "0",
                    "jobset.sigs.k8s.io/job-index": "0",
                    "jobset.sigs.k8s.io/job-key": "1c87ef58126b6c7bd3178fbab379374a34d37ec4",
                    "jobset.sigs.k8s.io/jobset-name": "ranks-jobset",
                    "jobset.sigs.k8s.io/replicatedjob-replicas": "3",
                    "jobset.sigs.k8s.io/restart-attempt": "0",
                    "kueue.x-k8s.io/podset-preferred-topology": "cloud.provider.com/topology-block",
                    "jobset.sigs.k8s.io/global-replicas": "3",
                },
                OwnerReferences: [
                    {
                        APIVersion: "batch/v1",
                        Kind: "Job",
                        Name: "ranks-jobset-replicated-job-1-0",
                        UID: "8a6d2126-e95b-4b71-8c7e-d31028581536",
                        Controller: true,
                        BlockOwnerDeletion: true,
                    },
                ],
                Finalizers: [
                    "batch.kubernetes.io/job-tracking",
                ],
                ManagedFields: [
                    {
                        Manager: "kube-controller-manager",
                        Operation: "Update",
                        APIVersion: "v1",
                        Time: {
                            Time: 2025-05-08T09:56:51Z,
                        },
                        FieldsType: "FieldsV1",
                        FieldsV1: {
                            Raw: "{\"f:metadata\":{\"f:annotations\":{\".\":{},\"f:batch.kubernetes.io/job-completion-index\":{},\"f:jobset.sigs.k8s.io/global-replicas\":{},\"f:jobset.sigs.k8s.io/job-global-index\":{},\"f:jobset.sigs.k8s.io/job-index\":{},\"f:jobset.sigs.k8s.io/job-key\":{},\"f:jobset.sigs.k8s.io/jobset-name\":{},\"f:jobset.sigs.k8s.io/replicatedjob-name\":{},\"f:jobset.sigs.k8s.io/replicatedjob-replicas\":{},\"f:jobset.sigs.k8s.io/restart-attempt\":{},\"f...

Gomega truncated this representation as it exceeds 'format.MaxLength'.
Consider having the object provide a custom 'GomegaStringer' representation
or adjust the parameters in Gomega's 'format' package.

Learn more here: https://onsi.github.io/gomega/#adjusting-output

to have length 6
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/tas/jobset_test.go:136 @ 05/08/25 09:57:36.384
}
```

**What you expected to happen**:

No errors

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5200/pull-kueue-test-e2e-tas-release-0-10/1920414770276601856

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

- 2025-05-08T10:41:21Z · @mbobrovskyi labels: added `kind/bug`
- 2025-05-08T10:41:23Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-05-08T10:41:41Z · @mbobrovskyi referenced in PR [#5200](https://github.com/kubernetes-sigs/kueue/pull/5200)
- 2025-05-08T10:48:15Z · @mbobrovskyi changed the title from "[release-0.11] Flaky E2E Test: TopologyAwareScheduling for JobSet when Creating a JobSet Should place pods based on the ranks-ordering"
- 2025-08-06T11:20:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5202#issuecomment-3159748491)
- 2025-08-06T11:20:40Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-06T11:30:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5202#issuecomment-3159780238)

/close
0.10 is no longer supported version. I suspect this flake is already fixed by numerous changes since then, but if not we can reopen the issue if it occurs on a newer version.

- 2025-08-06T11:31:02Z · @k8s-ci-robot closed this (completed)
- 2025-08-06T11:31:03Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5202#issuecomment-3159780481)
