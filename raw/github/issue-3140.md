---
kind: issue
number: 3140
title: "[PartialAdmission] Job remains suspended when admitted using partial-admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/3140"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-26T09:04:15Z
updated: 2024-09-30T08:12:04Z
closed: 2024-09-30T08:12:04Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo", "trasc"]
participants: ["mimowo", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3152]
reactions: 0
comments: 2
---

# Issue #3140: [PartialAdmission] Job remains suspended when admitted using partial-admission

## Description

**What happened**:

If the min-parallelism equals the free resources the Workload gets admitted, but the job remains suspended.

**What you expected to happen**:

Admit the Workload and Unsuspend the job.

**How to reproduce it (as minimally and precisely as possible)**:

1. Create the following config
```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "default-flavor"
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "cluster-queue"
spec:
  namespaceSelector: {} # match all.
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "default-flavor"
      resources:
      - name: "cpu"
        nominalQuota: 9
      - name: "memory"
        nominalQuota: 36Gi
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  namespace: "default"
  name: "user-queue"
spec:
  clusterQueue: "cluster-queue"
```

2. Submit the job 
```yaml
apiVersion: batch/v1
kind: Job
metadata:
  generateName: sample-big-
  labels:
    kueue.x-k8s.io/queue-name: user-queue
  annotations:
    kueue.x-k8s.io/job-min-parallelism: "9"
spec:
  parallelism: 10
  completions: 10
  completionMode: Indexed
  suspend: true
  template:
    spec:
      containers:
      - name: job-longrun
        image: python
        command:
        - python3
        - -c
        - |
          import os
          import time
          import sys
          id = int(os.environ.get("JOB_COMPLETION_INDEX"))
          time.sleep(5 + id*5)
        imagePullPolicy: IfNotPresent
        resources:
          requests:
            cpu: "1"
            memory: "200Mi"
      restartPolicy: Never
```
Result, the workload is admitted (resources are reserved), but the Job remains suspended.

**Anything else we need to know?**:

There are webhook errors:

```
{"level":"error","ts":"2024-09-26T09:01:35.944600423Z","caller":"jobframework/reconciler.go:461","msg":"Unsuspending job","controller":"job","controllerGroup":"batch","controllerKind":"Job","Job":{"name":"sample-big-2vw2b","namespace":"default"},"namespace":"default","name":"sample-big-2vw2b","reconcileID":"1095dc93-51ac-4267-b317-83ba27e41a23","job":"default/sample-big-2vw2b","gvk":"batch/v1, Kind=Job","error":"admission webhook \"vjob.kb.io\" denied the request: metadata.annotations[kueue.x-k8s.io/job-min-parallelism]: Invalid value: 9: should be between 0 and 8"

...

```

## Timeline

- 2024-09-26T09:04:15Z · @mimowo labels: added `kind/bug`
- 2024-09-26T09:04:43Z · @mimowo changed the title from "[PartialAdmission] Job remains suspended if admitted when using partial-admission"

### 2024-09-26T10:29:40Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3140#issuecomment-2376562995)

/assign
Assigning initially to myself, feel free to ping me on slack if you are interested to take it

- 2024-09-26T10:29:41Z · @k8s-ci-robot assigned @mimowo

### 2024-09-27T10:08:59Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3140#issuecomment-2378926385)

/assign

- 2024-09-27T10:09:01Z · @k8s-ci-robot assigned @trasc
- 2024-09-27T13:02:13Z · @trasc referenced in PR [#3152](https://github.com/kubernetes-sigs/kueue/pull/3152)
- 2024-09-30T08:12:04Z · @k8s-ci-robot closed this (completed)
