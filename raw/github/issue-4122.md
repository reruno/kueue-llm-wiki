---
kind: issue
number: 4122
title: "TAS: topology request validation doesn't work for JobSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/4122"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-03T08:20:44Z
updated: 2025-02-03T12:18:59Z
closed: 2025-02-03T12:18:58Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4130]
reactions: 0
comments: 2
---

# Issue #4122: TAS: topology request validation doesn't work for JobSet

## Description

**What happened**:

The topology request validation of the TAS annotations for JobSet does not work, because it is applied at the level of the JobTemplate rather than PodTemplate.

The code reading the TAS annotations is using PodTemplate: https://github.com/kubernetes-sigs/kueue/blob/418091a13236a731b66fab76e2fe79a8635fb44c/pkg/controller/jobs/jobset/jobset_controller.go#L127C94-L129

(note `replicatedJob.Template.Spec.Template.ObjectMeta`).

The code validation the TAS annotations is using JobTemplate: 
https://github.com/kubernetes-sigs/kueue/blob/418091a13236a731b66fab76e2fe79a8635fb44c/pkg/controller/jobs/jobset/jobset_webhook.go#L125

(note `ReplicatedJobs[i].Template.ObjectMeta`)

**What you expected to happen**:

The validation code should be applied at the PodTemplate level.

**How to reproduce it (as minimally and precisely as possible)**:

Create the following JobSet with configuration which should be prohibited:

```yaml
apiVersion: jobset.x-k8s.io/v1alpha2
kind: JobSet
metadata:
  name: example
  labels:
    kueue.x-k8s.io/queue-name: tas-user-queue
spec:
  suspend: true
  successPolicy:
    operator: All
    targetReplicatedJobs:
    - workers
  replicatedJobs:
  - name: leader
    replicas: 1
    template:
      spec:
        completions: 1
        parallelism: 1
        template:
          metadata:
            annotations:
              kueue.x-k8s.io/podset-required-topology: "kubernetes.io/hostname"
              kueue.x-k8s.io/podset-preferred-topology: "kubernetes.io/hostname"
          spec:
            containers:
            - name: leader
              image: bash:latest
              command: ["bash", "-xc", "sleep 10000"]
              resources:
                limits:
                  cpu: 1
```

## Timeline

- 2025-02-03T08:20:44Z · @mimowo labels: added `kind/bug`

### 2025-02-03T08:20:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4122#issuecomment-2630256912)

cc @mbobrovskyi

### 2025-02-03T10:07:46Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4122#issuecomment-2630496036)

/assign

- 2025-02-03T10:07:49Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-02-03T10:59:38Z · @mbobrovskyi referenced in PR [#4130](https://github.com/kubernetes-sigs/kueue/pull/4130)
- 2025-02-03T12:18:59Z · @k8s-ci-robot closed this (completed)
