---
kind: issue
number: 6117
title: "Make MultiKueue Admission Check Controller Reusable by External Frameworks"
url: "https://github.com/kubernetes-sigs/kueue/issues/6117"
state: open
author: gbenhaim
author_association: NONE
created: 2025-07-21T13:04:39Z
updated: 2026-12-16T19:18:39Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "area/multikueue"]
milestone: null
assignees: []
participants: ["gbenhaim", "khrm", "mimowo", "payjain", "ravisantoshgudimetla", "wongma7"]
mentioned: ["gbenhaim", "ivnovakov", "mbobrovskyi", "mimowo", "ravisantoshgudimetla", "reruno", "tenzen-y", "wongma7"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 22
---

# Issue #6117: Make MultiKueue Admission Check Controller Reusable by External Frameworks

## Description

#### Make MultiKueue Admission Check Controller Reusable by External Frameworks

**What would you like to be added**:

Enable external frameworks to run their own multikueue admission check controllers by making the multikueue implementation in Kueue reusable and configurable, similar to how the job framework pattern allows external frameworks to integrate with Kueue.

The proposed enhancement includes:

1. **Configurable Controller Name**: Make the hardcoded `MultiKueueControllerName` (`"kueue.x-k8s.io/multikueue"`) configurable in the multikueue admission check controller, allowing external frameworks to use their own controller names.

2. **Reusable MultiKueue Package**: Expose the multikueue implementation as a reusable library that external frameworks can import and configure with their own parameters.

3. **Enhanced Setup Options**: Extend the `SetupControllers` function to accept additional configuration options, including:
   - Custom controller name for admission check filtering
   - Framework-specific origin labels

4. **Framework Integration Pattern**: Provide a clear pattern for external frameworks to integrate multikueue functionality, similar to the existing job framework integration pattern.

**Why is this needed**:

Currently, the multikueue admission check controller is hardcoded to only handle admission checks with the controller name `"kueue.x-k8s.io/multikueue"`. This prevents external frameworks from reusing the valuable multikueue functionality for their own workloads.

**Current Limitation**: 
In `/pkg/controller/admissionchecks/multikueue/admissioncheck.go:65`, the controller has a hardcoded check:
```go
if err := a.client.Get(ctx, req.NamespacedName, ac); err != nil || ac.Spec.ControllerName != kueue.MultiKueueControllerName {
    return reconcile.Result{}, client.IgnoreNotFound(err)
}
```

This prevents external frameworks from creating their own multikueue-based admission checks by
reusing the code from the Kueue repository.

**Use Cases**:

**Third-party Integrations**: External job orchestration frameworks (like Tekton, Argo Workflows, Jenkins X, etc.) want to provide multikueue capabilities to their users.

**Benefits**:

1. **Reusability**: External frameworks can reuse Kueue's proven multikueue implementation without reimplementing the complex cross-cluster coordination logic.

2. **Consistency**: All frameworks benefit from the same battle-tested multikueue code, ensuring consistent behavior across different workload types.

3. **Maintenance**: Bug fixes and improvements in the core multikueue implementation automatically benefit all frameworks using it.

4. **Innovation**: External frameworks can focus on their domain-specific features while leveraging Kueue's multikueue capabilities.

## Timeline

- 2025-07-21T13:04:41Z · @gbenhaim labels: added `kind/feature`
- 2025-07-21T13:07:51Z · @gbenhaim referenced in PR [#5981](https://github.com/kubernetes-sigs/kueue/pull/5981)

### 2025-07-21T16:03:55Z · @khrm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3097360917)

In external jobframework approach, there's no communication between external controller and kueue. Both work independently.  But if we go with this idea, we need a way to communicate with our workload. We need a way to convey what to copy from manager to worker and back. Unless, you want to implement that also. If so, then you are just recreating the whole MultiKueue ACC.

Is my understanding correct or am I missing something?

### 2025-07-21T16:05:06Z · @khrm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3097364673)

Or do you want to be able to just copy workload, but offloading the syncing of  jobs to other controllers? That's another way.

### 2025-07-21T18:09:04Z · @gbenhaim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3097887049)

> In external jobframework approach, there's no communication between external controller and kueue. Both work independently. But if we go with this idea, we need a way to communicate with our workload. 

what do you mean commuincate with a workload? a workload is reconciled by the ACC. 

> We need a way to convey what to copy from manager to worker and back. Unless, you want to implement that also. If so, then you are just recreating the whole MultiKueue ACC.

When you are saying recreated what do you mean?
I'm asking because what I suggest can be seen as replicating the MultiKueue ACC, but I also suggest to make its code available to other to import, so there is not code duplication.

### 2025-07-21T18:31:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3097945583)

Ideally, I would like to have a design where the AC is decoupled from Job createtion and syncing. So there is only one MultiKueue admission check, and it orchestrates the prebuilt workloads. Once a prebuilt workload is admitted to one of the worker clusters then a external controller would create the actual Job copy and will sync its status.

### 2025-08-09T19:33:23Z · @ravisantoshgudimetla commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3172054806)

> Ideally, I would like to have a design where the AC is decoupled from Job createtion and syncing. So there is only one MultiKueue admission check, and it orchestrates the prebuilt workloads. Once a prebuilt workload is admitted to one of the worker clusters then a external controller would create the actual Job copy and will sync its status.

This architecture might also help external controllers to use the cluster chosen by multi-kueue admission and sync the workloads there. I believe that is what you are alluding to as well

### 2025-08-11T06:59:12Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3173485120)

> > Ideally, I would like to have a design where the AC is decoupled from Job createtion and syncing. So there is only one MultiKueue admission check, and it orchestrates the prebuilt workloads. Once a prebuilt workload is admitted to one of the worker clusters then a external controller would create the actual Job copy and will sync its status.
> 
> This architecture might also help external controllers to use the cluster chosen by multi-kueue admission and sync the workloads there. I believe that is what you are alluding to as well

Yes, the idea was that the MultiKueue AC creates the prebuilt-workloads and does dispatching. Once the cluster is selected (now status.clusterName), then the external controller supplied by the user would sync it. I think avoiding maintaining a separate external AC for MultiKueue is a big gain for users, for example to ease debugging.

Now, one complication I didn't foresee is that the external Job controller would still need to read and respect the secret, and so it would be reading Kueue configuration, which is extra dev cost for users. Thus, I like https://github.com/kubernetes-sigs/kueue/pull/5981, it enables MK support for simple jobs with just a couple of lines of ConfigMap yaml. We may still consider refactoring long term, but given the simplicity of the proposal, I'm good with it as the first step.

### 2025-08-20T06:42:33Z · @ravisantoshgudimetla commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3204405579)

> I didn't foresee is that the external Job controller would still need to read and respect the secret, and so it would be reading Kueue configuration, which is extra dev cost for users. 

Just to be clear, I built a downstream controller which can create workload object in the manager cluster and then syncs the CR in the workload cluster, which I feel seems reasonable. I had to relax the restriction on admission controller to accept unknown CRDs, I was thinking of having a field in the externalFramework in kueue config(which says `disableSyncing: true` or vice-versa) and let the external controller handling it. Slowly, we can make this field default. This way multi-kueue just does the cluster selection and let the external entity(controller) deal with syncing. It can help moving the syncing from push based model to pull based if wanted at a later stage.

### 2025-08-20T07:34:21Z · @gbenhaim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3204601181)

> > I didn't foresee is that the external Job controller would still need to read and respect the secret, and so it would be reading Kueue configuration, which is extra dev cost for users.
> 
> Just to be clear, I built a downstream controller which can create workload object in the manager cluster and then syncs the CR in the workload cluster, which I feel seems reasonable. I had to relax the restriction on admission controller to accept unknown CRDs, I was thinking of having a field in the externalFramework in kueue config(which says `disableSyncing: true` or vice-versa) and let the external controller handling it. Slowly, we can make this field default. This way multi-kueue just does the cluster selection and let the external entity(controller) deal with syncing. It can help moving the syncing from push based model to pull based if wanted at a later stage.

Did you reuse any of the multikueue code from this repo? If so how did you overcome the hard coded name of the admission check controller /pkg/controller/admissionchecks/multikueue/admissioncheck.go:65 ?

### 2025-08-20T14:33:43Z · @ravisantoshgudimetla commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3206680491)

> Did you reuse any of the multikueue code from this repo? If so how did you overcome the hard coded name of the admission check controller /pkg/controller/admissionchecks/multikueue/admissioncheck.go:65 ?

Forked kueue and modified the admission controller. This is what I meant by:
```
I had to relax the restriction on admission controller to accept unknown CRDs, 
```

### 2025-08-22T12:50:53Z · @gbenhaim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3214276631)

Related to https://github.com/kubernetes-sigs/kueue/pull/2458

### 2025-08-27T05:03:48Z · @ravisantoshgudimetla commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3226744980)

Coming back to the discussion, how do you all feel about the MK having a  `disableSyncing: true ` field through which syncing can be disabled?

### 2025-10-14T23:59:57Z · @wongma7 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3404019550)

> Thus, I like https://github.com/kubernetes-sigs/kueue/pull/5981, it enables MK support for simple jobs with just a couple of lines of ConfigMap yaml. We may still consider refactoring long term, but given the simplicity of the proposal, I'm good with it as the first step.

Now that the generic adapter #5981 has merged, for next steps WDYT about extending its config to satisfy the use-case described here? Basically I would like to leverage the generic adapter for Workload copying & admission while delegating Job creation & syncing to my external controller.

The initial generic adapter doesn't work for my particular CRD because the CRD doesn't have spec.managedBy nor status subresource (and the CRD is basically impossible for me to change). So for the moment I am maintaining a fork of kueue with my own MultiKueueAdapter implementation. I think the gap could mostly be closed with two config options:

1. `disableSyncing` boolean (as proposed above) in MultiKueueExternalFramework https://github.com/kubernetes-sigs/kueue/blob/v0.14.1/apis/config/v1beta1/configuration_types.go#L291 so that `SyncJob/DeleteRemoteObject`MultiKueueAdapter responsibilities can be skipped & delegated to an external controller. In my case I would rather write & maintain an external controller with this set true than maintain a kueue fork, even if there is no library or support by kueue to help with the dev cost.
2. `managedByKueue` boolean in MultiKueueExternalFramework so that `IsJobManagedByKueue` can be determined in absence of a spec.managedBy field. In my case I am simply not going to run the CRD job controller in the manager cluster so I want to be able to default managed by kueue to `true` instead of throwing an error.

### 2025-10-15T14:35:02Z · @ravisantoshgudimetla commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3406775580)

There was discussion around it on slack as well: https://kubernetes.slack.com/archives/C032ZE66A2X/p1757427606615429?thread_ts=1755181736.825669&cid=C032ZE66A2X

### 2025-10-15T14:40:52Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3406804288)

Yes, we are open to the follow up extending MK for external controllers. This requires a KEP update. I think one idea we discussed in the past was to introduce a new `controllerType: External` (assuming the current default would be `controllerType: Generic`), then it would assume "disable defaulting", and "not managed by kueue". 

cc @tenzen-y 

I would suggest extending this KEP https://github.com/kubernetes-sigs/kueue/pull/5981, along with the user-story and "design details".

### 2025-12-19T08:25:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-3674074241)

/area multikueue
/priority important-longterm

- 2025-12-19T08:25:41Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`
- 2026-03-19T08:44:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-4088641290)
- 2026-03-19T08:44:27Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T09:13:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-4273308889)
- 2026-04-18T09:13:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-12-11T16:22:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-7627031904)

/remove-lifecycle rotten

- 2026-12-11T16:22:08Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-12-11T17:10:25Z · @mimowo referenced in issue [#20918](https://github.com/kubernetes-sigs/kueue/issues/20918)

### 2026-12-16T17:42:09Z · @payjain commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-7780094360)

Following up on @mimowo's direction in this thread. In July 2025: keep one MultiKueue admission check and let an external controller create and sync the job. In October 2025: do it as a KEP update with a `controllerType: External` mode. Here is where that stands on main (`279a7f443`):

- The design is written down but deferred. KEP-2349 has it as Alternative 5, "Configurable Controller Type for External Frameworks", deferred "to simplify the initial implementation" and to be "revisited in the future if there is a strong demand" ([README.md#L215-L256](https://github.com/kubernetes-sigs/kueue/blob/279a7f4432725e79cf711692652b93c6dfaccc11/keps/2349-multikueue-external-custom-job-support/README.md#L215-L256)). Re-evaluating it is listed under Beta ([#L162-L168](https://github.com/kubernetes-sigs/kueue/blob/279a7f4432725e79cf711692652b93c6dfaccc11/keps/2349-multikueue-external-custom-job-support/README.md#L162-L168)), and Beta graduated on 2025-11-11 without revisiting it; the Beta PR #7669 doesn't discuss it ([#L180](https://github.com/kubernetes-sigs/kueue/blob/279a7f4432725e79cf711692652b93c6dfaccc11/keps/2349-multikueue-external-custom-job-support/README.md#L180)).
- `MultiKueueExternalFramework` still has only `Name` ([configuration_types.go#L441-L446](https://github.com/kubernetes-sigs/kueue/blob/279a7f4432725e79cf711692652b93c6dfaccc11/apis/config/v1beta2/configuration_types.go#L441-L446)).
- The generic adapter always creates the job on the worker and copies `status` back through the status subresource ([adapter.go#L83-L150](https://github.com/kubernetes-sigs/kueue/blob/279a7f4432725e79cf711692652b93c6dfaccc11/pkg/controller/admissionchecks/multikueue/externalframeworks/adapter.go#L83-L150)). It also requires `.spec.managedBy` ([#L206-L213](https://github.com/kubernetes-sigs/kueue/blob/279a7f4432725e79cf711692652b93c6dfaccc11/pkg/controller/admissionchecks/multikueue/externalframeworks/adapter.go#L206-L213)). A CRD without that field is reported as not managed, which the existing unit test asserts ([adapter_test.go#L81-L90](https://github.com/kubernetes-sigs/kueue/blob/279a7f4432725e79cf711692652b93c6dfaccc11/pkg/controller/admissionchecks/multikueue/externalframeworks/adapter_test.go#L81-L90); `go test ./pkg/controller/admissionchecks/multikueue/externalframeworks/` passes on main). That is the case @wongma7 described for a CRD without `spec.managedBy` or a status subresource.
- I found no open or closed PR for this KEP update.

Besides the original request from @gbenhaim, @ravisantoshgudimetla wrote "Forked kueue and modified the admission controller" (Aug 2025), and @wongma7 wrote they are "maintaining a fork of kueue with my own MultiKueueAdapter implementation" (Oct 2025), both because of this gap. That looks like the "strong demand" the KEP asked for.

@ravisantoshgudimetla @wongma7, are either of you planning to write the KEP-2349 update? If not, I'd like to draft it. It would move Alternative 5 into the proposal and cover user stories from this thread.

One question for @mimowo and @tenzen-y: should the update also cover @wongma7's second point, deciding "managed by Kueue" without a `spec.managedBy` field? Or should it stay limited to `controllerType: External`?

### 2026-12-16T18:26:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-7781329590)

cc @reruno @ivnovakov @mbobrovskyi

### 2026-12-16T18:29:22Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-7781403636)

> One question for @mimowo and @tenzen-y: should the update also cover @wongma7's second point, deciding "managed by Kueue" without a spec.managedBy field? Or should it stay limited to controllerType: External?

I would prefer to use the ` controllerType: External` as the main solution. This is where we settled eventually after brainstorming multiple ideas. If nothing has changes I think this is the right approach. Hope it can cover @wongma7 case too, because this is the most flexible design AFAIk (from those considered so far).

- 2026-12-16T19:17:37Z · @payjain referenced in PR [#21304](https://github.com/kubernetes-sigs/kueue/pull/21304)

### 2026-12-16T19:17:52Z · @payjain commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6117#issuecomment-7782739184)

Thanks @mimowo. I've drafted the KEP-2349 update with `controllerType: External` as the main solution, written so it also covers @wongma7's case (no `spec.managedBy`, no status subresource): #21304. Three open questions are listed in the PR description.
