---
kind: issue
number: 1790
title: "Non-admitted workloads with QuotaReserved condition are shown as Admitted by kubectl"
url: "https://github.com/kubernetes-sigs/kueue/issues/1790"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-03-04T11:00:49Z
updated: 2024-04-18T13:51:51Z
closed: 2024-04-18T13:51:51Z
labels: ["kind/bug"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "tenzen-y", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1991]
reactions: 0
comments: 6
---

# Issue #1790: Non-admitted workloads with QuotaReserved condition are shown as Admitted by kubectl

## Description

**What happened**:

I have a workload in QuotaReserved condition, which is visible with kubectl describe:
```yaml
...
  Admission Checks:
    Last Transition Time:  2024-03-04T10:55:16Z
    Message:               
    Name:                  sample-multikueue
    State:                 Pending
  Conditions:
    Last Transition Time:  2024-03-04T10:55:16Z
    Message:               Quota reserved in ClusterQueue cluster-queue
    Reason:                QuotaReserved
    Status:                True
    Type:                  QuotaReserved
Events:
  Type    Reason         Age   From             Message
  ----    ------         ----  ----             -------
  Normal  QuotaReserved  43s   kueue-admission  Quota reserved in ClusterQueue cluster-queue, wait time since queued was 1s
```
However, the output of kubectl get suggests it is already admitted (I find this misleading):

```
> kubectl get workloads -owide                                                      
NAME                           QUEUE        ADMITTED BY     AGE
jobset-sleep-job-5xh9k-af81b   user-queue   cluster-queue   2m5s
```

**What you expected to happen**:

The output of kubectl get should clearly indicate that the workload is not admitted yet. Note that a workload may remain in the
QuotaReserved state for a long time.

One idea would be to have a new column "STATUS" which could have values: "Pending" "QuotaReserved", "Admitted".

**How to reproduce it (as minimally and precisely as possible)**:

Use admission check for ProvisioningRequest or MultiKueue, then the workload may stay in "QuotaReserved" state long enough to observe the discrepancy.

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

- 2024-03-04T11:00:49Z · @mimowo labels: added `kind/bug`

### 2024-03-04T11:08:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1790#issuecomment-1976335182)

I guess that this unintended description was brought by this: https://github.com/kubernetes-sigs/kueue/blob/38fee15a013552af42ea51feb002734a73c0b636/apis/kueue/v1beta1/workload_types.go#L319

### 2024-03-04T11:14:06Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1790#issuecomment-1976344811)

> I guess that this unintended description was brought by this:

Yeah, not sure we can express more sophisticated checks in kubebuilder. Maybe we should have a dedicated field in Workload, say "phase" or status, which we would print. W do something similar with the "phase" field in pods, which is derived from the status of containers.

Then, we could have values like "Pending", "Reserving", "Admitted".

### 2024-03-04T11:24:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1790#issuecomment-1976361978)

> > I guess that this unintended description was brought by this:
> 
> Yeah, not sure we can express more sophisticated checks in kubebuilder. Maybe we should have a dedicated field in Workload, say "phase" or status, which we would print. W do something similar with the "phase" field in pods, which is derived from the status of containers.
> 
> Then, we could have values like "Pending", "Reserving", "Admitted".

According to the API design docs, introducing the `phase` field would be deprecated and not recommended.

> Some resources in the v1 API contain fields called phase, and associated message, reason, and other status fields. The pattern of using phase is deprecated. Newer API types should use conditions instead. Phase was essentially a state-machine enumeration field, that contradicted [system-design principles](https://git.k8s.io/design-proposals-archive/architecture/principles.md#control-logic) and hampered evolution, since [adding new enum values breaks backward compatibility](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api_changes.md). Rather than encouraging clients to infer implicit properties from phases, we prefer to explicitly expose the individual conditions that clients need to monitor. Conditions also have the benefit that it is possible to create some conditions with uniform meaning across all resource types, while still exposing others that are unique to specific resource types. See [#7856](http://issues.k8s.io/7856) for more details and discussion.

https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api-conventions.md#typical-status-properties

### 2024-03-04T11:34:13Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1790#issuecomment-1976379217)

I see, but in the core k8s we can define printers which output the column based on custom logic in Go -not sure this is feasible with subprojects. 

As an alternative, maybe we could rename "Admitted by" with "Reserving in", then add another column "Admittted" based on the condition status, saying just true/false.

### 2024-03-04T11:36:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1790#issuecomment-1976383256)

> I see, but in the core k8s we can define printers which output the column based on custom logic in Go -not sure this is feasible with subprojects.
> 
> As an alternative, maybe we could rename "Admitted by" with "Reserving in", then add another column "Admittted" based on the condition status, saying just true/false.

That makes sense. Anyway, we need some investigations.

### 2024-04-17T01:21:54Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1790#issuecomment-2060169358)

/assign

- 2024-04-17T01:21:56Z · @k8s-ci-robot assigned @vladikkuzn
- 2024-04-17T01:47:54Z · @vladikkuzn referenced in PR [#1991](https://github.com/kubernetes-sigs/kueue/pull/1991)
- 2024-04-18T13:51:51Z · @k8s-ci-robot closed this (completed)
- 2024-04-26T01:09:08Z · @vladikkuzn referenced in kubernetes/org issue [#4911](https://github.com/kubernetes/org/issues/4911)
