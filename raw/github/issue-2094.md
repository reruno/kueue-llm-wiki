---
kind: issue
number: 2094
title: "kueue controller lacks permission for configmaps."
url: "https://github.com/kubernetes-sigs/kueue/issues/2094"
state: closed
state_reason: not_planned
author: "KunWuLuan"
author_association: MEMBER
created: 2024-04-29T10:08:06Z
updated: 2025-05-24T01:09:00Z
closed: 2025-05-24T01:08:58Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: ["mszadkow"]
participants: ["alculquicondor", "botanical6748", "KunWuLuan", "mszadkow", "tenzen-y", "ukclivecox"]
mentioned: ["kunwuluan", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 15
---

# Issue #2094: kueue controller lacks permission for configmaps.

## Description

**What happened**:

kueue controller lacks permission for configmaps.

![image](https://github.com/kubernetes-sigs/kueue/assets/30817980/626ab068-f0e5-466a-9b1c-cd4dfd28b63b)

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:

I built the image based on commit 9890f41dfbdae.

Install kueue by:

kubectl apply --server-side -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.6.2/manifests.yaml

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): 1.28.3
- Kueue version (use `git describe --tags --dirty --always`): v0.6.2
- Cloud provider or hardware configuration: 
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-04-29T10:08:07Z · @KunWuLuan labels: added `kind/bug`

### 2024-04-29T10:19:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2082360395)

@KunWuLuan This is curious. Could you investigate which operations we depend on the ConfigMap?
After that could you submit a PR?

Note that we manage the permissions by the kubebuilder markers like this:

https://github.com/kubernetes-sigs/kueue/blob/37c0943ab03c141d2d559decd44f29a98e76ce6d/pkg/controller/core/clusterqueue_controller.go#L144-L148

### 2024-06-25T20:42:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2189933742)

/assign @mszadkow
could you investigate this?

- 2024-06-25T20:42:52Z · @k8s-ci-robot (bot): @alculquicondor: GitHub didn't allow me to assign the following users: mszadkow. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have comment… · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2189933796)
- 2024-09-23T21:14:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2369401975)
- 2024-09-23T21:14:26Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-09-24T13:17:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2371250633)

/assign @mszadkow

- 2024-09-24T13:17:49Z · @k8s-ci-robot assigned @mszadkow

### 2024-09-24T13:17:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2371250932)

/remove-lifecycle stale

- 2024-09-24T13:17:57Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-10-01T08:29:30Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2385125040)

@KunWuLuan could you provide more information on how to reproduce it?
Maybe what was the setup and installed packages?

### 2024-12-11T10:45:46Z · @ukclivecox commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2535497928)

I had this issue when the namespace for the rolebinding for `kueue-visibility-server-auth-reader` was overwritten by kustomize to be `kueue-system` rather than `kube-system` as this is the one resource in the manifest which is not meant to be in the `kueue-system` namespace.

### 2024-12-19T23:31:12Z · @botanical6748 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2555952709)

> I had this issue when the namespace for the rolebinding for `kueue-visibility-server-auth-reader` was overwritten by kustomize to be `kueue-system` rather than `kube-system` as this is the one resource in the manifest which is not meant to be in the `kueue-system` namespace.

I'm curious how you resolved this? I'm running into the same issue and am wondering if there is an update the default config that will prevent Kustomize from overwriting the namespace.

### 2024-12-24T08:21:38Z · @ukclivecox commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2560823851)

I needed to add a patch to my kustomize

```
patchesJson6902:
  - target:
      group: ""
      version: v1
      kind: RoleBinding
      name: 'kueue-visibility-server-auth-reader'
    patch: |-
      - op: replace
        path: /metadata/namespace                                                                                      
        value: kube-system                                                                                             
      - op: replace                                                                                                    
        path: /subjects/0/namespace                                                                                    
        value: kueue-system                          
```

### 2024-12-24T22:53:38Z · @botanical6748 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2561480802)

> I needed to add a patch to my kustomize
> 
> 
> 
> ```
> 
> patchesJson6902:
> 
>   - target:
> 
>       group: ""
> 
>       version: v1
> 
>       kind: RoleBinding
> 
>       name: 'kueue-visibility-server-auth-reader'
> 
>     patch: |-
> 
>       - op: replace
> 
>         path: /metadata/namespace                                                                                      
> 
>         value: kube-system                                                                                             
> 
>       - op: replace                                                                                                    
> 
>         path: /subjects/0/namespace                                                                                    
> 
>         value: kueue-system                          
> 
> ```

Awesome thanks so much for the reply!

- 2025-03-24T23:39:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2749638976)
- 2025-03-24T23:39:12Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-04-24T00:19:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2825832245)
- 2025-04-24T00:19:28Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-05-24T01:08:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2906243243)
- 2025-05-24T01:08:58Z · @k8s-ci-robot closed this (not_planned)
- 2025-05-24T01:08:59Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2094#issuecomment-2906243318)
