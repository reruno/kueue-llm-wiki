---
kind: issue
number: 697
title: "QueueName in Workload sometimes is removed"
url: "https://github.com/kubernetes-sigs/kueue/issues/697"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-04-14T20:36:53Z
updated: 2023-05-03T12:01:59Z
closed: 2023-05-03T12:01:58Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [713]
reactions: 0
comments: 15
---

# Issue #697: QueueName in Workload sometimes is removed

## Description

**What happened**:
After I deployed two MPIJobs and the kueue-controller created Workload with QueueName, the kueue-controller sometimes removes `.spec.queueName` in Workload.

```shell
$ kubectl get workloads.kueue.x-k8s.io 
NAME                QUEUE        ADMITTED BY     AGE
mpijob-pi-0-1881b   user-queue   cluster-queue   54s
mpijob-pi-1-ef222   user-queue                   54s
$
$ kubectl get workloads.kueue.x-k8s.io 
NAME                QUEUE        ADMITTED BY     AGE
mpijob-pi-0-1881b   user-queue   cluster-queue   55s
mpijob-pi-1-ef222                                55s
```

**What you expected to happen**:
QueueName in Workload isn't removed.

**How to reproduce it (as minimally and precisely as possible)**:

- manifests for kueue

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
        nominalQuota: 4
      - name: "memory"
        nominalQuota: 5Gi
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  namespace: "default"
  name: "user-queue"
spec:
  clusterQueue: "cluster-queue"
```

- MPIJobs

```yaml
apiVersion: kubeflow.org/v2beta1
kind: MPIJob
metadata:
  name: pi-0
  namespace: default
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  slotsPerWorker: 1
  runPolicy:
    suspend: true
    cleanPodPolicy: Running
    ttlSecondsAfterFinished: 60
  sshAuthMountPath: /home/mpiuser/.ssh
  mpiReplicaSpecs:
    Launcher:
      replicas: 1
      template:
        spec:
          containers:
          - image: mpioperator/mpi-pi:openmpi
            name: mpi-launcher
            securityContext:
              runAsUser: 1000
            command:
            - mpirun
            args:
            - -n
            - "2"
            - /home/mpiuser/pi
            resources:
              limits:
                cpu: 1
                memory: 1Gi
    Worker:
      replicas: 2
      template:
        spec:
          containers:
          - image: mpioperator/mpi-pi:openmpi
            name: mpi-worker
            securityContext:
              runAsUser: 1000
            command:
            - /usr/sbin/sshd
            args:
            - -De
            - -f
            - /home/mpiuser/.sshd_config
            resources:
              limits:
                cpu: 1
                memory: 1Gi
---
apiVersion: kubeflow.org/v2beta1
kind: MPIJob
metadata:
  name: pi-1
  namespace: default
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  slotsPerWorker: 1
  runPolicy:
    suspend: true
    cleanPodPolicy: Running
    ttlSecondsAfterFinished: 60
  sshAuthMountPath: /home/mpiuser/.ssh
  mpiReplicaSpecs:
    Launcher:
      replicas: 1
      template:
        spec:
          containers:
          - image: mpioperator/mpi-pi:openmpi
            name: mpi-launcher
            securityContext:
              runAsUser: 1000
            command:
            - mpirun
            args:
            - -n
            - "2"
            - /home/mpiuser/pi
            resources:
              limits:
                cpu: 1
                memory: 1Gi
    Worker:
      replicas: 2
      template:
        spec:
          containers:
          - image: mpioperator/mpi-pi:openmpi
            name: mpi-worker
            securityContext:
              runAsUser: 1000
            command:
            - /usr/sbin/sshd
            args:
            - -De
            - -f
            - /home/mpiuser/.sshd_config
            resources:
              limits:
                cpu: 1
                memory: 1Gi
