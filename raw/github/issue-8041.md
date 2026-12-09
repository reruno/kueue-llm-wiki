---
kind: issue
number: 8041
title: "KueuePopulator: Cleanup doesn't delete TAS, ClusterQueue, and ResourceFlavor"
url: "https://github.com/kubernetes-sigs/kueue/issues/8041"
state: closed
state_reason: completed
author: "Edwinhr716"
author_association: MEMBER
created: 2025-12-02T19:27:25Z
updated: 2026-06-23T08:23:38Z
closed: 2026-06-23T08:23:38Z
labels: ["kind/bug", "priority/important-longterm"]
milestone: null
assignees: ["kevin85421"]
participants: ["Edwinhr716", "j-skiba", "kannon92", "kevin85421", "mimowo"]
mentioned: ["j-skiba"]
issue_type: null
parent: null
sub_issues: []
closed_by: [12402]
reactions: 0
comments: 9
---

# Issue #8041: KueuePopulator: Cleanup doesn't delete TAS, ClusterQueue, and ResourceFlavor

## Description

**What happened**: I ran `helm uninstall kueue-populator --namespace kueue-system`, and later ran `kubectl get configmap -nkueue-system -oyaml` to validate that everything was deleted. However, it still shows the tas, resourceflavor, and clusterqueue yamls

```
- apiVersion: v1
  data:
    resources.yaml: |-
      apiVersion: kueue.x-k8s.io/v1beta1
      kind: Topology
      metadata:
        name: "default"
      spec:
        levels:
          - nodeLabel: "cloud.google.com/gce-topology-block"
          - nodeLabel: "cloud.google.com/gce-topology-subblock"
          - nodeLabel: "cloud.google.com/gce-topology-host"
          - nodeLabel: "kubernetes.io/hostname"
      ---
      kind: ResourceFlavor
      apiVersion: kueue.x-k8s.io/v1beta1
      metadata:
        name: "tas-gpu-default"
      spec:
        nodeLabels:
          cloud.google.com/gke-gpu: "true"
        topologyName: "default"
        tolerations:
        - key: "nvidia.com/gpu"
          operator: "Exists"
          effect: NoSchedule
      ---
      apiVersion: kueue.x-k8s.io/v1beta1
      kind: ClusterQueue
      metadata:
        name: "cluster-queue"
      spec:
        namespaceSelector: {} # match all.
        resourceGroups:
        - coveredResources:
          - "cpu"
          - "memory"
          - "nvidia.com/gpu"
          flavors:
          - name: "tas-gpu-default"
            resources:
            - name: "cpu"
              nominalQuota: 10
            - name: "memory"
              nominalQuota: 10Gi
            - name: "nvidia.com/gpu"
              nominalQuota: 100
  kind: ConfigMap
  metadata:
    annotations:
      helm.sh/hook: post-install,post-upgrade
      helm.sh/hook-delete-policy: before-hook-creation
      helm.sh/hook-weight: "-5"
    creationTimestamp: "2025-12-02T19:10:51Z"
    name: kueue-populator-kueue-resources
    namespace: kueue-system
    resourceVersion: "1764702651364335024"
    uid: 062fd6dd-4257-40af-8b24-9f66ce958537
kind: List
metadata:
  resourceVersion: ""
```

**What you expected to happen**: Nothing to show up

**How to reproduce it (as minimally and precisely as possible)**: Install KueuePopulator, then delete it.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-12-02T19:27:27Z · @Edwinhr716 labels: added `kind/bug`

### 2025-12-02T21:44:58Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8041#issuecomment-3604096964)

Helm typically does not remove CRDs and CRs upon removal of project.

This could be a feature ask for kueue-populator but I don't expect helm to uninstall these resources.

You could delete the namespace but that would only cleanup the namespaces resources in the namespace you installed too.

ref: https://helm.sh/docs/chart_best_practices/custom_resource_definitions/

### 2025-12-03T08:12:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8041#issuecomment-3605586243)

Hm, I think it might be more nuanced. The project does not create CRDs, just objects.

I suspect this the objects are not deleted on uninstall, because they are created in the post-install hooks rather than as regular objects in the template. I suspect if we created the objects during installation they would be deleted on uninstall.

cc @j-skiba wdyt?

### 2025-12-03T08:28:51Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8041#issuecomment-3605640042)

Yes, I agree we could take care of deleting these in the helm chart.
We could add a new `helm.sh/hook: pre-delete` annotated hook that would delete these.

### 2025-12-19T09:41:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8041#issuecomment-3674317265)

/priority important-longterm

- 2025-12-19T09:41:47Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T09:45:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8041#issuecomment-4088945768)
- 2026-03-19T09:45:28Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T09:53:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8041#issuecomment-4088986296)

/remove-lifecycle stale

- 2026-03-19T09:53:47Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-06-17T10:13:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8041#issuecomment-4728641226)
- 2026-06-17T10:13:36Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-21T06:26:07Z · @kevin85421 referenced in PR [#12402](https://github.com/kubernetes-sigs/kueue/pull/12402)

### 2026-06-21T07:37:52Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8041#issuecomment-4761272940)

/assign kevin85421

- 2026-06-21T07:37:55Z · @kubernetes-prow assigned @kevin85421

### 2026-06-23T06:57:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8041#issuecomment-4776566992)

/remove-lifecycle stale
This is being actively worked on

- 2026-06-23T06:58:02Z · @kubernetes-prow labels: removed `lifecycle/stale`
- 2026-06-23T08:23:38Z · @kubernetes-prow closed this (completed)
