---
kind: issue
number: 3497
title: "Upgrade path from v0.8.0 to v0.9.0 is broken"
url: "https://github.com/kubernetes-sigs/kueue/issues/3497"
state: closed
state_reason: completed
author: avrittrohwer
author_association: NONE
created: 2024-11-09T01:29:54Z
updated: 2024-11-12T10:10:59Z
closed: 2024-11-12T10:10:59Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["avrittrohwer", "kannon92", "mbobrovskyi", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3508]
reactions: 0
comments: 9
---

# Issue #3497: Upgrade path from v0.8.0 to v0.9.0 is broken

## Description

**What happened**:

Running `kubectl apply --server-side -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.9.0/manifests.yaml` has two failures:

```
Error from server (Invalid): CustomResourceDefinition.apiextensions.k8s.io "multikueueclusters.kueue.x-k8s.io" is invalid: status.storedVersions[0]: Invalid value: "v1alpha1": must appear in spec.versions
Error from server (Invalid): CustomResourceDefinition.apiextensions.k8s.io "multikueueconfigs.kueue.x-k8s.io" is invalid: status.storedVersions[0]: Invalid value: "v1alpha1": must appear in spec.versions
```

This results in crash-looping kueue-controller-manager:

```
$ k get pods -n kueue-system
NAME                                        READY   STATUS             RESTARTS     AGE
kueue-controller-manager-6f8ccbd7b8-ld6qp   2/2     Running            0            53s
kueue-controller-manager-74c44b9d78-mkdfl   1/2     CrashLoopBackOff   3 (6s ago)   48s
```

**What you expected to happen**:

v0.9.0 successfully installs into a cluster with v0.8.0 installed

**How to reproduce it (as minimally and precisely as possible)**:

1. Create kind cluster
2. `kubectl apply --server-side -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.8.0/manifests.yaml`
3. `kubectl apply --server-side -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.9.0/manifests.yaml`

**Anything else we need to know?**:

Uninstalling kueue then re-installing fresh mitigates the issue.  Is not an option for customers however because it would wipe their kueue installation

**Environment**:
- Kubernetes version (use `kubectl version`):

```
Client Version: v1.31.1
Kustomize Version: v5.4.2
Server Version: v1.31.1
```

- Kueue version (use `git describe --tags --dirty --always`): v0.9.0
- Cloud provider or hardware configuration: kind
- OS (e.g: `cat /etc/os-release`): 
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-11-09T01:29:54Z · @avrittrohwer labels: added `kind/bug`

### 2024-11-09T01:33:06Z · @avrittrohwer commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3497#issuecomment-2465972030)

Probably has something to do with these CRDs being v1alpha1 on release-0.0.8 https://github.com/kubernetes-sigs/kueue/blob/release-0.8/charts/kueue/templates/crd/kueue.x-k8s.io_multikueueclusters.yaml and flipping to v1beta1 on release-0.9.0 https://github.com/kubernetes-sigs/kueue/blob/release-0.9/charts/kueue/templates/crd/kueue.x-k8s.io_multikueueclusters.yaml

### 2024-11-09T13:48:05Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3497#issuecomment-2466223005)

I also noticed this.

https://github.com/kubernetes-sigs/kueue/issues/3486

I realize now that I didn’t see it again because I installed Kueue on an empty cluster.

### 2024-11-11T08:47:21Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3497#issuecomment-2467561829)

/cc @trasc

### 2024-11-11T08:54:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3497#issuecomment-2467575772)

We may need to keep both versions for at least one release.

### 2024-11-11T09:19:28Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3497#issuecomment-2467630704)

> We may need to keep both versions for at least one release.

Not based on [Kubernetes Deprecation Policy](https://kubernetes.io/docs/reference/using-api/deprecation-policy/) . `Rule #4a: API lifetime is determined by the API stability level`

```
- Alpha API versions may be removed in any release without prior deprecation notice
```

The multikueue APIs being moved from alpha to beta is documented in v0.9.0 release notes.

### 2024-11-11T09:27:45Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3497#issuecomment-2467647309)

OK. But it shouldn't crash on upgrade.

### 2024-11-11T10:54:32Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3497#issuecomment-2467877759)

#### How to upgrade Kueue to 0.9.x

#### 1. Backup MultiKueue Resources (skip if you are not using MultiKueue):
```
kubectl get multikueueclusters.kueue.x-k8s.io,multikueueconfigs.kueue.x-k8s.io -A -o yaml > mk.yaml
```

#### 2. Update apiVersion in Backup File (skip if you are not using MultiKueue):
Replace `v1alpha1` with `v1beta1` in `mk.yaml` for all resources:
```
sed -i -e 's/v1alpha1/v1beta1/g' mk.yaml
```

#### 3. Delete old CRDs:
```
kubectl delete crd multikueueclusters.kueue.x-k8s.io
kubectl delete crd multikueueconfigs.kueue.x-k8s.io
```

#### 4.Install Kueue v0.9.x: 
Follow the instruction [here](https://kueue.sigs.k8s.io/docs/installation/#install-a-released-version) to install.

#### 5. Restore MultiKueue Resources (skip if you are not using MultiKueue):
```
kubectl apply -f mk.yaml
```

- 2024-11-11T11:43:20Z · @mbobrovskyi referenced in PR [#3508](https://github.com/kubernetes-sigs/kueue/pull/3508)

### 2024-11-11T16:57:40Z · @avrittrohwer commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3497#issuecomment-2468636172)

There are also tools like https://github.com/kubernetes-sigs/kube-storage-version-migrator which would possibly help make this kind of upgrade path easier

### 2024-11-12T05:53:45Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3497#issuecomment-2469668581)

> There are also tools like https://github.com/kubernetes-sigs/kube-storage-version-migrator which would possibly help make this kind of upgrade path easier

I considered that, but it won't help with the installation. With this tool we need to keep both versions before migration as I mentioned here https://github.com/kubernetes-sigs/kueue/issues/3497#issuecomment-2467575772. If we have only new version we need to delete previous one and install new one.

- 2024-11-12T10:10:59Z · @k8s-ci-robot closed this (completed)
- 2026-08-07T17:29:54Z · @sohankunkerkar referenced in issue [#13957](https://github.com/kubernetes-sigs/kueue/issues/13957)
