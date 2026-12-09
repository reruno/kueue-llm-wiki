---
kind: issue
number: 5711
title: "resourceflavor taints for RayJobs should account for submitter Job Pod"
url: "https://github.com/kubernetes-sigs/kueue/issues/5711"
state: closed
state_reason: not_planned
author: "j4ckstraw"
author_association: NONE
created: 2025-06-23T09:30:42Z
updated: 2025-11-22T04:02:22Z
closed: 2025-11-22T04:02:21Z
labels: ["kind/support", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["j4ckstraw", "tenzen-y"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #5711: resourceflavor taints for RayJobs should account for submitter Job Pod

## Description

**What happened**:
I want to test default local queue function as in https://kueue.sigs.k8s.io/docs/tasks/manage/enforce_job_management/setup_default_local_queue/

I run rayjob according to https://docs.ray.io/en/master/cluster/kubernetes/k8s-ecosystem/kueue.html#step-4-gang-scheduling-with-kueue tutorial.

but submitter pod do not scheduled on given resourceflavor node.

related https://github.com/kubernetes-sigs/kueue/issues/1434

**What you expected to happen**:
only test-worker4 match the test resourceflavor which has label instance=test, and taint instance=test:NoSchedule.
expect all rayjob pods run on test-worker4, but rayjob-sample-l58qx-bbdcq(submitter) did not.

**How to reproduce it (as minimally and precisely as possible)**:

```bash
cat > kueue-config.yaml <<EOF
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "test"
spec:
  nodeLabels:
    instance: "test"
  tolerations:
  - key: "instance"
    operator: "Equal"
    value: "test"
    effect: "NoSchedule"
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "cq-test"
spec:
  namespaceSelector: {}
  preemption:
    reclaimWithinCohort: Any
    withinClusterQueue: Never
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "test"
      resources:
      - name: "cpu"
        nominalQuota: 24
      - name: "memory"
        nominalQuota: 30Gi
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  namespace: "default"
  name: "default"
spec:
  clusterQueue: "cq-test"
EOF

kubectl create -f kueue-config.yaml

kubectl create -f https://raw.githubusercontent.com/ray-project/kuberay/master/ray-operator/config/samples/ray-job.kueue-toy-sample.yaml

k get pod -owide
NAME                                                            READY   STATUS    RESTARTS   AGE   IP            NODE           NOMINATED NODE   READINESS GATES
**rayjob-sample-l58qx-bbdcq                                       1/1     Running   0          9s    10.244.1.15   test-worker    <none>           <none>**
rayjob-sample-l58qx-raycluster-28rzk-head-8mkd5                 1/1     Running   0          35s   10.244.2.24   test-worker4   <none>           <none>
rayjob-sample-l58qx-raycluster-28rzk-small-group-worker-7nq7v   1/1     Running   0          35s   10.244.2.25   test-worker4   <none>           <none>

```
**Anything else we need to know?**:
workload  detail
```bash
k get workload rayjob-rayjob-sample-l58qx-52ced -oyaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: Workload
metadata:
  creationTimestamp: "2025-06-23T09:17:00Z"
  finalizers:
  - kueue.x-k8s.io/resource-in-use
  generation: 1
  labels:
    kueue.x-k8s.io/job-uid: 9f5410ee-b964-45b2-9679-3df212bbec51
  name: rayjob-rayjob-sample-l58qx-52ced
  namespace: default
  ownerReferences:
  - apiVersion: ray.io/v1
    blockOwnerDeletion: true
    controller: true
    kind: RayJob
    name: rayjob-sample-l58qx
    uid: 9f5410ee-b964-45b2-9679-3df212bbec51
  resourceVersion: "7470284"
  uid: fd8089fc-43e3-4fd1-a4db-f6b214df8fb8
spec:
  active: true
  podSets:
  - count: 1
    name: head
    template:
      metadata: {}
      spec:
        containers:
        - image: rayproject/ray:2.46.0
          name: ray-head
          ports:
          - containerPort: 6379
            name: gcs-server
            protocol: TCP
          - containerPort: 8265
            name: dashboard
            protocol: TCP
          - containerPort: 10001
            name: client
            protocol: TCP
          resources:
            limits:
              cpu: "1"
              memory: 2Gi
            requests:
              cpu: "1"
              memory: 2Gi
  - count: 1
    name: small-group
    template:
      metadata: {}
      spec:
        containers:
        - image: rayproject/ray:2.46.0
          name: ray-worker
          resources:
            limits:
              cpu: "1"
              memory: 2Gi
            requests:
              cpu: "1"
              memory: 2Gi
  - count: 1
    name: submitter
    template:
      metadata: {}
      spec:
        containers:
        - image: rayproject/ray:2.46.0
          name: ray-job-submitter
          resources:
            limits:
              cpu: "1"
              memory: 1Gi
            requests:
              cpu: 500m
              memory: 200Mi
        restartPolicy: Never
  priority: 0
  priorityClassSource: ""
  queueName: default
status:
  admission:
    clusterQueue: cq-test
    podSetAssignments:
    - count: 1
      flavors:
        cpu: test
        memory: test
      name: head
      resourceUsage:
        cpu: "1"
        memory: 2Gi
    - count: 1
      flavors:
        cpu: test
        memory: test
      name: small-group
      resourceUsage:
        cpu: "1"
        memory: 2Gi
    - count: 1
      flavors:
        cpu: test
        memory: test
      name: submitter
      resourceUsage:
        cpu: 500m
        memory: 200Mi
  conditions:
  - lastTransitionTime: "2025-06-23T09:17:00Z"
    message: Quota reserved in ClusterQueue cq-test
    observedGeneration: 1
    reason: QuotaReserved
    status: "True"
    type: QuotaReserved
  - lastTransitionTime: "2025-06-23T09:17:00Z"
    message: The workload is admitted
    observedGeneration: 1
    reason: Admitted
    status: "True"
    type: Admitted
```

local queue default detail
```bash
$ k get lq default  -oyaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  creationTimestamp: "2025-06-23T09:12:27Z"
  generation: 1
  name: default
  namespace: default
  resourceVersion: "7470323"
  uid: 5c9238c8-5063-456b-b044-a238fb9c0af3
spec:
  clusterQueue: cq-test
  stopPolicy: None
status:
  admittedWorkloads: 1
  conditions:
  - lastTransitionTime: "2025-06-23T09:12:27Z"
    message: Can submit new workloads to localQueue
    observedGeneration: 1
    reason: Ready
    status: "True"
    type: Active
  flavorUsage:
  - name: test
    resources:
    - name: cpu
      total: 2500m
    - name: memory
      total: 4296Mi
  flavors:
  - name: test
    nodeLabels:
      instance: test
    resources:
    - cpu
    - memory
  flavorsReservation:
  - name: test
    resources:
    - name: cpu
      total: 2500m
    - name: memory
      total: 4296Mi
  pendingWorkloads: 0
  reservingWorkloads: 1
```

**Environment**:
- Kubernetes version (use `kubectl version`): kind with kubernetes 1.32.2
- Kueue version (use `git describe --tags --dirty --always`): 0.12.2
- Kuberay verison: 1.4.0
`helm -n kuberay-operator install kuberay-operator --create-namespace kuberay/kuberay-operator --version 1.4.0`
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`): 
```bash
$ cat /etc/os-release
PRETTY_NAME="Ubuntu 24.04.2 LTS"
NAME="Ubuntu"
VERSION_ID="24.04"
VERSION="24.04.2 LTS (Noble Numbat)"
VERSION_CODENAME=noble
ID=ubuntu
ID_LIKE=debian
HOME_URL="https://www.ubuntu.com/"
SUPPORT_URL="https://help.ubuntu.com/"
BUG_REPORT_URL="https://bugs.launchpad.net/ubuntu/"
PRIVACY_POLICY_URL="https://www.ubuntu.com/legal/terms-and-policies/privacy-policy"
UBUNTU_CODENAME=noble
LOGO=ubuntu-logo
```
- Kernel (e.g. `uname -a`):
```bash
$ uname -a
Linux joey 6.11.0-26-generic #26~24.04.1-Ubuntu SMP PREEMPT_DYNAMIC Thu Apr 17 19:20:47 UTC 2 x86_64 x86_64 x86_64 GNU/Linux
```
- Install tools:
- Others:

## Timeline

- 2025-06-23T09:30:44Z · @j4ckstraw labels: added `kind/bug`
- 2025-09-21T10:19:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5711#issuecomment-3315899627)
- 2025-09-21T10:19:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-22T14:02:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5711#issuecomment-3319233904)

Thank you for creating this issue.
It looks like your ResourceFlavor is not correct for your case.

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "test"
spec:
  nodeLabels:
    instance: "test"                       // <- this one
  tolerations:
  - key: "instance"                      // <- this one
    operator: "Equal"
    value: "test"
    effect: "NoSchedule"
```

As you can see in https://kueue.sigs.k8s.io/docs/concepts/resource_flavor/#resourceflavor-taints-for-user-selective-scheduling, if you specify the same key / value in nodeLabels and tolerations, the key / value are not considered by Kueue admission:

> For Kueue to [admit](https://kueue.sigs.k8s.io/docs/concepts/#admission) a Workload to use the ResourceFlavor, the PodSpecs in the Workload should have a toleration for it. On the other hand, when the ResourceFlavor has also set the matching tolerations in .spec.tolerations, then the taints are not considered during [admission](https://kueue.sigs.k8s.io/docs/concepts/#admission). As opposed to the behavior for [ResourceFlavor tolerations for automatic scheduling](https://kueue.sigs.k8s.io/docs/concepts/resource_flavor/#ResourceFlavor-tolerations-for-automatic-scheduling), Kueue does not add tolerations for the flavor taints.

/remove-kind bug
/kind support

- 2025-09-22T14:02:47Z · @k8s-ci-robot labels: added `kind/support`; removed `kind/bug`

### 2025-09-23T03:19:13Z · @j4ckstraw commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5711#issuecomment-3322239243)

@tenzen-y Thank you for your reply. I change the resourceflavor as follow, the result remains the same.
```
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "test"
spec:
  nodeLabels:
    instance: "spot"
  tolerations:
  - key: "spot-taint"
    operator: "Exists"
    effect: "NoSchedule"
```

- 2025-10-23T03:33:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5711#issuecomment-3434941012)
- 2025-10-23T03:33:59Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-22T04:02:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5711#issuecomment-3565531699)
- 2025-11-22T04:02:21Z · @k8s-ci-robot closed this (not_planned)
- 2025-11-22T04:02:22Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5711#issuecomment-3565531813)
