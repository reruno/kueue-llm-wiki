---
kind: issue
number: 3540
title: "Add option to disable strict pod spec validation"
url: "https://github.com/kubernetes-sigs/kueue/issues/3540"
state: closed
state_reason: completed
author: "LucasZanellaMBTI"
author_association: NONE
created: 2024-11-15T08:34:20Z
updated: 2025-11-18T11:41:24Z
closed: 2025-10-30T07:58:03Z
labels: ["kind/bug", "kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["bd-hhause", "hy00nc", "LucasZanellaMBTI", "mbobrovskyi", "mimowo", "mwysokin", "tenzen-y", "vladimirtxrx"]
mentioned: ["bd-hhause", "lucaszanellambti", "mbobrovskyi", "mimowo", "mszadkow", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7425]
reactions: 0
comments: 41
---

# Issue #3540: Add option to disable strict pod spec validation

## Description

**What would you like to be added**:

We would need to influence strictness level of Pod spec validation.

**Why is this needed**:

It turned out Kueue validates Pod spec differently compared to plain K8s.
In our case workloads have been blocked due to env vars being duplicated in Pod spec.
Because there are many components involved regarding pod spec creation and manipulation
we cannot guarantee env var keys to be unique.

Plain K8s wouldn't complain about duplicated env vars. This is why we think it would be helpful
to offer more control on Kueue's validation mechanism.

This could also be relevant to resource types other than Pods.

Log of kueue controller `v0.8.1`:
``` json
 {
    "level": "error",
    "ts": "2024-11-14T17:56:56.563529963Z",
    "caller": "controller/controller.go:329",
    "msg": "Reconcilererror",
    "controller": "v1_pod",
    "namespace": "",
    "name": "",
    "reconcileID": "",
    "error": "Workload.kueue.x-k8s.io\"pod-reproduce-env-bug-o5ymx1-n0-0-24899\"isinvalid:spec.podSets[0].template.spec.containers[0].env[2]:Duplicatevalue:map[string]interface{},{\"name\":\"DUPLICATE_ENV\"},",
    "stacktrace": "sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:329\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:266\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Start.func2.2\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:227"
  }
```

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

<sub>Lucas Zanella [lucas.zanella@mercedes-benz.com](mailto:lucas.zanella@mercedes-benz.com), Mercedes-Benz Tech Innovation GmbH, [imprint](https://github.com/mercedes-benz/foss/blob/master/PROVIDER_INFORMATION.md)</sub>

## Timeline

- 2024-11-15T08:34:20Z · @LucasZanellaMBTI labels: added `kind/feature`

### 2024-11-15T09:50:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-2478386942)

I believe this is not about Kueue validation but the underlying bug in SSA which prevents updates when fields are duplicated. For reference: https://github.com/kubernetes/kubernetes/issues/113482.

Given the bug for SSA exists for 2 years now I think it is unlikely this will be resolved soon, so I would suggest to consider withdrawing from SSA in Kueue. This is what we did for PodFailurePolicy in the core k8s: https://github.com/kubernetes/kubernetes/pull/121103.

I guess we could maintain two modes in Kueue behind a feature gate like `UseSSAForWorkload`, in case someone needs it. WDYT @tenzen-y ?

- 2024-11-15T09:54:11Z · @mimowo referenced in kubernetes/kubernetes issue [#113482](https://github.com/kubernetes/kubernetes/issues/113482)

### 2024-11-18T06:28:05Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-2482061695)

> I believe this is not about Kueue validation but the underlying bug in SSA which prevents updates when fields are duplicated. For reference: [kubernetes/kubernetes#113482](https://github.com/kubernetes/kubernetes/issues/113482).
> 
> Given the bug for SSA exists for 2 years now I think it is unlikely this will be resolved soon, so I would suggest to consider withdrawing from SSA in Kueue. This is what we did for PodFailurePolicy in the core k8s: [kubernetes/kubernetes#121103](https://github.com/kubernetes/kubernetes/pull/121103).
> 
> I guess we could maintain two modes in Kueue behind a feature gate like `UseSSAForWorkload`, in case someone needs it. WDYT @tenzen-y ?

The problem occurs when creating the workload, but not when patching it.

https://github.com/kubernetes-sigs/kueue/blob/30da29361a6fc95ade0a4350b97494394d30b0b9/pkg/controller/jobframework/reconciler.go#L1050-L1052

### 2024-11-18T06:47:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-2482089576)

@mbobrovskyi can you check which layer rejects the creation? Is this validation in Kueue? If validation if Kueue I suppose it might have been added to prevent later failures due to SSA for patches.

### 2024-11-18T06:49:21Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-2482092144)

> @mbobrovskyi can you check which layer rejects the creation? Is this validation in Kueue?

No, it looks like k8s validation.

### 2024-11-18T06:55:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-2482101285)

Interesting, the error message in the description is from `controller/controller.go:329`, and the message contains `Workload.kueue.x-k8s.io\"pod-reproduce-env-bug-o5ymx1-n0-0-24899`, which suggests that the object already exists.

### 2024-11-18T06:57:31Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-2482103767)

I tried with creation. But I believe we have the same issue with update.

```
{"level":"Level(-2)","ts":"2024-11-18T05:35:30.888806634Z","caller":"jobframework/reconciler.go:332","msg":"Reconciling Job","controller":"v1_pod","namespace":"default","name":"kueue-sleep-bswbh","reconcileID":"541c2f22-019a-4285-a710-5a7f28c0c0ba","job":"default/kueue-sleep-bswbh","gvk":"/v1, Kind=Pod"}
{"level":"error","ts":"2024-11-18T05:35:30.902655051Z","caller":"jobframework/reconciler.go:410","msg":"Handling job with no workload","controller":"v1_pod","namespace":"default","name":"kueue-sleep-bswbh","reconcileID":"541c2f22-019a-4285-a710-5a7f28c0c0ba","job":"default/kueue-sleep-bswbh","gvk":"/v1, Kind=Pod","error":"Workload.kueue.x-k8s.io \"pod-kueue-sleep-bswbh-cb334\" is invalid: spec.podSets[0].template.spec.containers[0].env[1]: Duplicate value: map[string]interface {}{\"name\":\"DUPLICATE\"}","stacktrace":"sigs.k8s.io/kueue/pkg/controller/jobframework.(*JobReconciler).ReconcileGenericJob\n\t/workspace/pkg/controller/jobframework/reconciler.go:410\nsigs.k8s.io/kueue/pkg/controller/jobs/pod.(*Reconciler).Reconcile\n\t/workspace/pkg/controller/jobs/pod/pod_controller.go:123\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Reconcile\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:116\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:303\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:263\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func2.2\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:224"}
{"level":"error","ts":"2024-11-18T05:35:30.902756843Z","caller":"controller/controller.go:316","msg":"Reconciler error","controller":"v1_pod","namespace":"default","name":"kueue-sleep-bswbh","reconcileID":"541c2f22-019a-4285-a710-5a7f28c0c0ba","error":"Workload.kueue.x-k8s.io \"pod-kueue-sleep-bswbh-cb334\" is invalid: spec.podSets[0].template.spec.containers[0].env[1]: Duplicate value: map[string]interface {}{\"name\":\"DUPLICATE\"}","stacktrace":"sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:316\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:263\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func2.2\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:224"}
```

### 2025-02-07T23:59:48Z · @hy00nc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-2644347348)

Hi @mimowo , do we have any updates on this? I'm facing the same issue on pod creation and this is blocking Kueue from creating a Workload from a pod making it stuck in scheduling gated without any related events.

It is hard to notice why the pod is not scheduled unless users are familiar with Kueue and look into controller logs. I'd really appreciate if we can get some enhancement on this part.

### 2025-02-08T14:59:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-2645756039)

> I believe this is not about Kueue validation but the underlying bug in SSA which prevents updates when fields are duplicated. For reference: [kubernetes/kubernetes#113482](https://github.com/kubernetes/kubernetes/issues/113482).
> 
> Given the bug for SSA exists for 2 years now I think it is unlikely this will be resolved soon, so I would suggest to consider withdrawing from SSA in Kueue. This is what we did for PodFailurePolicy in the core k8s: [kubernetes/kubernetes#121103](https://github.com/kubernetes/kubernetes/pull/121103).
> 
> I guess we could maintain two modes in Kueue behind a feature gate like `UseSSAForWorkload`, in case someone needs it. WDYT [@tenzen-y](https://github.com/tenzen-y) ?

As I confirmed the duplicated map keys (ports, envs, and so on), I still face the same issue in v1.32 cluster as well.
But, as we can see https://github.com/kubernetes/kubernetes/issues/113482, this issue seems not to be resolved.

So, I agree with introducing `UseSSAForWorkload` feature gate. After the root cause is fixed in core kube, we can delete the `UseSSAForWorkload`. I honestly think we should not use the duplicated keys in those fields.

But, I think `UseSSAForWorkoad` could be helpful to mitigate this issue immediately, then provide the improvement period in their production cluster. @mimowo Any thoughts?

Note that `UseSSAForWorkload` should always be enabled by default.

- 2025-05-09T15:50:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-2867065935)
- 2025-05-09T15:50:22Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-08T16:38:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-2954167735)
- 2025-06-08T16:38:14Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-06-11T12:38:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-2962529693)

/remove-lifecycle rotten

- 2025-06-11T12:38:15Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-07-21T09:25:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3095877033)

/kind bug
I think this can be considered a bug in Kueue. Users can create workloads which execute of without Kueue, but fail to execute when using Kueue. Yes, these are corner cases, but we've seen such workloads in practice.

- 2025-07-21T09:25:06Z · @k8s-ci-robot labels: added `kind/bug`
- 2025-07-21T09:26:22Z · @mimowo referenced in PR [#5782](https://github.com/kubernetes-sigs/kueue/pull/5782)
- 2025-07-24T07:51:12Z · @mimowo referenced in issue [#6158](https://github.com/kubernetes-sigs/kueue/issues/6158)

### 2025-07-24T08:30:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3112550683)

> But, I think UseSSAForWorkoad could be helpful to mitigate this issue immediately, then provide the improvement period in their production cluster. @mimowo Any thoughts?

I'm ok with the feature gate, but given the amount of issues SSA creates, I would just drop it altogether from Kueue, see https://github.com/kubernetes-sigs/kueue/issues/6158.

I'm not clear what are the benefits of using SSA in Kueue, especially as the upstream bug is not fixed for 3 years it does not seem as fixed any time soon. Now we have in Kueue a weird mixture of Patches and SSA which makes reasoning about code hard.

> Note that UseSSAForWorkload should always be enabled by default.

TBH, I would propose to have feature gate `UsaPatchForWorkload` and graduate it (see above).

### 2025-07-24T09:19:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3112712789)

@tenzen-y do you see any reason to continue using SSA in Kueue?

### 2025-08-28T17:41:18Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3234390493)

@LucasZanellaMBTI I just noticed that the progress on the issue is not clearly visible here. We've decided to implement an alternative strategy to SSA using PATCH and the work is in-flight. We're planning to release it in September. The issue where you can track the work is here: https://github.com/kubernetes-sigs/kueue/issues/6158

### 2025-08-28T19:47:42Z · @LucasZanellaMBTI commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3234743232)

@mwysokin we are glad to read this. Thanks for the update here.

### 2025-09-04T15:24:17Z · @bd-hhause commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3254225001)

Just ran into this today with Buildkite adding a duplicate key to `spec.podSets[0].template.spec.containers[0].env`. Also happy to see that a fix is actively being worked on.

### 2025-10-08T19:47:25Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3382995424)

@LucasZanellaMBTI @bd-hhause FYI The feature was implemented and is available in releases 0.14.0 and 0.14.1
The docs: https://kueue.sigs.k8s.io/docs/concepts/workload/#workload-updates-by-kueue

### 2025-10-08T20:04:17Z · @bd-hhause commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3383040960)

Awesome, we'll try out the `WorkloadRequestUseMergePatch` soon. Where is this mentioned in the release notes?

### 2025-10-08T21:42:32Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3383336479)

I think the contributor and the reviewers might've missed adding the proper release notes block because the feature was scattered across multiple PRs or only adding a switch was worthy of a release notes item because I think I see it as the last item in the features section for release 0.14.0

If you're interested in how it was solved here's the umbrella issue (https://github.com/kubernetes-sigs/kueue/issues/6158). 

CC @mimowo @mszadkow

### 2025-10-09T07:07:45Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3384426804)

> Awesome, we'll try out the WorkloadRequestUseMergePatch soon. Where is this mentioned in the release notes?

Great, I can see it is listed under [0.14.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.14.0), the notes for patch releases are only incremental. So, when you look for notes for "features" they are all under 0.x.0 release.

> I think the contributor and the reviewers might've missed adding the proper release notes block because the feature was scattered across multiple PRs or only adding a switch was worthy of a release notes

Indeed, when a feature is backed by multiple PRs we only report once. This is not unique to that feature by any means.

While this is implemented, note that the feature remains Alpha. One "known issue" is that on rare occasions the conditions set by a Kueue internal controller might be overitten by a patch sent by Kueue scheduler. This should be safe in all cases I know about - the controller will be re-triggered and will re-add the condition. However, I'm still considering this as an area for improvement before graduation to Beta: https://github.com/kubernetes-sigs/kueue/issues/7035

/close
Let's use  https://github.com/kubernetes-sigs/kueue/issues/7035 to track the remaining work.

- 2025-10-09T07:07:50Z · @k8s-ci-robot closed this (completed)
- 2025-10-09T07:07:51Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3384427066)

### 2025-10-15T11:28:59Z · @LucasZanellaMBTI commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3405952008)

@mimowo @mwysokin thank you so much for implementing this. We we'll give it a try asap.

### 2025-10-23T12:25:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3436658165)

@LucasZanellaMBTI we just released 0.14.2 which contains a small fix for the mechanism. 

It would be great if you can share results of your testing

### 2025-10-23T13:33:13Z · @bd-hhause commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437027711)

@mimowo I tried enabling the feature flag a couple of days ago and am still experiencing the following error in the Kueue controller: 

```
"error":"Workload.kueue.x-k8s.io \"job-buildkite-0199151e-0f3b-4dd8-b28b-8790dbf06e9e-08da5\" is invalid: spec.podSets[0].template.spec.containers[0].env[14]: Duplicate value: map[string]interface {}{\"name\":\"BUILDKITE_HOOKS_PATH\"}"
```

This error occurs when the workload first is created at `handleJobWithNoWorkload` in the jobFramework reconciler. I am also exploring options to remove the duplicate ENV VAR from the other controller, since it doesn't seem like it should be Kueue's responsibility to handle this case.

Does this case fall outside of the scope of changes in this PR?

### 2025-10-23T13:39:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437068126)

> @mimowo I tried enabling the feature flag a couple of days ago and am still experiencing the following error in the Kueue controller:

This is quite surprising, because this error is SSA specific, whilst with this feature gate SSA should not be used.

There might be an omission though, we should test this more end-to-end. I will update the thread.

### 2025-10-23T13:42:10Z · @bd-hhause commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437087296)

Thanks, let me know if you'd like me to share a minimal example to reproduce.

### 2025-10-23T13:54:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437162006)

Do you maybe the logs to include the specific log line which might be sending the problematic patch?

### 2025-10-23T14:22:06Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437305129)

/reopen
I reproduced the issue quite easily (on 0.14.2), the log line :
```
{"level":"error","ts":"2025-10-23T14:19:18.259276575Z","caller":"jobframework/reconciler.go:481","msg":"Handling job with no workload","controller":"job","controllerGroup":"batch","controllerKind":"Job","Job":{"name":"sample-jobcfcfp","namespace":"default"},"namespace":"default","name":"sample-jobcfcfp","reconcileID":"0d7f5d12-403b-4f75-be17-15b842e563e7","job":"default/sample-jobcfcfp","gvk":"batch/v1, Kind=Job","error":"Workload.kueue.x-k8s.io \"job-sample-jobcfcfp-b9d77\" is invalid: spec.podSets[0].template.spec.containers[0].env[1]: Duplicate value: {\"name\":\"DEMO\"}","stacktrace":"sigs.k8s.io/kueue/pkg/controller/jobframework.(*JobReconciler).ReconcileGenericJob\n\t/workspace/pkg/controller/jobframework/reconciler.go:481\nsigs.k8s.io/kueue/pkg/controller/jobframework.(*genericReconciler).Reconcile\n\t/workspace/pkg/controller/jobframework/reconciler.go:1485\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Reconcile\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:216\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:461\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296"}
{"level":"error","ts":"2025-10-23T14:19:18.259355125Z","caller":"controller/controller.go:474","msg":"Reconciler error","controller":"job","controllerGroup":"batch","controllerKind":"Job","Job":{"name":"sample-jobcfcfp","namespace":"default"},"namespace":"default","name":"sample-jobcfcfp","reconcileID":"0d7f5d12-403b-4f75-be17-15b842e563e7","error":"Workload.kueue.x-k8s.io \"job-sample-jobcfcfp-b9d77\" is invalid: spec.podSets[0].template.spec.containers[0].env[1]: Duplicate value: {\"name\":\"DEMO\"}","stacktrace":"sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:474\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296"}
```
with the Job:
```yaml
apiVersion: batch/v1
kind: Job
metadata:
  generateName: sample-job
  namespace: default
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  parallelism: 3
  completions: 3
  completionMode: Indexed
  suspend: true
  template:
    spec:
      containers:
      - name: dummy-job
        image: gcr.io/k8s-staging-perf-tests/sleep:v0.0.3
        args: ["300s"]
        env:
        - name: DEMO
          value: "Hello from the environment"
        - name: DEMO
          value: "Such a sweet sorrow"
        resources:
          requests:
            cpu: "1"
            memory: "1Mi"
      restartPolicy: Never
```

- 2025-10-23T14:22:12Z · @k8s-ci-robot reopened this
- 2025-10-23T14:22:13Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437305617)

### 2025-10-23T14:22:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437308481)

cc @mszadkow @mbobrovskyi could you check if maybe we still are using SSA in some places?

### 2025-10-23T14:25:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437322160)

/assign

- 2025-10-23T14:25:42Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-10-23T14:38:31Z · @bd-hhause commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437391345)

@mimowo Sure, here's a quick example: 

```
apiVersion: batch/v1
kind: Job
metadata:
  name: test-duplicate-env
spec:
  template:
    spec:
      restartPolicy: Never
      containers:
      - name: busybox
        image: busybox:1.35
        command: ["sh", "-c", "env | grep TEST_VAR; sleep 30"]
        env:
        - name: TEST_VAR
          value: "first_value"
        - name: TEST_VAR
          value: "second_value"
        - name: OTHER_VAR
          value: "normal_var"
```

`k apply -f test_job.yaml`

View error: 
`k logs -n kueue-system kueue-controller-manager-7499d78568-jb7rv | grep test-duplicate-env`

```
{
  "level": "error",
  "ts": "2025-10-23T14:28:08.106613615Z",
  "caller": "controller/controller.go:474",
  "msg": "Reconciler error",
  "controller": "job",
  "controllerGroup": "batch",
  "controllerKind": "Job",
  "Job": {
    "name": "test-duplicate-env",
  },
  "namespace": "default",
  "name": "test-duplicate-env",
  "reconcileID": "c2f78148-ad97-4f69-a75e-f775eb91bc8d",
  "error": "Workload.kueue.x-k8s.io \"job-test-duplicate-env-0ee7d\" is invalid: spec.podSets[0].template.spec.containers[0].env[1]: Duplicate value: map[string]interface {}{\"name\":\"TEST_VAR\"}",
  "stacktrace": "sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:474\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296"
}
```

Thanks for the quick response. Happy to provide further details if necessary!

### 2025-10-23T15:11:25Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437548770)

I found easier solution how to catch it:

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: Workload
metadata:
  name: sample-job
spec:
  active: true
  queueName: team-a-queue
  podSets:
    - count: 3
      name: main
      template:
        spec:
          containers:
            - name: container
              image: registry.k8s.io/e2e-test-images/agnhost:latest
              args: ["pause"]
              imagePullPolicy: Always
              resources:
                requests:
                  cpu: "1"
                  memory: 200Mi
              env:
                - name: DEMO
                  value: "Hello from the environment"
                - name: DEMO
                  value: "Such a sweet sorrow"
          restartPolicy: Never
```

```
The Workload "sample-job" is invalid: spec.podSets[0].template.spec.containers[0].env[1]: Duplicate value: {"name":"DEMO"}
```

The problem is caused by a duplicated environment variable. We can’t create the workload because of it, and an error occurs in the job framework reconciler. 

https://github.com/kubernetes-sigs/kueue/blob/178155c7eadd36393cecb5da349995c946918b78/pkg/controller/jobframework/reconciler.go#L1378-L1380

```
{"level":"error","ts":"2025-10-23T14:42:57.846072599Z","caller":"jobframework/reconciler.go:481","msg":"Handling job with no workload","controller":"job","controllerGroup":"batch","controllerKind":"Job","Job":{"name":"sample-job","namespace":"default"},"namespace":"default","name":"sample-job","reconcileID":"511efb60-60bc-44ac-8780-d371117e320c","job":"default/sample-job","gvk":"batch/v1, Kind=Job","error":"Workload.kueue.x-k8s.io \"job-sample-job-ef531\" is invalid: spec.podSets[0].template.spec.containers[0].env[1]: Duplicate value: {\"name\":\"DEMO\"}","stacktrace":"sigs.k8s.io/kueue/pkg/controller/jobframework.(*JobReconciler).ReconcileGenericJob\n\t/workspace/pkg/controller/jobframework/reconciler.go:481\nsigs.k8s.io/kueue/pkg/controller/jobframework.(*genericReconciler).Reconcile\n\t/workspace/pkg/controller/jobframework/reconciler.go:1485\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Reconcile\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:216\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:461\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296"}
{"level":"error","ts":"2025-10-23T14:42:57.846366808Z","caller":"controller/controller.go:474","msg":"Reconciler error","controller":"job","controllerGroup":"batch","controllerKind":"Job","Job":{"name":"sample-job","namespace":"default"},"namespace":"default","name":"sample-job","reconcileID":"511efb60-60bc-44ac-8780-d371117e320c","error":"Workload.kueue.x-k8s.io \"job-sample-job-ef531\" is invalid: spec.podSets[0].template.spec.containers[0].env[1]: Duplicate value: {\"name\":\"DEMO\"}","stacktrace":"sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:474\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296"}
```

It might not be the best solution, but it could work if we remove duplicated environment variables in the mutation webhook and keep only the last one.

### 2025-10-23T15:20:27Z · @bd-hhause commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437597762)

@mbobrovskyi I'm also looking at removing the duplicate env var from the controller creating the spec. My question is: is it even Kueue's responsibility to handle this? Is the duplicate key something that should be handled by all controllers? I couldn't find any good answer on this.

### 2025-10-23T15:23:57Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3437618358)

Yeah, this should also work, but I think it’s better to add it here:

https://github.com/kubernetes-sigs/kueue/blob/178155c7eadd36393cecb5da349995c946918b78/pkg/webhooks/workload_webhook.go#L60-L73

### 2025-10-27T07:45:37Z · @LucasZanellaMBTI commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3449911231)

@mimowo I was off and therefore couldn't participate recent discussion, sorry for that. Does it make sense to postpone our evaluation until open points got fixed/implmented?

### 2025-10-27T09:09:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3450199512)

> Yeah, this should also work, but I think it’s better to add it here:

Workload webhook is one possible place, but probably even better in the code which prepares the workload to be created.

The good thing about this change is also that it should work fine both with patch and SSA.

This should work I think. We may also investigate the "Restore" code to try not overriding the original Job created by the user.

>  Does it make sense to postpone our evaluation until open points got fixed/implmented?

Yes, I think this is not going to fly currently, because the Workload creation is rejected early due to the CRD validation generated for the embedded PodTemplateSpec.

- 2025-10-29T04:30:05Z · @mbobrovskyi referenced in PR [#7425](https://github.com/kubernetes-sigs/kueue/pull/7425)
- 2025-10-30T07:58:03Z · @k8s-ci-robot closed this (completed)

### 2025-10-30T08:11:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3466570386)

The fix is already merged but not released yet, it will be part of 0.14.3 and 0.13.8 (tentatively planned today):
- https://github.com/kubernetes-sigs/kueue/issues/7435
- https://github.com/kubernetes-sigs/kueue/issues/7436

### 2025-11-04T13:36:58Z · @mwysokin commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3486046745)

@LucasZanellaMBTI @bd-hhause I tested it today E2E with Kueue 0.14.3 and it worked correctly. I used the following yaml:

```yaml
apiVersion: batch/v1
kind: Job 
metadata:
  generateName: sleep-job-
  labels:
    kueue.x-k8s.io/queue-name: lq
spec:
  parallelism: 1
  completions: 1
  completionMode: Indexed
  template:
    spec:
      containers:
      - name: dummy-job
        image: ubuntu
        command: ["sleep"]
        args: ["600s"]
        env:
        - name: "A"
          value: "1"
        - name: "B"
          value: "1"
        - name: "A"
          value: "2"
        resources:
          requests:
            cpu: "0.1" 
          limits:
            cpu: "0.1"
      restartPolicy: Never
```

Result:

```bash
$ kubectl exec sleep-job-5qwcw-0-kglvt -- env | grep "A="
A=2
```

### 2025-11-18T11:41:05Z · @vladimirtxrx commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3540#issuecomment-3547180199)

Issue still affects pods with duplicate port numbers (kueue 0.14.4):
```
 ports:                                                                                                                                                                                                                                                                             
        - containerPort: 8000                                                                                                                                                                                                                                                              
          name: http                                                                                                                                                                                                                                                                       
          protocol: TCP                                                                                                                                                                                                                                                                    
        - containerPort: 8000                                                                                                                                                                                                                                                              
          name: metrics                                                                                                                                                                                                                                                                    
          protocol: TCP                                                                                                                                                                                                                                                                    
        - containerPort: 5001                                                                                                                                                                                                                                                              
          name: grpc                                                                                                                                                                                                                                                                       
          protocol: TCP          
```
```
{"level":"error","ts":"2025-11-18T11:38:24.97681862Z","caller":"jobframework/reconciler.go:481","msg":"Handling job with no workload","controller":"v1_pod","namespace":"app-cvtryout","name":"modelwgpu-dogsftriton-0-modelwgpu-5768674df6-pd56m","reconcileID":"432ca6dc-ee63-441a-92c2-efab7f2d4775","job":"app-cvtryout/modelwgpu-dogsftriton-0-modelwgpu-5768674df6-pd56m","gvk":"/v1, Kind=Pod","error":"Workload.kueue.x-k8s.io "pod-modelwgpu-dogsftriton-0-modelwgpu-5768674df6-pd56m-27c03" is invalid: spec.podSets[0].template.spec.containers[1].ports[1]: Duplicate value: map[string]interface {}{"containerPort":8000, "protocol":"TCP"}","stacktrace":"sigs.k8s.io/kueue/pkg/controller/jobframework.(*JobReconciler).ReconcileGenericJob
	/workspace/pkg/controller/jobframework/reconciler.go:481
sigs.k8s.io/kueue/pkg/controller/jobs/pod.(*Reconciler).Reconcile
	/workspace/pkg/controller/jobs/pod/pod_controller.go:117
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Reconcile
	/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:216
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler
	/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:461
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem
	/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1
	/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296"}      
```

- 2026-01-15T11:20:37Z · @mimowo referenced in issue [#7035](https://github.com/kubernetes-sigs/kueue/issues/7035)
