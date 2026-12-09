---
kind: issue
number: 764
title: "Document how to use MPIJobs with Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/764"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-05-11T13:33:22Z
updated: 2023-05-25T18:56:53Z
closed: 2023-05-25T18:56:53Z
labels: ["kind/feature", "kind/documentation"]
milestone: null
assignees: ["kannon92"]
participants: ["alculquicondor", "kannon92", "tenzen-y"]
mentioned: ["alculquicondor", "kannon92", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [778]
reactions: 0
comments: 14
---

# Issue #764: Document how to use MPIJobs with Kueue

## Description

It should be very similar to the documentation for Flux MiniClusters

## Timeline

- 2023-05-11T13:33:22Z · @alculquicondor labels: added `kind/feature`

### 2023-05-11T13:34:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1544020427)

/kind documentation

- 2023-05-11T13:34:24Z · @k8s-ci-robot labels: added `kind/documentation`
- 2023-05-16T19:41:40Z · @tenzen-y referenced in issue [#776](https://github.com/kubernetes-sigs/kueue/issues/776)

### 2023-05-16T19:53:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1550274038)

I'm doing a bit more research into Kueue and I'd like to work on this.

I am running into some trouble with getting Kueue to work with MPIOperator.

### 2023-05-16T19:55:00Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1550276405)

So I basically took the pi example from MPIOperator:

```
apiVersion: kubeflow.org/v2beta1
kind: MPIJob
metadata:
  name: pi
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  slotsPerWorker: 1
  runPolicy:
    cleanPodPolicy: Running
    ttlSecondsAfterFinished: 60
    suspend: true
...
```
I apply the simple CQ/Q yaml in config/samples but I see that my MPIJob stays in suspended.  Is there anything else I am missing?  

I used 0.3.0 release of Kueue.

### 2023-05-16T19:55:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1550276582)

/assign

- 2023-05-16T19:55:09Z · @k8s-ci-robot assigned @kannon92

### 2023-05-16T19:59:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1550281358)

@kannon92 Have you uncomment the below?

https://github.com/kubernetes-sigs/kueue/blob/cd747c596b2b56929c71abe7c6f94ab5c73609f9/config/components/manager/controller_manager_config.yaml#L33

### 2023-05-16T20:02:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1550284988)

Oh right, that should be part of the documentation too :)

- 2023-05-16T20:05:14Z · @kannon92 referenced in PR [#778](https://github.com/kubernetes-sigs/kueue/pull/778)

### 2023-05-16T20:05:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1550289219)

Actually, I'm using the following manifests :)

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
namespace: kueue-system
resources:
- https://github.com/kubernetes-sigs/kueue/releases/download/v0.3.1/manifests.yaml
configMapGenerator:
- namespace: kueue-system
  name: kueue-manager-config
  behavior: replace
  files:
  - controller_manager_config.yaml
```

```yaml
apiVersion: config.kueue.x-k8s.io/v1beta1
kind: Configuration
....
controller:
  groupKindConcurrency:
    Job.batch: 5
    MPIJob.kubeflow.org: 5
...
integrations:
  frameworks:
  - "batch/job"
  - "kubeflow.org/mpijob"
```

### 2023-05-16T20:06:52Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1550290979)

Should this just be enabled by default?

### 2023-05-16T20:18:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1550304717)

No, because if the user doesn't install mpi-operator, Kueue will produce errors in the logs

### 2023-05-16T20:41:51Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1550332394)

So I'm trying to approach this as a user:

I install Kueue this way:

```
VERSION=v0.3.1
kubectl apply -f https://github.com/kubernetes-sigs/kueue/releases/download/$VERSION/manifests.yaml
```
Is there an easy way to modify the manifests to enable MPI-Operator?  I guess I could download these manifest files and uncomment that yaml file?  It just seems to be a bit confusing for a user to have to do this?

### 2023-05-16T20:44:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1550335362)

> So I'm trying to approach this as a user:
> 
> I install Kueue this way:
> 
> ```
> VERSION=v0.3.1
> kubectl apply -f https://github.com/kubernetes-sigs/kueue/releases/download/$VERSION/manifests.yaml
> ```
> 
> Is there an easy way to modify the manifests to enable MPI-Operator? I guess I could download these manifest files and uncomment that yaml file? It just seems to be a bit confusing for a user to have to do this?

You don't need to edit manifests.
You can use the below kustomization.

https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1550289219

### 2023-05-17T12:06:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1551273224)

Thank you!!  After I figured out how to use Kustomize, I was able to get an example running with Kueue

### 2023-05-17T17:36:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1551807274)

@tenzen-y it might be useful to add to the documentation how to configure parameters via kustomize, as an alternative to https://kueue.sigs.k8s.io/docs/installation/#install-a-custom-configured-released-version

### 2023-05-17T18:44:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/764#issuecomment-1551889101)

> @tenzen-y it might be useful to add to the documentation how to configure parameters via kustomize, as an alternative to https://kueue.sigs.k8s.io/docs/installation/#install-a-custom-configured-released-version

@alculquicondor Agree. I will create a PR to update the docs (probably this weekend).

- 2023-05-25T18:56:53Z · @k8s-ci-robot closed this (completed)
