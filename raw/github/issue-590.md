---
kind: issue
number: 590
title: "Kueue deletes workloads for jobs with limits, but no requests"
url: "https://github.com/kubernetes-sigs/kueue/issues/590"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-02-21T14:47:14Z
updated: 2023-03-17T21:27:18Z
closed: 2023-03-17T21:27:18Z
labels: ["kind/bug"]
milestone: null
assignees: ["kerthcet"]
participants: ["alculquicondor", "kerthcet", "mimowo"]
mentioned: ["kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: [600]
reactions: 0
comments: 3
---

# Issue #590: Kueue deletes workloads for jobs with limits, but no requests

## Description

**What happened**:

Kueue creates and deletes in a loop (the cycle is <1s) a workload for a job with limits, but without requests.

**What you expected to happen**:

Kueue does not delete the workloads and allows the jobs to complete.

**How to reproduce it (as minimally and precisely as possible)**:

0. Setup Kueue with the `main` local queue
1. Create a job from the yaml
```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: job-longrun-only-limits
  annotations:
    kueue.x-k8s.io/queue-name: main
spec:
  suspend: true
  template:
    spec:
      restartPolicy: Never
      containers:
      - name: job-longrun
        image: centos:7
        resources:
          limits:
            cpu: 100m
            memory: "200Mi"
        command: ["bash"]
        args: ["-c", 'sleep 120 && echo "Hello world"']
        imagePullPolicy: IfNotPresent
  backoffLimit: 0
```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): master (before 1.27)
- Kueue version (use `git describe --tags --dirty --always`): master (before 0.3.0)
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-02-21T14:47:14Z · @mimowo labels: added `kind/bug`

### 2023-02-21T16:42:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/590#issuecomment-1438789519)

This was introduced in https://github.com/kubernetes-sigs/kueue/pull/317.

We need to fix by changing the logic that matches a Workload and a Job. This logic should be included in the job integration library, maybe at the podtemplate level. cc @kerthcet 

We should also have an integration test.

### 2023-02-27T02:50:50Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/590#issuecomment-1445606472)

/assign
Let me fix this at first.

- 2023-02-27T02:50:52Z · @k8s-ci-robot assigned @kerthcet
- 2023-02-27T10:42:47Z · @kerthcet referenced in PR [#597](https://github.com/kubernetes-sigs/kueue/pull/597)

### 2023-02-27T10:43:09Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/590#issuecomment-1446095192)

I'd like to default the container again then process deepEqual. See https://github.com/kubernetes-sigs/kueue/pull/597

- 2023-02-28T15:28:55Z · @trasc referenced in issue [#541](https://github.com/kubernetes-sigs/kueue/issues/541)
- 2023-03-01T13:44:32Z · @trasc referenced in PR [#600](https://github.com/kubernetes-sigs/kueue/pull/600)
- 2023-03-17T21:27:18Z · @k8s-ci-robot closed this (completed)
