---
kind: issue
number: 3822
title: "Support KubeRay in MultiKueue via managedBy"
url: "https://github.com/kubernetes-sigs/kueue/issues/3822"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-12T09:15:26Z
updated: 2025-04-16T11:48:32Z
closed: 2025-04-16T11:48:30Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["andrewsykim", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["andrewsykim", "mbobrovskyi", "mimowo", "mszadkow", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4568]
reactions: 0
comments: 27
---

# Issue #3822: Support KubeRay in MultiKueue via managedBy

## Description

**What would you like to be added**:

Support for KubeRay via managedBy in MultiKueue.

The relevant support for the managedBy field has been recently merged in KubeRay, see https://github.com/ray-project/kuberay/issues/2544, and will be released most likely in 1.3.
Until then we can use the main branch of kuberay in Kueue to test it all works. Once KubeRay is released we can switch to the released version and merge to Kueue.

**Why is this needed**:

Support of KubeRay via managedBy in MultiKueue, allowing for:
- ease of setup where full KubeRay can be installed on the management cluster (not just CRDs)
- hybrid deployments, where some RayJobs are executed via MultiKueue and some locally on the management cluster

## Timeline

- 2024-12-12T09:15:26Z · @mimowo labels: added `kind/feature`

### 2024-12-12T09:15:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2538302890)

/assign @mszadkow 

cc @mbobrovskyi @andrewsykim @mwielgus @mwysokin

- 2024-12-12T09:16:01Z · @k8s-ci-robot assigned @mszadkow

### 2024-12-13T10:06:52Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2541067601)

This ticket requires to first provide RayJob and RayCluster Multikueue adapter and setup e2e tests,
as we don't have them yet.
First PR will be about adapter and multikueue e2e tests with ray-operator v1.2.2- no managedBy yet, as this requires `latest`.
Second PR will be the attempt to work with ray-operator `latest` and use of managedBy.

### 2024-12-13T10:18:16Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2541094591)

sgtm, we can start with tests using 1.2.2 but without managedBy field and merge it as a starter. Or alternatively already use latest (main) of KubeRay just for testing purposes - we will merge once KubeRay is released.

### 2024-12-18T12:37:18Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2551216808)

Another problem that I have right now is that Kuberay clusters startup time is huge for e2e tests.
It's about 5 minutes, maybe it's due to requirement to use rayproject image, but setting anything else as image results in job to stall at initialisation.
Normally we use `sleep` image just to call anything, but it won't work with ray cluster.

### 2024-12-18T12:55:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2551253960)

Ok, in that case we may need to have a separate CI for Ray. 

However, let me first understand what you exactly mean by "cluster startup time" - is this the installation of the KubeRay, or time to run the first RayJob? Does it also take long to run follow-up Jobs?

Also, please make sure you are rebased against the main branch, because recently we increased CPU limits for Kueue to 2000m which might be relevant here too.

### 2024-12-18T15:08:07Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2551569506)

> Normally we use sleep image just to call anything, but it won't work with ray cluster.

It may be possible to construct a dummy RayCluster that just calls `sleep` with a lighter image, but I haven't tried this myself. Assuming the start-up time issue is due to pulling the default Ray images

### 2024-12-18T15:19:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2551596914)

thank you @andrewsykim for the suggestion. @mszadkow can we try that? maybe you already did and hit some complications?

### 2024-12-19T07:40:15Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2552981929)

Well I have tried to load the image up-front to the test cluster (kind), but then I had space limitation issues, at least locally.
Will have to verify what happens in CI.
@andrewsykim did you mean I could build lighter version of `rayproject/ray` ?

- 2024-12-19T10:53:07Z · @mszadkow referenced in PR [#3892](https://github.com/kubernetes-sigs/kueue/pull/3892)

### 2024-12-20T02:25:06Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2556135352)

> @andrewsykim did you mean I could build lighter version of rayproject/ray ?

No, when you constuct a RayJob or RayCluster, you can pass arbitrary images for the Head and Worker pods. So you can try using much smaller images used in other tests that just need to run `sleep`.

### 2024-12-23T15:26:59Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2559901258)

I found a way to run other type of image, just with bash and calling sleep.
However it seems that kuberay overrides KUBERAY_GEN_RAY_START_CMD and never mind what I put there it's ` ray start --head  --dashboard-host=0.0.0.0  --metrics-export-port=8080  --block  --dashboard-agent-listen-port=52365`.
Then I would have to install ray to the docker...
Let's first go with `rayproject` image

- 2025-01-09T08:33:41Z · @mszadkow referenced in PR [#3949](https://github.com/kubernetes-sigs/kueue/pull/3949)
- 2025-01-11T14:50:47Z · @mszadkow referenced in PR [#3959](https://github.com/kubernetes-sigs/kueue/pull/3959)
- 2025-01-16T13:17:47Z · @mszadkow referenced in PR [#3986](https://github.com/kubernetes-sigs/kueue/pull/3986)

### 2025-02-05T12:05:23Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2636546086)

I think, I will start early integration of v1.3.0-rc.0 within days
https://github.com/ray-project/kuberay/releases/tag/v1.3.0-rc.0
quay.io/kuberay/operator:v1.3.0-rc.0

### 2025-02-07T09:14:28Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2642373610)

@andrewsykim @mimowo 
I have encountered an issue with kuberay v1.3.0-rc.0 upgrade.

Kuberay has [k8s.io/component-base](http://k8s.io/component-base) v0.29.6
Kueue has [k8s.io/component-base](http://k8s.io/component-base) v0.32.1

There is a small change that affect us https://github.com/kubernetes/component-base/blob/264c1fd30132a3b36b7588e50ac54eb0ff75f26a/featuregate/testing/feature_gate.go#L47
this function now returns nothing, while before it returned a cleanup function.

This result in:
vendor/github.com/ray-project/kuberay/ray-operator/pkg/features/features.go:40:9: featuregatetesting.SetFeatureGateDuringTest(tb, utilfeature.DefaultFeatureGate, f, value) (no value) used as value
make: *** [build] Error 1

Question remains if it's ok to upgrade Kuberay's component base to v0.32.1 for 1.3.0 release?

### 2025-02-07T16:32:03Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2643417099)

No objections to upgrade component base to v0.32.1 -- do you mind opening a PR for that?

### 2025-02-07T22:43:32Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2644264231)

I am in the process of doing that, though I am afraid it won't just this package.
But let's see the results first ;)

### 2025-02-17T10:57:29Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2662756413)

@andrewsykim @mimowo 
After lengthy battle here is the PR: https://github.com/ray-project/kuberay/pull/3004

- 2025-02-17T11:37:54Z · @mszadkow referenced in kuberay-project/kuberay PR [#3004](https://github.com/kuberay-project/kuberay/pull/3004)

### 2025-02-17T14:37:16Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2663313503)

@andrewsykim is there any slack channel on `kubernetes.slack.com` dedicated to kuberay?
I only found dedicated workspace: https://github.com/ray-project/kuberay/issues/1059

### 2025-03-07T20:31:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2707388526)

> [@andrewsykim](https://github.com/andrewsykim) is there any slack channel on `kubernetes.slack.com` dedicated to kuberay? I only found dedicated workspace: [ray-project/kuberay#1059](https://github.com/ray-project/kuberay/issues/1059)

IIUC, Ray slack is only ray.slack.com

- 2025-03-10T10:38:15Z · @mimowo referenced in issue [#4249](https://github.com/kubernetes-sigs/kueue/issues/4249)

### 2025-03-12T13:28:21Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2717889066)

@mimowo @tenzen-y @andrewsykim 
I have tested locally that [kuberay release-1.3 with backport](https://github.com/ray-project/kuberay/pull/3163) works with Kueue.
I even run MultiKueue e2e tests with managedBy and kuberay-operator running on manager cluster and it passes, thus I think it is safe to proceed whenever Kuberay releases next 1.3.X version.

- 2025-03-12T14:43:43Z · @mszadkow referenced in PR [#4568](https://github.com/kubernetes-sigs/kueue/pull/4568)

### 2025-03-12T22:21:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2719257728)

> [@mimowo](https://github.com/mimowo) [@tenzen-y](https://github.com/tenzen-y) [@andrewsykim](https://github.com/andrewsykim) I have tested locally that [kuberay release-1.3 with backport](https://github.com/ray-project/kuberay/pull/3163) works with Kueue. I even run MultiKueue e2e tests with managedBy and kuberay-operator running on manager cluster and it passes, thus I think it is safe to proceed whenever Kuberay releases next 1.3.X version.

Thank you for your effort!

- 2025-03-18T14:09:56Z · @k8s-ci-robot closed this (completed)

### 2025-03-18T14:12:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2733406446)

/reopen
this is not done yet, only KubeRay is bumped so far. which is the prerequisite

- 2025-03-18T14:12:08Z · @k8s-ci-robot reopened this
- 2025-03-18T14:12:09Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2733406968)
- 2025-03-18T15:17:24Z · @mszadkow referenced in PR [#4675](https://github.com/kubernetes-sigs/kueue/pull/4675)
- 2025-03-18T15:50:14Z · @mszadkow referenced in PR [#4677](https://github.com/kubernetes-sigs/kueue/pull/4677)

### 2025-03-18T15:51:02Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2733772285)

This https://github.com/kubernetes-sigs/kueue/pull/4677 should conclude the task.

### 2025-03-18T15:58:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2733804109)

We ahould also follow up with docs update. but this can be post release

### 2025-03-19T10:31:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2736091668)

/release-note-edit
```release-note
Support KubeRay (RayJob and RayCluster integrations) in MultiKueue via managedBy. 
This allows using the integrations and installing the KubeRay operator on the management cluster.
```

- 2025-03-19T11:55:27Z · @mszadkow referenced in PR [#4686](https://github.com/kubernetes-sigs/kueue/pull/4686)

### 2025-04-03T11:38:56Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2775479451)

@mimowo Docs have beed updated - https://github.com/kubernetes-sigs/kueue/pull/4686.
Are there any other places to be updated or we could close this one?

### 2025-04-16T11:48:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2809330402)

/close

- 2025-04-16T11:48:30Z · @k8s-ci-robot closed this (completed)
- 2025-04-16T11:48:31Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3822#issuecomment-2809330598)
