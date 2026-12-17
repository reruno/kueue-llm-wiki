---
kind: issue
number: 8042
title: "MultiKueue via ClusterProfile: Standardize credentials plugins distribution"
url: "https://github.com/kubernetes-sigs/kueue/issues/8042"
state: open
author: "hdp617"
author_association: CONTRIBUTOR
created: 2025-12-02T21:39:24Z
updated: 2026-12-16T17:23:49Z
closed: null
labels: ["kind/feature", "priority/important-soon", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: []
participants: ["corentone", "hdp617", "kannon92", "mimowo", "payjain", "qiujian16", "tenzen-y"]
mentioned: ["corentone", "hdp617", "kannon92", "knee-berts", "mimowo", "qiujian16", "tenzen-y", "zhang-xuebin"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 18
---

# Issue #8042: MultiKueue via ClusterProfile: Standardize credentials plugins distribution

## Description

**What would you like to be added**:
MultiKueue with ClusterProfile API requires a credentials plugin to be available to the kueue manager (see [KEP-5993](https://github.com/kubernetes/enhancements/blob/master/keps/sig-multicluster/5339-clusterprofile-plugin-credentials/README.md)). Currently, there is no standardized way to distribute these plugins. This enhancement request aims to standardize the method for distributing and making cloud-provider credential plugins available to the kueue manager.

#### Proposed Options

#### Option 1: Include the plugins in the Kueue Manager container image
* **Option 1A: Plugins Built and Managed by Kueue**. Plugins (e.g., for AWS, GCP, Azure) are compiled and included directly in the official Kueue manager container image, similar to [Argo CD](https://github.com/argoproj/argo-cd/tree/master/cmd/argocd-k8s-auth/commands).
    * **Pros:** Offers the best UX as it requires zero extra configuration from the user.
    * **Cons:** Introduces cloud-provider specific logic in kueue - this might be acceptable as there's prededence from Argo CD and the provider-specific logic is limited to auth.

* **Option 1B: Plugins Built and Managed by Customers**. Customers are responsible for compiling and building a custom Kueue manager image that includes their required credential plugins.
    * **Pros:** Keeps cloud-specific logic out of the main Kueue repository.
    * **Cons:** High friction for users, requiring them to maintain a custom build pipeline.

#### Option 2: Provide the plugins at run time
Plugins are provided at run time, typically via an **`initContainer`** that mounts them into the Kueue manager's volume.
 * **Pros:** Decouples the plugin lifecycle from the Kueue manager release cycle.
 * **Cons:** Adds complexity to the deployment manifest as it requires an `initContainer`, volume mounts, etc. It also requires maintaining container images for the plugins -  it would be useful to have the plugins hosted in a k8s repos and shared among multi-cluster toolings.

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-12-02T21:39:26Z · @hdp617 labels: added `kind/feature`

### 2025-12-02T21:40:40Z · @hdp617 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-3604082811)

cc @mimowo @zhang-xuebin @knee-berts

### 2025-12-03T07:47:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-3605513989)

I think both should be provided since hosting plugins for major cloud providers by the upstream Kueue controller-manager would be really useful. The cluster admin just installed kueue the same as today.

OTOH, I think that we should open an interface for on-prem or minor regional cloud providers.

At the first step, we can work for the major cloud providers (Google Cloud?).

> Plugins are provided at run time, typically via an initContainer that mounts them into the Kueue manager's volume.

I'm not familiar with the ClusterProfile mechanism, but can we host such a mechanism in another Pod? Because we have some of the extensible interfaces like JobFramework, AdmissionChecks, MKDispathcers which typically are implemented in another Por rather than upstream kueue-controller-manager.

### 2025-12-03T07:51:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-3605525829)

I have added a related topic to the agenda for the next wg-batch (Dec 4th). 

While I think it makes sense to provide the plugins along with Kueue for the ease of deployment, I would prefer not to need to compile or maintain them. Just use them as a dependency on the image built by some centralized repository for the plugins. This would also allow to deduplicate the implementations for the plugins with argo-cd. 

I think such plugins could be built and published as images by the https://github.com/kubernetes-sigs/cluster-inventory-api project, similarly is Kueue is publishing images.

### 2025-12-03T07:51:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-3605526098)

@kannon92 Could you share if we should implement Openshit dedicated credential mechanism for MultiKueue? Or does Openshit rely on any standardized credential mechanism?

### 2025-12-03T08:02:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-3605557542)

> I think such plugins could be built and published as images by the https://github.com/kubernetes-sigs/cluster-inventory-api project, similarly is Kueue is publishing images.

If cluster-inventory-api could manage plugins, it would be better, I think.

### 2025-12-04T14:26:31Z · @qiujian16 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-3612520143)

>I'm not familiar with the ClusterProfile mechanism, but can we host such a mechanism in another Pod? Because we have some of the extensible interfaces like JobFramework, AdmissionChecks, MKDispathcers which typically are implemented in another Por rather than upstream kueue-controller-manager

The required plugin is a bin that can be executed in kubeconfig. One way is to start a init container and copy the plugin binary to the volume that kueue manager can mount later. Or I think it is possible to directly mount image with plugin as volume today.

I remember the previous discussion on cluster-inventory-api is it will not maintain plugins for different vendors. But I think it worth a discussion to at least document how to use the plugin. cc @corentone

### 2025-12-04T15:16:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-3612742046)

Yes, I think it will be possible to mount the plugin directly using the `ImageVolume` feature which is going to be enabled by default in [1.35](https://github.com/kubernetes/kubernetes/blob/615ac0d2996f36fe4df7410e1168a8577e7045ba/pkg/features/kube_features.go#L1369)

### 2025-12-10T11:13:34Z · @corentone commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-3636581401)

I wasn't aware of the ImageVolume but this is a great suggestion. Thanks @mimowo 
That way the plugin can have its own lifecycle (and be separately open sourced) while avoiding configmap limitations!

Indeed, Cluster Inventory will not manage plugins. I think the different providers should publish images (I am [suggesting to make this the official way](https://kubernetes.slack.com/archives/C09R1PJR3/p1765364493560949) of mounting the plugins!).

For example, Google would publish an image that contains the necessary plugin. (We will likely have to provide a gcloud-free version of the plugin image or find a way for the plugin to use the volume-mounted gcloud instead of $PATH)

### 2025-12-11T13:11:21Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-3641860734)

https://github.com/kubernetes/enhancements/pull/5354

I'm not sure ImageVolume will support this anymore.

### 2025-12-11T13:27:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-3641933923)

> [kubernetes/enhancements#5354](https://github.com/kubernetes/enhancements/pull/5354)
> 
> I'm not sure ImageVolume will support this anymore.

AFAIK, the binary mounted via image volume could be executed. In the initial KEP, they were planning to enforce the `noexec` option. But, after some discussions, they decided to allow us to mount the OCI image as an exec option.

> 06-17-2025 KEP retargeting beta in v1.34, dropped noexec requirement

https://github.com/kubernetes/enhancements/blob/master/keps/sig-node/4639-oci-volume-source/README.md#implementation-history

### 2025-12-19T08:19:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-3674054928)

/area multikueue
/priority important-soon

- 2025-12-19T08:20:01Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-soon`
- 2026-01-09T12:24:05Z · @mimowo referenced in PR [#8390](https://github.com/kubernetes-sigs/kueue/pull/8390)
- 2026-03-19T08:44:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-4088640964)
- 2026-03-19T08:44:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T08:59:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-4088713484)

/remove-lifecycle stale

- 2026-03-19T08:59:59Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-06-17T09:12:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-4728013125)
- 2026-06-17T09:12:33Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-06-17T09:26:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-4728125470)

/remove-lifecycle stale

- 2026-06-17T09:26:21Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-10-20T13:50:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-6292430866)
- 2026-10-20T13:50:19Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-19T14:39:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-7012329843)
- 2026-11-19T14:40:01Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-12-16T17:02:11Z · @payjain commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8042#issuecomment-7778940735)

Here's a summary of where this stands, to check what is left before I propose a PR.

**What the discussion settled on (Dec 2025)**
- Kueue shouldn't compile or maintain plugins; it should use images built elsewhere (@mimowo). @tenzen-y first suggested shipping plugins for the major clouds, then agreed it would be better if cluster-inventory-api managed them.
- cluster-inventory-api won't manage vendor plugins. Each provider publishes its own plugin image (@corentone, @qiujian16).
- Plugins are mounted at run time, either with an init container or with an image volume. The `noexec` concern about image volumes was dropped in KEP-4639 (@tenzen-y).

**What exists today (at db45dea75)**
- The setup guide documents three ways to provide a plugin: an init container, an image volume on Kubernetes 1.35+, and a custom manager image ([setup_multikueue.md#L311-L394](https://github.com/kubernetes-sigs/kueue/blob/db45dea75cf111cdbadedb98326109bf0ad32d28/site/content/en/docs/tasks/manage/setup_multikueue.md#L311-L394)).
- The Helm chart has no way to add volumes, volume mounts or init containers to the controller manager. Its `volumes` and `volumeMounts` are fixed in the template ([manager.yaml#L95-L111](https://github.com/kubernetes-sigs/kueue/blob/db45dea75cf111cdbadedb98326109bf0ad32d28/charts/kueue/templates/manager/manager.yaml#L95-L111), [manager.yaml#L136](https://github.com/kubernetes-sigs/kueue/blob/db45dea75cf111cdbadedb98326109bf0ad32d28/charts/kueue/templates/manager/manager.yaml#L136)), so Helm users can't follow the guide without post-rendering or patching the Deployment. I checked this with `helm template` (Helm v4.1.1) at that commit: passing `extraVolumes`, `volumes`, `initContainers` or `extraVolumeMounts` values leaves the manager Deployment unchanged.

**Proposal:** add optional `controllerManager.manager.extraVolumeMounts`, `controllerManager.extraVolumes` and `controllerManager.initContainers` values, all empty by default so the rendered chart is unchanged. Include Helm unit tests and a Helm example in the setup guide.

**Questions**
- Would that close this issue? Or do you still want a design doc here, for example a recommended plugin image layout and mount path that providers should follow?
- Should the chart instead have a dedicated value for ClusterProfile plugins, such as a list of plugin images that the chart turns into image volumes?

cc @hdp617
