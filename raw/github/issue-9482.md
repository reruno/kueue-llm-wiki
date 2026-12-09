---
kind: issue
number: 9482
title: "Kueue will say a workload is admitted if its scheduling gates are removed."
url: "https://github.com/kubernetes-sigs/kueue/issues/9482"
state: closed
state_reason: not_planned
author: "kannon92"
author_association: MEMBER
created: 2026-02-25T16:12:17Z
updated: 2026-07-26T23:54:16Z
closed: 2026-07-26T23:54:15Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["amy", "mwielgus", "tenzen-y", "vassilisvassiliadis"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #9482: Kueue will say a workload is admitted if its scheduling gates are removed.

## Description

**What happened**:

If pods have additional scheduling gates, Kueue will say the pod is admitted even if the scheduling gates are present.

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:

```yaml
apiVersion: v1
kind: Pod
metadata:
  generateName: kueue-sleep-
  namespace: kueue-test
  labels:
    kueue.x-k8s.io/queue-name: user-queue-no-exclude-cpu
spec:
  schedulingGates:
    - name: test
  containers:
    - name: sleep
      image: busybox
      command:
        - sleep
      args:
        - 100s
      resources:
        requests:
          memory: 100Mi
  restartPolicy: OnFailure
```

```bash
kehannon@kehannon-thinkpadp1gen4i:~/Work/kueue-release-testing/ai/rhbok$ k get pods -n kueue-test
NAME                READY   STATUS            RESTARTS   AGE
kueue-sleep-qw5hb   0/1     SchedulingGated   0          2m3s
```
Even though pod is still gated, Kueue thinks its admitted because its own scheduling gate was added.

```bash
  Normal  Admitted       2m25s  kueue-admission  Admitted by ClusterQueue cluster-queue, wait time since reservation was 0s

```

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

- 2026-02-25T16:12:19Z · @kannon92 labels: added `kind/bug`

### 2026-02-25T16:29:31Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-3960480939)

Interesting, I think we never really thought about extra gates, so the behavior is underspecified here.

Currently, regardless of the Pod's scheduling gates Kueue will "Admit" the workload and reserve quota, do you think we should not be reserving the quota for such Pods? 

This might be actually related to https://github.com/kubernetes-sigs/kueue/pull/7295 and https://github.com/kubernetes-sigs/kueue/issues/6915. 

Technically speaking Kueue could respect the Pod's scheduling gate for Pod integration and behave as we are planning for the new annotation (which is Job agnostic so still valuable). Then it would be a good argument for using the "scheduling-gates" for the annotation name

### 2026-02-25T16:31:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-3960491574)

cc @mwielgus @tenzen-y @VassilisVassiliadis

- 2026-02-25T16:34:08Z · @mimowo referenced in PR [#7295](https://github.com/kubernetes-sigs/kueue/pull/7295)

### 2026-02-25T16:43:36Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-3960564387)

> This might be actually related to https://github.com/kubernetes-sigs/kueue/pull/7295 and https://github.com/kubernetes-sigs/kueue/issues/6915.

I don't think they are related because @VassilisVassiliadis is mostly focused on suspend workloads (so I don't expect schedling gates here. Its actually suspend).

I have another bug I am chasing down where on openshift pod workloads can get rejected on updates. And in that case the workload will say its admitted but the gate wasn't removed.

Still trying to figure out how to reproduce that without openshift but having trouble replicating the security rules on Kind.

I mentioned this issue to @amy once before and I figured I should file this one so we record it as a known issue.

### 2026-02-25T19:06:43Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-3961389249)

> Currently, regardless of the Pod's scheduling gates Kueue will "Admit" the workload and reserve quota, do you think we should not be reserving the quota for such Pods?

If there is a scheduling gate or the workload is suspended the workload doesn't really have the resource or even got scheduled on a node.

### 2026-02-25T19:14:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-3961430924)

Yes, but Im not sure this is a bug. 

Currently, Admitted <> Scheduled, if there are custom scheduling gates, then it is up to the external controller to remove them post Admission to allow Scheduling

### 2026-02-26T00:32:49Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-3963115666)

I think I previously submitted this related one: https://github.com/kubernetes-sigs/kueue/issues/7433

Even though it may not be a bug, I think the user experience is still weird when you encounter it in the wild.

### 2026-02-26T00:50:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-3963179820)

> Yes, but Im not sure this is a bug.
> 
> Currently, Admitted <> Scheduled, if there are custom scheduling gates, then it is up to the external controller to remove them post Admission to allow Scheduling

I agree with you. Additionally, we have a couple of problems if we consider Pods with other gates as inadmissible Workloads.
That is kind of the chicken and egg problem. Some external controllers might want to ungate after admission, but others might want to before admission. So, if we consider this as a bug, we need to introduce a knob (or FG) on how to handle the other gates when admission.

### 2026-02-26T21:33:18Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-3969356444)

Maybe we can start with a note in our documentation around pod integration.

If there are existing scheduling gates Kueue will report the workload as admitted but you will have to remove those separately to get the workload to scheduled.

I'll open up a PR for this.

### 2026-02-26T21:33:45Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-3969358230)

I'm fine to consider this a feature.

/remove-kind bug
/kind feature

- 2026-02-26T21:33:47Z · @k8s-ci-robot labels: added `kind/feature`; removed `kind/bug`

### 2026-02-26T21:49:43Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-3969438638)

I opened up a docs PR: https://github.com/kubernetes-sigs/kueue/pull/9541

- 2026-05-27T22:46:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-4559268427)
- 2026-05-27T22:46:46Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-26T22:53:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-4813946004)
- 2026-06-26T22:53:22Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-26T23:54:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-5085998068)
- 2026-07-26T23:54:15Z · @kubernetes-prow closed this (not_planned)
- 2026-07-26T23:54:16Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9482#issuecomment-5085998422)
