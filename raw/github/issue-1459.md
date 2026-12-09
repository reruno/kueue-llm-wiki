---
kind: issue
number: 1459
title: "Helm install Error"
url: "https://github.com/kubernetes-sigs/kueue/issues/1459"
state: closed
state_reason: completed
author: "B1F030"
author_association: MEMBER
created: 2023-12-15T05:57:24Z
updated: 2023-12-26T08:25:18Z
closed: 2023-12-26T08:25:18Z
labels: ["kind/bug"]
milestone: null
assignees: ["B1F030"]
participants: ["B1F030", "mimowo", "tenzen-y"]
mentioned: ["b1f030", "mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1507]
reactions: 0
comments: 27
---

# Issue #1459: Helm install Error

## Description

**What happened**:
```
[root@test-1 charts]# helm install kueue kueue/ --create-namespace --namespace kueue-system
Error: INSTALLATION FAILED: unable to build kubernetes objects from release manifest:
 error validating "": error validating data: [apiVersion not set, kind not set]
```
**What you expected to happen**:
install success
**How to reproduce it (as minimally and precisely as possible)**:
```
git clone https://github.com/kubernetes-sigs/kueue.git
cd kueue/charts
helm install kueue kueue/ --create-namespace --namespace kueue-system
```
**Anything else we need to know?**:
I tried `helm template ./charts/kueue --values ./charts/kueue/values.yaml` to debug where did this error happen,
then I find out:
```
---
# Source: kueue/templates/visibility/kustomization.yaml
resources:
- apiservice.yaml
- role_binding.yaml
- service.yaml
---
```
This is where helm got Error, so I tried to remove `kueue/templates/visibility/kustomization.yaml`, it works.
So I wonder, should we remove this file?

**Environment**:
- Kubernetes version (use `kubectl version`): v1.26.0
- Kueue version (use `git describe --tags --dirty --always`): main
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools: Helm
- Others: helm version: v3.9.0

## Timeline

- 2023-12-15T05:57:24Z · @B1F030 labels: added `kind/bug`

### 2023-12-15T06:00:42Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857325497)

I can help fix that, just need to make sure if that is feasible first.
/assign

- 2023-12-15T06:00:44Z · @k8s-ci-robot assigned @B1F030

### 2023-12-15T06:06:56Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857330787)

@PBundyra What do you think?

### 2023-12-15T08:00:17Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857440067)

I found that this bug may not be easily fixed by removing the kustomization.yaml.
Maybe we need to keep the file, but still have to fix this bug.
I tried add apiVersion and kind for it:
```
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
  - apiservice.yaml
  - role_binding.yaml
  - service.yaml
```
But it still don't work:
```
[root@test-1 charts]# helm install kueue kueue/ --namespace kueue-system
Error: INSTALLATION FAILED: unable to build kubernetes objects from release manifest:
 resource mapping not found for name: "" namespace: "" from "": 
no matches for kind "Kustomization" in version "kustomize.config.k8s.io/v1beta1"
```
I'll keep trying to fix this.

### 2023-12-15T08:02:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857442562)

@B1F030 We can remove the `kueue/templates/visibility/kustomization.yaml` file since helm doesn't recognize customization files.

### 2023-12-15T08:02:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857442742)

cc @mimowo

### 2023-12-15T08:19:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857465076)

Here is where we copy the visibility files for helm: https://github.com/kubernetes-sigs/kueue/blob/a68c95860549a85061ae53db73d32de4df3c3446/hack/update-helm.sh#L99-L120. I think we should omit this file.

### 2023-12-15T08:25:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857471567)

> Here is where we copy the visibility files for helm:
> 
> https://github.com/kubernetes-sigs/kueue/blob/a68c95860549a85061ae53db73d32de4df3c3446/hack/update-helm.sh#L99-L120
> 
> . I think we should omit this file.

Yes, that's right.

### 2023-12-15T10:22:40Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857626239)

If we simply remove the `kustomization.yaml`, there will be new problems:
```
[root@test-1 charts]# kubectl get resourceflavor
E1215 18:17:09.715081   24954 memcache.go:255] couldn't get resource list for visibility.kueue.x-k8s.io/v1alpha1:
 the server is currently unable to handle the request
E1215 18:17:09.723755   24954 memcache.go:106] couldn't get resource list for visibility.kueue.x-k8s.io/v1alpha1:
 the server is currently unable to handle the request
No resources found
```
Is this another bug?

### 2023-12-15T10:40:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857655294)

Are you asking about `config/components/visibility/kustomization.yaml`, or  `charts/kueue/templates/visibility/kustomization.yaml`?

I think we should remove it from `charts/kueue/templates/visibility/kustomization.yaml`, and make sure it does not get copied during `./hack/update-helm.sh`. Is there an issue in that case?

### 2023-12-15T10:41:59Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857659218)

> Are you asking about `config/components/visibility/kustomization.yaml`, or `charts/kueue/templates/visibility/kustomization.yaml`?

charts/kueue/templates/visibility/kustomization.yaml

### 2023-12-15T10:51:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857675731)

Oh, in that case I'm not sure, it requires investigation.

### 2023-12-15T10:55:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857682219)

@B1F030 Which kubernetes version do you use? You're using v1.26.0 the same as kubectl version?

### 2023-12-16T18:41:52Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1858903512)

> @B1F030 Which kubernetes version do you use? You're using v1.26.0 the same as kubectl version?

yes

### 2023-12-19T11:53:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1862619856)

@B1F030 Recently, we fixed some permission errors related to the visibility server. So, could you verify if this error still happens?

### 2023-12-21T05:50:33Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1865517379)

> @B1F030 Recently, we fixed some permission errors related to the visibility server. So, could you verify if this error still happens?

I repulled the git repositry, and try the steps again:
```
git clone https://github.com/kubernetes-sigs/kueue.git
cd kueue/charts
helm install kueue kueue/ --namespace kueue-system
```
still the same problem...
```
[root@test-1 charts]# helm install kueue kueue/ --namespace kueue-system
Error: INSTALLATION FAILED: unable to build kubernetes objects from release manifest: 
error validating "": error validating data: [apiVersion not set, kind not set]
```
The file `kueue/templates/visibility/kustomization.yaml` still exists.

### 2023-12-22T06:53:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867309917)

> The file `kueue/templates/visibility/kustomization.yaml` still exists.

@B1F030 Yes, we haven't removed that file yet. I would like to ask if https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857626239 still happens.

### 2023-12-22T06:56:55Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867312349)

> @B1F030 Yes, we haven't removed that file yet. I would like to ask if [#1459 (comment)](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857626239) still happens.

Still the same. If I remove that kustomization.yaml and helm install, Errors still happen.

### 2023-12-22T07:00:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867314900)

> > @B1F030 Yes, we haven't removed that file yet. I would like to ask if [#1459 (comment)](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857626239) still happens.
> 
> Still the same. If I remove that kustomization.yaml and helm install, Errors still happen.

That error happens only for helm charts? Have you seen the same error when using all-in-one installation manifests (`kubectl apply --server-side -k "github.com/kubernetes-sigs/kueue/config/default?ref=main"`) as well?

### 2023-12-22T07:10:05Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867322033)

> That error happens only for helm charts? Have you seen the same error when using all-in-one installation manifests (`kubectl apply --server-side -k "github.com/kubernetes-sigs/kueue/config/default?ref=main"`) as well?

both.

### 2023-12-22T07:18:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867327990)

I could reproduce the above error in v1.26.3 cluster. Also, that error doesn't happen in v1.27.3 cluster.
If we disable VisibilityServer feature-gate in the v1.26 cluster, https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857626239 seems to happen.

### 2023-12-22T07:19:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867328965)

@B1F030 Should we work only on https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857440067 error in this issue? And then, should we work on https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857626239 in a separate issue?

### 2023-12-22T07:20:00Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867329321)

> @B1F030 Should we work only on [#1459 (comment)](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857440067) error in this issue? And then, should we work on [#1459 (comment)](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857626239) in a separate issue?

SGTM

### 2023-12-22T07:20:45Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867329898)

@B1F030 So, can you create a PR to fix https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857440067 error?

### 2023-12-22T07:22:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867331195)

> @B1F030 So, can you create a PR to fix [#1459 (comment)](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857440067) error?

I updated the above comment since I put the incorrect link :(

### 2023-12-22T07:23:30Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867331985)

> @B1F030 So, can you create a PR to fix [#1459 (comment)](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857440067) error?

This part could be fixed by simply remove the file `kueue/templates/visibility/kustomization.yaml`, right?

### 2023-12-22T07:24:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867332815)

> > @B1F030 So, can you create a PR to fix [#1459 (comment)](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857440067) error?
> 
> This part could be fixed by simply remove the file `kueue/templates/visibility/kustomization.yaml`, right?

Also, we should improve scripts to generate helm charts:

https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857465076

### 2023-12-22T07:25:18Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1867333282)

> Also, we should improve scripts to generate helm charts:
> 
> [#1459 (comment)](https://github.com/kubernetes-sigs/kueue/issues/1459#issuecomment-1857465076)

Got it. I'm glad to help.

- 2023-12-22T07:51:43Z · @B1F030 referenced in PR [#1507](https://github.com/kubernetes-sigs/kueue/pull/1507)
- 2023-12-26T08:25:18Z · @k8s-ci-robot closed this (completed)
- 2023-12-26T08:27:53Z · @tenzen-y referenced in issue [#1519](https://github.com/kubernetes-sigs/kueue/issues/1519)
- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
