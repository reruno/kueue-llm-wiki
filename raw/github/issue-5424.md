---
kind: issue
number: 5424
title: "Flavor Fungibility Prefers Fit over NoBorrow"
url: "https://github.com/kubernetes-sigs/kueue/issues/5424"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-05-30T13:27:51Z
updated: 2025-07-24T14:44:29Z
closed: 2025-07-24T14:44:29Z
labels: ["kind/feature"]
milestone: null
assignees: ["pajakd"]
participants: ["gabesaba", "mimowo", "pajakd", "tenzen-y"]
mentioned: ["gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6132]
reactions: 2
comments: 6
---

# Issue #5424: Flavor Fungibility Prefers Fit over NoBorrow

## Description

**What would you like to be added**:
Flavor assigner implicitly prefers (`Fit`, `Borrow`) over (`Preempt`, `NoBorrow`)

Customers may want to express that it is more important for their workload to fit within nominal quota (and therefore be un-preemptable) than upgrading from `Preempt` to `Fit`

**Why is this needed**:
- Suppose two flavors, with capacity for 1 workload each
  - Flavor1: capacity provided by cq-2
  - Flavor2: capacity provided by cq-1
- Suppose `FlavorFungibility.whenCanBorrow=TryNextFlavor`
- Suppose two CQs, both with `ReclaimWithinCohort=Any`, `WithinClusterQueue=LowerPriority`

Then we create 3 workloads in order:
1) cq-1: a low-priority workload schedules into into `Flavor2`, since (`Fit`, `NoBorrow`)
2) cq-1: a high-priority workload schedules into Flavor1, as (`Fit`, `Borrow`) > (`Preempt`, `NoBorrow`)
3) cq-2: a low-priority workload preempts the high-priority workload from cq-1 in Flavor1, as it is reclaiming its quota

The user might expect that, during step 2, the high-priority workload preempts the low-priority workload, so that it can run within nominal quota and be safe from preemptions in the future.

The scope of this task is to propose an API which would allow user to express this preference, and to implement this change in the code

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-30T13:27:53Z · @gabesaba labels: added `kind/feature`
- 2025-05-30T13:28:07Z · @gabesaba changed the title from "Flavor Fungibility Prefers Mode over Borrowing"

### 2025-05-30T16:00:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5424#issuecomment-2922780650)

@gabesaba Do you assume the flavor assigner prioritizes the `whenCanPreempt` rather than `whenCanBorrow`?
 In that case, do you expect adding a new API to specify which mode (`whenCanPreempt`) and (`whenCanborrow`) should be evaluated first?

### 2025-05-30T17:17:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5424#issuecomment-2922934306)

> The user might expect that, during step 2, the high-priority workload preempts the low-priority workload, so that it can run within nominal quota and be safe from preemptions in the future.

Isn't this achievable already with the current API:
```yaml
flavorFungibility:
  whenCanBorrow: TryNextFlavor
  whenCanPreempt: Preempt
```
or it works, but there are other drawbacks?

### 2025-06-02T09:12:06Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5424#issuecomment-2929593831)

> > The user might expect that, during step 2, the high-priority workload preempts the low-priority workload, so that it can run within nominal quota and be safe from preemptions in the future.
> 
> Isn't this achievable already with the current API:
> 
> flavorFungibility:
>   whenCanBorrow: TryNextFlavor
>   whenCanPreempt: Preempt
> or it works, but there are other drawbacks?

With the current API, no. It tries the 2nd flavor, and even if the 2nd flavor doesn't require borrowing, it decides 1st flavor is better since it `Fit`, while the 2nd flavor is `Preempt`. Hence the issue description: Flavor assigner implicitly prefers (Fit, Borrow) over (Preempt, NoBorrow)

### 2025-06-02T09:15:07Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5424#issuecomment-2929605834)

> [@gabesaba](https://github.com/gabesaba) Do you assume the flavor assigner prioritizes the `whenCanPreempt` rather than `whenCanBorrow`? In that case, do you expect adding a new API to specify which mode (`whenCanPreempt`) and (`whenCanborrow`) should be evaluated first?

As stated in my response to @mimowo's comment: even if only whenCanBorrow=TryNextFlavor, we implicitly prefer `Fit` over `Preempt`, regardless of borrowing status. I think that the issue is a little more general than just the order of evaluation

### 2025-06-05T14:48:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5424#issuecomment-2944863803)

> > [@gabesaba](https://github.com/gabesaba) Do you assume the flavor assigner prioritizes the `whenCanPreempt` rather than `whenCanBorrow`? In that case, do you expect adding a new API to specify which mode (`whenCanPreempt`) and (`whenCanborrow`) should be evaluated first?
> 
> As stated in my response to [@mimowo](https://github.com/mimowo)'s comment: even if only whenCanBorrow=TryNextFlavor, we implicitly prefer `Fit` over `Preempt`, regardless of borrowing status. I think that the issue is a little more general than just the order of evaluation

Thank you for describing that. So, I guess that we might need to support new flavor fungibility (preference selection ways).

- 2025-06-23T09:37:35Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)

### 2025-07-03T08:02:11Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5424#issuecomment-3031282858)

/assign

- 2025-07-03T08:02:15Z · @k8s-ci-robot assigned @pajakd
- 2025-07-22T09:20:47Z · @pajakd referenced in PR [#6132](https://github.com/kubernetes-sigs/kueue/pull/6132)
- 2025-07-23T15:36:31Z · @pajakd referenced in PR [#6133](https://github.com/kubernetes-sigs/kueue/pull/6133)
- 2025-07-24T14:44:29Z · @k8s-ci-robot closed this (completed)
