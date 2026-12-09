---
kind: issue
number: 2878
title: "Kueue mutating webhooks drops fields in KubeRay resources"
url: "https://github.com/kubernetes-sigs/kueue/issues/2878"
state: closed
state_reason: completed
author: andrewsykim
author_association: MEMBER
created: 2024-08-22T16:13:08Z
updated: 2024-09-27T17:34:02Z
closed: 2024-09-27T17:34:02Z
labels: ["kind/bug"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor", "andrewsykim", "mbobrovskyi", "tenzen-y"]
mentioned: ["alculquicondor", "astefanutti"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3132]
reactions: 0
comments: 9
---

# Issue #2878: Kueue mutating webhooks drops fields in KubeRay resources

## Description

**What happened**:

When using Kueue with KubeRay, new fields in KubeRay that are not recognized by Kueue are dropped during defaulting. Here's an example using Kind and RayJob:

Create cluster:
```
$ kind create cluster
Creating cluster "kind" ...
 ✓ Ensuring node image (kindest/node:v1.27.3) 🖼
 ✓ Preparing nodes 📦
 ✓ Writing configuration 📜
 ✓ Starting control-plane 🕹️
 ✓ Installing CNI 🔌
 ✓ Installing StorageClass 💾
Set kubectl context to "kind-kind"
You can now use your cluster with:

kubectl cluster-info --context kind-kind

Have a nice day! 👋
```

Install Kueue:
```
$ kubectl apply --server-side -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.8.0/manifests.yaml
namespace/kueue-system serverside-applied
...
...
```

Install latest release candidate of KubeRay:
```
$ helm install kuberay-operator kuberay/kuberay-operator --version 1.2.0-rc.0
NAME: kuberay-operator
LAST DEPLOYED: Thu Aug 22 16:03:11 2024
NAMESPACE: default
STATUS: deployed
REVISION: 1
TEST SUITE: None
```

Deploy Kueue resources:
```
$ kubectl apply -f kueue-resources.yaml
resourceflavor.kueue.x-k8s.io/default-flavor created
clusterqueue.kueue.x-k8s.io/cluster-queue created
localqueue.kueue.x-k8s.io/local-queue created
```

Create a RayJob with a reference to the local queue:
```
$ cat rayjob.yaml
apiVersion: ray.io/v1
kind: RayJob
metadata:
  name: image-resize
  labels:
    kueue.x-k8s.io/queue-name: local-queue
spec:
  backoffLimit: 2
  shutdownAfterJobFinishes: true
  entrypoint: python ray-operator/config/samples/ray-data-image-resize/ray_data_image_resize.py
  runtimeEnvYAML: |
    pip:
      - torch
      - torchvision
      - numpy
      - google-cloud-storage
    working_dir: "https://github.com/ray-project/kuberay/archive/master.zip"
    env_vars:
      BUCKET_NAME: ray-images
      BUCKET_PREFIX: images
  # rayClusterSpec specifies the RayCluster instance to be created by the RayJob controller.
  rayClusterSpec:
    rayVersion: '2.34.0'
    headGroupSpec:
      rayStartParams: {}
      # Pod template
      template:
        spec:
          containers:
            - name: ray-head
              image: rayproject/ray:2.34.0
              ports:
                - containerPort: 6379
                  name: gcs-server
                - containerPort: 8265 # Ray dashboard
                  name: dashboard
                - containerPort: 10001
                  name: client
              resources:
                limits:
                  cpu: "2"
                  memory: "4Gi"
                requests:
                  cpu: "2"
                  memory: "4Gi"
    workerGroupSpecs:
      - replicas: 4
        minReplicas: 1
        maxReplicas: 5
        groupName: small-group
        rayStartParams: {}
        # Pod template
        template:
          spec:
            containers:
              - name: ray-worker
                image: rayproject/ray:2.34.0
                resources:
                  limits:
                    cpu: "2"
                    memory: "4Gi"
                  requests:
                    cpu: "2"
                    memory: "4Gi"
$ kubectl apply -f rayjob.yaml
rayjob.ray.io/image-resize created
```

Note the RayJob sets a new field introduced in v1.2.0 `spec.backoffLimit`. In this example it is set to 2. However, Kueue is defaulting the field to 0:
```
$ kubectl get rayjob image-resize -o yaml
apiVersion: ray.io/v1
kind: RayJob
metadata:
  ...
  labels:
    kueue.x-k8s.io/queue-name: local-queue
  name: image-resize
  ...
spec:
  backoffLimit: 0
  entrypoint: python ray-operator/config/samples/ray-data-image-resize/ray_data_image_resize.py
  rayClusterSpec:
  ...
```

**What you expected to happen**:

I believe we saw similar behavior while transition KubeRay v0.6.0 to v1.0.0, but I thought it was specific to the  v1apha1 -> v1 upgrade when we deleted fields in v1alpha1. 

I would not expect Kueue to drop new fields introduced in v1 APIs of KubeRay.

**How to reproduce it (as minimally and precisely as possible)**:

See steps above.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`): v0.8.0
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-08-22T16:13:08Z · @andrewsykim labels: added `kind/bug`

### 2024-08-22T16:19:45Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2878#issuecomment-2305161112)

The immediate fix we could do is bump the kuberay dependency in Kueue to a version that includes all new fields, but this doesn't seem like a scalable approach. The defaulting behavior seems a bit unusual to me, maybe it's something specific to controller-runtime webhooks?

### 2024-08-22T16:25:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2878#issuecomment-2305172308)

In v0.8 we fixed the job reconcilers to use Patch instead of Update to avoid this problem https://github.com/kubernetes-sigs/kueue/pull/2501

But we didn't check the webhooks, so that's probably the problem.

### 2024-08-22T18:08:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2878#issuecomment-2305355428)

No, it doesn't look like it's the defaulter, because it's also using Patch https://github.com/kubernetes-sigs/controller-runtime/blob/e6c3d139d2b6c286b1dbba6b6a95919159cfe655/pkg/webhook/admission/defaulter_custom.go#L88-L93

### 2024-08-22T19:00:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2878#issuecomment-2305438068)

Looking at GKE audit logs, the only API updates come from the ray operator. Thus, the only possible culprit is the webhook.

Thinking about this further:
Yes, the webhook uses patch, which is good.
However, the patch is build from the difference between the Raw object (which will have the field) and the marshalled object (which doesn't have the field).

```
PatchResponseFromRaw(req.Object.Raw, marshalled)
```

So it's a bug in controller-runtime.

I'll try to fix it there, but while waiting for a release there, our only chance is to update the APIs in Kueue.

- 2024-08-22T20:43:28Z · @alculquicondor referenced in kubernetes-sigs/controller-runtime PR [#2931](https://github.com/kubernetes-sigs/controller-runtime/pull/2931)

### 2024-08-22T20:44:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2878#issuecomment-2305601618)

Fix is up https://github.com/kubernetes-sigs/controller-runtime/pull/2931

### 2024-08-22T20:47:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2878#issuecomment-2305606484)

/assign @alculquicondor

- 2024-08-22T20:47:32Z · @k8s-ci-robot assigned @alculquicondor
- 2024-09-03T12:04:39Z · @alculquicondor referenced in issue [#2948](https://github.com/kubernetes-sigs/kueue/issues/2948)

### 2024-09-04T03:17:25Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2878#issuecomment-2327833029)

As a short-term fix should we update kuberay version to v1.2? cc @astefanutti

### 2024-09-04T04:55:22Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2878#issuecomment-2327919423)

> As a short-term fix should we update kuberay version to v1.2? cc @astefanutti

We already done it on https://github.com/kubernetes-sigs/kueue/pull/2960.

### 2024-09-04T13:59:39Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2878#issuecomment-2329150212)

Ah I missed that, thank you!

- 2024-09-06T10:14:12Z · @mbobrovskyi referenced in PR [#2960](https://github.com/kubernetes-sigs/kueue/pull/2960)
- 2024-09-19T19:28:31Z · @alculquicondor referenced in PR [#3102](https://github.com/kubernetes-sigs/kueue/pull/3102)
- 2024-09-24T18:00:17Z · @alculquicondor referenced in PR [#3132](https://github.com/kubernetes-sigs/kueue/pull/3132)
- 2024-09-27T17:34:02Z · @k8s-ci-robot closed this (completed)
- 2024-09-27T18:24:43Z · @alculquicondor referenced in PR [#3157](https://github.com/kubernetes-sigs/kueue/pull/3157)
- 2024-10-07T07:46:50Z · @mimowo referenced in issue [#3174](https://github.com/kubernetes-sigs/kueue/issues/3174)
- 2026-08-20T06:33:04Z · @YQ-Wang referenced in issue [#14668](https://github.com/kubernetes-sigs/kueue/issues/14668)
