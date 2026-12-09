---
kind: issue
number: 3851
title: "Workload active field doesn't work for StatefulSet for Notebook Integration"
url: "https://github.com/kubernetes-sigs/kueue/issues/3851"
state: closed
state_reason: not_planned
author: xiongzubiao
author_association: NONE
created: 2024-12-14T02:13:31Z
updated: 2025-07-24T22:20:57Z
closed: 2025-07-24T22:20:56Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: ["varshaprasad96"]
participants: ["mbobrovskyi", "mimowo", "varshaprasad96", "xiongzubiao"]
mentioned: ["mbobrovskyi", "mimowo", "varshaprasad96"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 19
---

# Issue #3851: Workload active field doesn't work for StatefulSet for Notebook Integration

## Description

**What happened**:
Changing the `active` field of the Workload object from true to false doesn't scale down the StatefulSet permanently in v0.10.0-rc.4. It only temporarily change the status. Both the workload object and the pods are deleted but immediately recreated automatically.

**What you expected to happen**:
Changing the `active` field from true to false should scale the StatefulSet down to 0. Changing it back to true should scale up the StatefulSet.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): v1.31.0
- Kueue version (use `git describe --tags --dirty --always`): v0.10.0-rc.4
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-12-14T02:13:31Z · @xiongzubiao labels: added `kind/bug`

### 2024-12-16T06:19:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2544700899)

it needs testing but I think adding the StatefulSet to the owners of the Workload will prevent workload deletion and so it should work well.

### 2024-12-16T19:00:04Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2546406146)

/assign

- 2024-12-16T19:00:07Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-12-17T09:52:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2547986187)

> it needs testing but I think adding the StatefulSet to the owners of the Workload will prevent workload deletion and so it should work well.

It won't help because the workload could still finish. I think we need to add a "serving" field to the workload to prevent it from finishing.

### 2024-12-17T10:19:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2548062961)

> It won't help because the workload could still finish. 

Could you please that approach first. It is possible that I'm missing something, but I think we need to keep the workload around. Also, it is not clear to me why we need the "serving" field on workload since it is already on the pods created by StatefulSet. In any case, the argument is not convincing to me yet.

### 2024-12-17T11:14:13Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2548180150)

The problem is that the workload finishes once all the pods are finished. Yes, with the ownerReference, the workload won't disappear, but we can't admit it after reactivation.

- 2024-12-17T11:20:17Z · @mimowo referenced in issue [#3352](https://github.com/kubernetes-sigs/kueue/issues/3352)

### 2024-12-17T13:14:22Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2548431380)

Preventing the workload from disappearing is the first step - if it is gone, then for sure "active" is gone too. 

Yes, possibly we may need the "serving" field on workload, but I would prefer to reuse the pod annotation so that we can cherry-pick the fix for 0.10.1. So, I would prefer to first understand well where are the issues, rather than jumping to conclusions.

### 2024-12-17T13:16:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2548437195)

Moreover, starting with ownerReferences would fix the issue already for workloads which return non-zero exit code on SIGTERM, which would already unblock the use case for some users.

### 2024-12-17T14:31:19Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2548617912)

/unassign

Sorry, I don't have capacity to work on it.

- 2024-12-17T14:31:22Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2024-12-17T16:50:28Z · @varshaprasad96 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2549013153)

@mbobrovskyi I can work on it after the holidays. 

/assign

- 2024-12-17T16:50:33Z · @k8s-ci-robot assigned @varshaprasad96

### 2025-02-13T07:57:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2655788660)

@varshaprasad96 any progress on that? It is not top priority, but would be great to include the fix for 0.11.0 which is planned mid March: https://github.com/kubernetes-sigs/kueue/issues/4249.

### 2025-02-13T22:09:39Z · @varshaprasad96 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2657814635)

I haven't had the bandwidth to work on this yet, but planning to do so next week. Will make sure to get a PR soon.

### 2025-02-20T22:01:31Z · @varshaprasad96 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2672785900)

@mimowo @mbobrovskyi - Adding StatefulSet as an ownerRef does not quite solve the issue in here. Since the statefulset is being controlled by the notebook controller in turn, modifying the workload spec does not quite do the trick as the notebook controller reconciles it to scale the SS up again. 

