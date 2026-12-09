---
kind: issue
number: 3349
title: "JobSet stays in suspend state if kueue is managing it"
url: "https://github.com/kubernetes-sigs/kueue/issues/3349"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2024-10-28T19:24:51Z
updated: 2024-10-30T07:53:51Z
closed: 2024-10-30T04:13:37Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["kannon92", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["kannon92", "mbobrovskyi", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 18
---

# Issue #3349: JobSet stays in suspend state if kueue is managing it

## Description

**What happened**:
If I submit a simple JobSet with kueue, the workload stays in a suspend state.
**What you expected to happen**:
Kueue will unsuspend and the workload will run successfully.

**How to reproduce it (as minimally and precisely as possible)**:

```yaml
apiVersion: jobset.x-k8s.io/v1alpha2
kind: JobSet
metadata:
  name: paralleljobs
  namespace: kueue-demo
  labels:
    kueue.x-k8s.io/queue-name: queue
spec:
  replicatedJobs:
  - name: workers
    replicas: 2
    template:
      spec:
        parallelism: 4
        completions: 4
        backoffLimit: 0
        template:
          spec:
            containers:
            - name: sleep
              image: quay.io/quay/busybox
              command: 
                - sleep
              args:
                - 100s
  - name: driver
    template:
      spec:
        parallelism: 1
        completions: 1
        backoffLimit: 0
        template:
          spec:
            containers:
            - name: sleep
              image: quay.io/quay/busybox
              command: 
                - sleep
              args:
                - 100s

```

1) Submit a jobset that uses kueue (ie add  Workload will stay in a suspended state.

**Anything else we need to know?**:
JobSet is 0.7.0.
**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`): 0.8.1
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-10-28T19:24:51Z · @kannon92 labels: added `kind/bug`

### 2024-10-28T19:28:05Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2442445702)

Workload says its admitted;

```
kueue$ oc get workloads -n kueue-demo
NAME                         QUEUE   RESERVED IN     ADMITTED   FINISHED   AGE
job-sample-job-55pkz-a624b   queue   cluster-queue   True       True       20m
jobset-paralleljobs-b13e4    queue   cluster-queue   True                  12m
```

But the jobset is suspended:

```
kehannon@kehannon-thinkpadp1gen4i:~/Work/openshift/kubecon-na-2024/kueue$ oc get jobset -n kueue-demo
NAME           TERMINALSTATE   RESTARTS   COMPLETED   SUSPENDED   AGE
paralleljobs                                          true        13m
```

If I submit this jobSet without the kueue label, the workload runs without issue.

### 2024-10-28T19:36:03Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2442460258)

```
"error":"JobSet.jobset.x-k8s.io \"paralleljobs\" is invalid: spec.network: Invalid value: \"object\": Value is immutable","stacktrace":"sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:329\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:266\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Start.func2.2\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:227"}
```

Kueue manager logs are logging this error.

### 2024-10-29T04:36:35Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443192999)

We already fixed https://github.com/kubernetes-sigs/kueue/pull/3132 on 0.9.

### 2024-10-29T04:37:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443193700)

@mimowo @tenzen-y maybe we should cherry-pick to 0.8?

### 2024-10-29T06:11:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443298781)

I think it might be a good idea indeed. The fix does not require API changes. We deferred due to possibly many conflicts but I think it is worth trying. 

Could you please try to prepare a minimal cherry - pick so that we can assess what it entails?

### 2024-10-29T06:12:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443300731)

/assign

- 2024-10-29T06:12:55Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-10-29T07:45:35Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443476688)

OK. On this case I think we need to cherry-pick https://github.com/kubernetes-sigs/kueue/pull/3102 and https://github.com/kubernetes-sigs/kueue/pull/3132

### 2024-10-29T07:52:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443488272)

> I think it might be a good idea indeed. The fix does not require API changes. We deferred due to possibly many conflicts but I think it is worth trying.
> 
> Could you please try to prepare a minimal cherry - pick so that we can assess what it entails?

SGTM

### 2024-10-29T07:53:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443489676)

I think I'm ok with with that - no API / schema changes in the diffs, but the changes are big, so let me confirm with @tenzen-y .  Actually, we discussed the cherry-picking before and the main argument was that we still have time before release of new CRDs, which is proven wrong by the issue. 

OTOH, we are just a week from releasing 0.9.0, and based on the comment https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443192999 @kannon92 could probably mitigate by using 0.9.0-rc.1

### 2024-10-29T08:02:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443505943)

> I think I'm ok with with that - no API / schema changes in the diffs, but the changes are big, so let me confirm with @tenzen-y . Actually, we discussed the cherry-picking before and the main argument was that we still have time before release of new CRDs, which is proven wrong by the issue.
> 
> OTOH, we are just a week from releasing 0.9.0, and based on the comment [#3349 (comment)](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443192999) @kannon92 could probably mitigate by using 0.9.0-rc.1

Yes, that's right. However, the discussion result was based on the already resolved RayJob issue.
So, based on this JobSet issue, we might want to cherry-pick. Or, we may be able to just upgrade the JobSet version in the release-0.8 branch.

### 2024-10-29T08:13:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443524568)

> Or, we may be able to just upgrade the JobSet version in the release-0.8 branch.

This could be an option indeed. If this is less changes I'm ok to also start with that

### 2024-10-29T08:14:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443527834)

@mbobrovskyi, Could you check if we can upgrade the JobSet module version with fewer changes?

### 2024-10-29T08:18:58Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443535884)

> @mbobrovskyi, Could you check if we can upgrade the JobSet module version with fewer changes?

Ah, it's require to upgrade the Kubernetes version to v0.31.1. And there are a lot of changes :)

### 2024-10-29T08:21:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2443540745)

in that case let's go with the fix for field dropping

- 2024-10-29T09:26:59Z · @mbobrovskyi referenced in PR [#3355](https://github.com/kubernetes-sigs/kueue/pull/3355)
- 2024-10-29T11:51:43Z · @mbobrovskyi referenced in PR [#3358](https://github.com/kubernetes-sigs/kueue/pull/3358)

### 2024-10-29T13:22:03Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2444216147)

Thank you all! My hope was to test Kueue with released containers for Kubecon so using the rc isn’t ideal.

Either way I think having this change for 0.8 will be useful as 0.9 requires 1.31 so this will be helpful.

### 2024-10-30T04:13:32Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2445802493)

/close

Due to fixed by https://github.com/kubernetes-sigs/kueue/pull/3358.

- 2024-10-30T04:13:37Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2445802575)
- 2024-10-30T04:13:37Z · @k8s-ci-robot closed this (completed)

### 2024-10-30T07:53:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3349#issuecomment-2446096291)

FYI we are going to release 0.8.2 which will include the fix: https://github.com/kubernetes-sigs/kueue/issues/3371
