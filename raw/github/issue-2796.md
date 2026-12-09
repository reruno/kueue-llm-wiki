---
kind: issue
number: 2796
title: "Support Gang Scheduling for PytorchJob on Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2796"
state: closed
state_reason: not_planned
author: "brianng911"
author_association: NONE
created: 2024-08-07T21:29:16Z
updated: 2025-02-10T16:17:12Z
closed: 2025-02-10T16:17:10Z
labels: ["kind/bug", "triage/needs-information", "lifecycle/rotten"]
milestone: null
assignees: ["mszadkow"]
participants: ["alculquicondor", "brianng911", "mszadkow"]
mentioned: ["fwcoder"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 8
---

# Issue #2796: Support Gang Scheduling for PytorchJob on Kueue

## Description

**What happened**:
When I submitted a PytorchJob that is required 8 GPUs on Master and 8 GPUs on Worker, it was admitted even though there is only 8 GPU available in the Cluster Queue. Both master and worker pods were created but only Master pod can move to `Init` and `Running` states. The Worker Pod is stuck on `Pending`  until the Master pod move to `Completed` state. At that point, the Worker Pod will stuck on `Init` state since it is waiting for the Master pod to come up. (Deadlock Scenario)

This happens with "waitForPodsReady" enable. 

**What you expected to happen**:
Kueue Controller Manager will evaluate the total requested resources between both Master and Workers. It should blocks the job being admitted until there is enough resources in the Cluster Queue. 

**How to reproduce it (as minimally and precisely as possible)**:

Job Details:
```
apiVersion: kubeflow.org/v1
kind: PyTorchJob
metadata:
  labels:
    kueue.x-k8s.io/queue-name: <LOCAL_QUEUE_NAME>
  name: hello-world-kueue
spec:
  pytorchReplicaSpecs:
    Master:
      replicas: 1
      restartPolicy: Never
      template:
        metadata:
          annotations:
            sidecar.istio.io/inject: "false"
        spec:
          containers:
            - command:
                - "sleep"
                - "60"
              image: <PYTORCH_IMAGE>
              imagePullPolicy: Always
              name: pytorch
              resources:
                limits:
                  cpu: "86"
                  memory: 1037Gi
                  nvidia.com/gpu: "8"
                requests:
                  cpu: "86"
                  memory: 1037Gi
                  nvidia.com/gpu: "8"
          securityContext:
            runAsUser: 1000
    Worker:
      replicas: 1
      restartPolicy: Never
      template:
        metadata:
          annotations:
            sidecar.istio.io/inject: "false"
        spec:
          containers:
            - command:
                - "sleep"
                - "10"
              image:<PYTORCH_IMAGE>
              imagePullPolicy: Always
              name: pytorch
              resources:
                limits:
                  cpu: "86"
                  memory: 1037Gi
                  nvidia.com/gpu: "8"
                requests:
                  cpu: "86"
                  memory: 1037Gi
                  nvidia.com/gpu: "8"
          securityContext:
            runAsUser: 1000
  runPolicy:
    ttlSecondsAfterFinished: 604800
```
Create Job:
```
kubectl create -f hello-world-kueue.yaml
```
**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): 1.28
- Kueue version (use `git describe --tags --dirty --always`): 0.6.1
- Cloud provider or hardware configuration: AWS
```[tasklist]
### Tasks
```

## Timeline

- 2024-08-07T21:29:16Z · @brianng911 labels: added `kind/bug`
- 2024-08-07T21:34:59Z · @brianng911 changed the title from "Support Gang Scheduling for Kueue"

### 2024-09-12T06:58:55Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2796#issuecomment-2345423029)

/assign

- 2024-09-12T06:58:56Z · @k8s-ci-robot assigned @mszadkow

### 2024-09-12T14:08:02Z · @mszadkow commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2796#issuecomment-2346406937)

@FWCoder 
Can you share more on:
* the ClusterQueue configuration
* available nodes - like a list of them with resources
* node status after the job gets admitted

### 2024-09-13T12:34:16Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2796#issuecomment-2348849616)

Let me explain why it's important.
The total amount of resources available to the clusterQueue on the basis of which the decision is made may match. 
However, it is possible that the node configuration caused the master to "fit" into one node but the worker does not have the same node at its disposal.
In other words, if there are 10 CPUs available in the cluster, the master needs 5 and the worker needs 5, but the nodes configuration is 5, 3, 2, the workload will be allocated.
Thus we need both cluster configuration and nodes setup, if that will prove correct.
Then we could look deeper, but so far I couldn't reproduce the issue.

### 2024-09-13T14:33:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2796#issuecomment-2349107827)

/triage needs-information

- 2024-09-13T14:33:45Z · @k8s-ci-robot labels: added `triage/needs-information`
- 2024-09-19T06:28:48Z · @mszadkow referenced in PR [#3075](https://github.com/kubernetes-sigs/kueue/pull/3075)
- 2024-12-12T15:32:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2796#issuecomment-2539296354)
- 2024-12-12T15:32:05Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-01-11T16:12:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2796#issuecomment-2585319956)
- 2025-01-11T16:12:08Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-02-10T16:17:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2796#issuecomment-2648558160)
- 2025-02-10T16:17:10Z · @k8s-ci-robot closed this (not_planned)
- 2025-02-10T16:17:11Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2796#issuecomment-2648558385)