```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): v1.25.5
- Kueue version (use `git describe --tags --dirty --always`): v0.4.0
- Cloud provider or hardware configuration: On-Prem
- OS (e.g: `cat /etc/os-release`): 
```
NAME="Ubuntu"
VERSION="20.04.5 LTS (Focal Fossa)"
ID=ubuntu
ID_LIKE=debian
PRETTY_NAME="Ubuntu 20.04.5 LTS"
VERSION_ID="20.04"
HOME_URL="https://www.ubuntu.com/"
SUPPORT_URL="https://help.ubuntu.com/"
BUG_REPORT_URL="https://bugs.launchpad.net/ubuntu/"
PRIVACY_POLICY_URL="https://www.ubuntu.com/legal/terms-and-policies/privacy-policy"
VERSION_CODENAME=focal
UBUNTU_CODENAME=focal
```
- Kernel (e.g. `uname -a`): `Linux 5.4.0-136-generic #153-Ubuntu SMP Thu Nov 24 15:56:58 UTC 2022 x86_64 x86_64 x86_64 GNU/Linux`
- Install tools:
- Others:

## Timeline

- 2023-04-14T20:36:53Z · @tenzen-y labels: added `kind/bug`

### 2023-04-14T20:37:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1509227585)

/assign

- 2023-04-14T20:37:23Z · @k8s-ci-robot assigned @tenzen-y

### 2023-04-14T22:41:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1509364641)

Please include a change for the changelog when you work on the fix. You probably need to create a new file for 0.4. Once approved we can cherry pick.
Thanks for reporting!

### 2023-04-17T12:22:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1511239899)

> Please include a change for the changelog when you work on the fix. You probably need to create a new file for 0.4. Once approved we can cherry pick. Thanks for reporting!

Sure!

### 2023-04-22T20:23:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1518771931)

Through more investigation, the below process updates the queue name with an empty:

https://github.com/kubernetes-sigs/kueue/blob/9ca57c86cf06c11a94a2d5b7badf60233a51a2f2/pkg/controller/jobframework/reconciler.go#L181-L191

When I commented on the above place, the queue name wasn't updated with an empty.

### 2023-04-22T21:07:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1518806673)

Oh, I could reach the root cause :)
It seems that the batch/v1 Job integration controller updates the field.

- 2023-04-22T22:21:04Z · @tenzen-y referenced in PR [#713](https://github.com/kubernetes-sigs/kueue/pull/713)

### 2023-04-24T18:36:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1520646038)

Was there something putting the queue name back? Or is the MPIJob permanently stuck?
Depending on the answer, we might want to release 0.3.1 with just this fix.

### 2023-04-24T18:44:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1520655185)

> Was there something putting the queue name back? Or is the MPIJob permanently stuck? Depending on the answer, we might want to release 0.3.1 with just this fix.

The kueue-controller puts the queue name on the workload again. So MPIJob wasn't permanently stuck.

The queue name in the workload continues to be updated infinitely :) 

empty value -> appropriate queue name -> empty value -> appropriate queue name -> ...

- 2023-04-24T18:47:05Z · @k8s-ci-robot closed this (completed)

### 2023-04-24T19:36:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1520721233)

/reopen

- 2023-04-24T19:36:05Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1520721303)
- 2023-04-24T19:36:05Z · @k8s-ci-robot reopened this

### 2023-04-24T19:44:12Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1520730200)

IMO, I'd like to cut a patch release since if we deploy many MPIJobs, the number of reconciling probably will explode :(

### 2023-04-25T14:10:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1521860140)

Uhm... how about after we fix #704?

### 2023-04-25T15:42:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1522021961)

> Uhm... how about after we fix #704?

I'm ok with cutting a patch release after #704 is fixed.

### 2023-05-03T12:01:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1532901848)

The cherry-pick #729 is merged

### 2023-05-03T12:01:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1532902786)

/close

- 2023-05-03T12:01:58Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/697#issuecomment-1532902874)
- 2023-05-03T12:01:58Z · @k8s-ci-robot closed this (completed)