To explain the sequence of events:
```
0s          Normal   FinishedWorkload          notebook/notebook-sample-v1                     Reissued from pod/notebook-sample-v1-0: Workload 'notebook/statefulset-notebook-sample-v1-6fdb1' is declared finished
0s          Normal   FinishedWorkload          pod/notebook-sample-v1-0                        Workload 'notebook/statefulset-notebook-sample-v1-6fdb1' is declared finished
0s          Normal   OwnerReferencesAdded      workload/statefulset-notebook-sample-v1-6fdb1   Added 1 owner reference(s)
0s          Normal   FinishedWorkload          pod/notebook-sample-v1-0                        Workload 'notebook/statefulset-notebook-sample-v1-6fdb1' is declared finished
0s          Normal   SuccessfulCreate          statefulset/notebook-sample-v1                  create Pod notebook-sample-v1-0 in StatefulSet notebook-sample-v1 successful
0s          Normal   CreatedWorkload           pod/notebook-sample-v1-0                        Created Workload: notebook/statefulset-notebook-sample-v1-6fdb1
0s          Normal   QuotaReserved             workload/statefulset-notebook-sample-v1-6fdb1   Quota reserved in ClusterQueue cluster-queue, wait time since queued was 0s
0s          Normal   Admitted                  workload/statefulset-notebook-sample-v1-6fdb1   Admitted by ClusterQueue cluster-queue, wait time since reservation was 0s
```

1. Once we modify the workload's active field to be `false`, the SS does scale down and pods get deleted. 
2. The notebook controller kicks in and scales up the SS again to ensure it's in accordance with what's specified in the NB CR.

```
1.7400882340742986e+09	INFO	controllers.Notebook	Reconciliation loop started	{"notebook": "notebook/notebook-sample-v1"}
1.7400882340743833e+09	INFO	controllers.Notebook	Updating StatefulSet	{"notebook": "notebook/notebook-sample-v1", "namespace": "notebook", "name": "notebook-sample-v1"}
1.7400882340858157e+09	INFO	controllers.Notebook	Initializing Notebook CR Status	{"notebook": "notebook/notebook-sample-v1"}
1.7400882340858355e+09	INFO	controllers.Notebook	Calculating Notebook's  containerState	{"notebook": "notebook/notebook-sample-v1"}
```
3. The Workload is set to active again.

### 2025-02-20T22:08:52Z · @varshaprasad96 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2672801007)

Thinking about it a bit more - to be able to control scaling up of SS through the WL API, we should be modifying the NB CR spec instead to ensure that Notebook controller does not reconcile and get it back to the previous state. This is not in the scope of Kueue to do it.

In case the users would like to stop the Notebooks, they should use the pause feature present in the Notebook controller itself, which is annotating the CR:

```
k annotate notebook/notebook-sample-v1 kubeflow-resource-stopped="true" -n notebook 
```

This scales down the SS, and deletes the pod, with the side-effect of deleting the workload too.

### 2025-02-21T10:40:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2674198506)

@varshaprasad96 thank you for looking into this, and let me ask some questions:

> Once we modify the workload's active field to be false, the SS does scale down and pods get deleted.

Actually, why does the SS scale down? I would imagine setting `active=false` should allow for the STS to delete all Pods, but keep the Workload existing, and do not scale the SS. Similarly as the newly created STS has replicas >0, and remains suspended. Still, scaling down at this point is probably ok-ish still.

Note that when the `active is set to false` Kueue releases the quota, and re-admission is necessary. To trigger deletion of pods we may need to implement `Stop` for the STS which injects Kueue annotation to the STS Pod Template,, say `kueue.x-k8s.io/sts-stopped-at: <datetime>`.

> The notebook controller kicks in and scales up the SS again to ensure it's in accordance with what's specified in the NB CR.

This scale-up should not be necessary IMO, if we keep the size unchanged.

> The Workload is set to active again.

Which entity changes to active again actually? I guess NB controller could be doing this.

Overall, there are two things to follow up on IMO:
1. figure out if the integration can be improved and if the scale down / up are needed at all. I believe modifying the active field could be enough. Scale down / up to 0 is another approach which should work.
2. I believe regardless of the integration there is a bug in Kueue, we may track it independently, that the workload is deleted after setting `active=false`. This should be fixed by adding the owner reference to the STS IMO.

### 2025-02-21T11:26:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2674297183)

Created dedicated issue about the field https://github.com/kubernetes-sigs/kueue/issues/4342 to de-couple it from the Notebook integration. I believe also this issue might be complicating interpretation of the results for the integration.

Let me retitle this one to focus on Notebook integration specicailly.
/retitle Workload active field doesn't work for StatefulSet for Notebook Integration

- 2025-02-21T11:26:13Z · @k8s-ci-robot changed the title from "Workload active field doesn't work for StatefulSet Integration"
- 2025-05-22T11:34:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-2900891396)
- 2025-05-22T11:34:55Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-24T22:04:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-3002016961)
- 2025-06-24T22:04:54Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-24T22:20:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-3115170084)
- 2025-07-24T22:20:56Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3851#issuecomment-3115170361)
- 2025-07-24T22:20:56Z · @k8s-ci-robot closed this (not_planned)
