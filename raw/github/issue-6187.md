---
kind: issue
number: 6187
title: "FlavorFungibility: Change the enum values to be less misleading"
url: "https://github.com/kubernetes-sigs/kueue/issues/6187"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-25T13:13:53Z
updated: 2025-10-14T09:37:38Z
closed: 2025-10-14T09:37:38Z
labels: ["kind/feature"]
milestone: null
assignees: ["ganczak-commits"]
participants: ["amy", "ganczak-commits", "mimowo", "olekzabl", "pajakd", "tenzen-y"]
mentioned: ["gabesaba", "ganczak-commits", "mimowo", "pajakd", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7117]
reactions: 0
comments: 16
---

# Issue #6187: FlavorFungibility: Change the enum values to be less misleading

## Description

**What would you like to be added**:

I would like to introduce new API enum value `Stop` for the fields, `whenCanPreempt` and `whenCanBorrow`. 

I like the proposal here: https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-3018818387. Since these are just enum values we don't need to wait until v1beta2.

So, we can have `Stop` instead of `Preempt` and `Borrow`:
```
whenCanPteempt: Stop / TryNextFlavor
whenCanBorrow: Stop / TryNextFlavor
```
I would like to also deprecate the old enum values in v1beta1, so that we can consider removal in v1beta2, and adjust the documentation to use new enum values.

Instead of "Stop" we can consider alternatives, maybe `StopAndChooseBestFlavor` ?

**Why is this needed**:

The current enum values are misleading. For example 

```
whenCanPreempt: Preempt
whenCanBorrow: TryNextFlavor
```
suggests we would be preempting whenever possible, however, **this is not true**. We may get two flavors:
`(Borrow, Fit), (NoBorrow, Preempt)`. Now, we will choose flavor 1, because borrowing is implicitly preferred over pteemption by default. 

What `whenCanPreempt: Preempt` really does it is just : stop looking for more flavors once Preempting flavor is found.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-25T13:13:54Z · @mimowo labels: added `kind/feature`

### 2025-07-25T13:16:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3117782912)

cc @tenzen-y @pajakd @gabesaba

### 2025-07-25T13:16:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3117783172)

What about supporting both `Preempt` and `Stop` during v1beta1 and marking `Preempt` as deprecated?
When we graduate the API to v1beta2, we can remove `Preempt`.

### 2025-07-25T13:28:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3117828623)

> What about supporting both Preempt and Stop during v1beta1 and marking Preempt as deprecated?

Yes, this is consistent with my proposal actually here: "I would like to also deprecate the old enum values in v1beta1, so that we can consider removal in v1beta2, and adjust the documentation to use new enum values.".

### 2025-07-25T14:53:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3118313422)

> > What about supporting both Preempt and Stop during v1beta1 and marking Preempt as deprecated?
> 
> Yes, this is consistent with my proposal actually here: "I would like to also deprecate the old enum values in v1beta1, so that we can consider removal in v1beta2, and adjust the documentation to use new enum values.".

Awesome, lgtm. Regarding the new mode name, let me reconsider it after 0.13 release.

### 2025-09-09T13:34:29Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3270779370)

In my feeling, for a config like

```
whenCanPreempt: Stop
whenCanBorrow: TryNextFlavor
```

it may be still quite unclear (to a user) how the clash between `Stop` and `TryNextFlavor` is resolved.
I mean, given a flavor with `(Borrow, Preempt)` - do we stop, or do we try next flavor?

My understanding of the code is that `TryNextFlavor` always wins over `Stop` (currently still named `Borrow` / `Preempt`).
However, these names - at least in my feeling - suggest _otherwise_.
("Stop" feels more imperative, more definite, or so. It feels like the winner. It feels like "stop no matter what").

I'm thinking if we could somehow _weaken_ the `Stop` (or _strengthen_ the `TryNextFlavor`) to make this clearer. For example:

* `StopIfFeasible` / `TryNextFlavor`
* `FineToStop` / `TryNextFlavor`
* `Stop` / `ForceTryNext`

What would you say? @pajakd @mimowo @tenzen-y

### 2025-09-14T08:11:48Z · @ganczak-commits commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3289332628)

To me, `Stop` was confusing. I now understand it means "Stop the loop of looking for an adequate flavor" - but it took me a while to figure this out, my first thought was "is it stop as in 'stop the job instead of preempting (killing) it'?".

I'd vote for the combination `UseIfFeasible`/`TryNextFlavor`

### 2025-09-15T06:57:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3290739885)

> it may be still quite unclear (to a user) how the clash between Stop and TryNextFlavor is resolved.

Good point!

> I'm thinking if we could somehow weaken the Stop (or strengthen the TryNextFlavor) to make this clearer. 

I agree with this direction.

> StopIfFeasible / TryNextFlavor
> FineToStop / TryNextFlavor

Sound ok-ish, but maybe `Fine` is too informal, also "Feasible" suggests there are more checks to be done.

What about `ReadyToStop` / `TryNextFlavor` .

Then `whenCanBorrow: ReadyToStop` + `whenCanPreempt: TryNextFlavor` reads naturally, wdyt?

### 2025-09-15T19:12:56Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3293560067)

> Then `whenCanBorrow: ReadyToStop` + `whenCanPreempt: TryNextFlavor` reads naturally, wdyt?

I like it - though I'd like it even more if we follow the comment from @ganczak-commits and replace `Stop` with `Use`.

### 2025-09-15T19:49:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3293691722)

As much as I like short names, wouldnt Use suffer from the same as Stop?

I mean that it sounds defnitive, and thus is confusing because:
1. it suggests the flavor is going to be used but in fact we select the best from the set
2. it conflicts semantically with TryNextFlavor , because the algo currently moves forward and tries next.

Maybe 'ReadyToStopAndUseBestFlavor' to make the name more self explanatory.

### 2025-09-15T21:01:20Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3293939908)

Oh, apologies for not being clear.
What I meant is to replace `Stop` with `Use` _on top of_ your proposal.

That is: `whenCanBorrow: ReadyToUse` + `whenCanPreempt: TryNextFlavor`.

### 2025-09-16T06:37:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3295865933)

Got it, `whenCanBorrow: ReadyToUse + whenCanPreempt: TryNextFlavor` sounds great to me. 

wdyt @pajakd @tenzen-y ? If no objections I will just look forward for the PR

### 2025-09-16T06:46:06Z · @ganczak-commits commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3295921923)

/assign

- 2025-09-16T06:46:08Z · @k8s-ci-robot assigned @ganczak-commits
- 2025-10-01T09:51:26Z · @ganczak-commits referenced in PR [#7117](https://github.com/kubernetes-sigs/kueue/pull/7117)

### 2025-10-02T21:43:43Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3363305862)

@ganczak-commits @mimowo To clarify...

ReadyToUse/Preempt/Borrow means... stick to the current flavor if you can fit with preemption/borrowing.
TryNextFlavor means... if your workload doesn't fit squarely within the flavor without preemption/borrowing, pick the next flavor.

Right?

### 2025-10-03T12:32:23Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3365508622)

Not exactly. The FlavorFungability has two phases:
1. determine the set of flavors, starting from one (TryNextFlavor expands the set, while two "ReadyToUse" close the set)
2. choose the "best" flavor within the set

Thus, the "Preempt" or "Borrow" where misleading, because even if a flavor says "Preempt" then the second phase may choose a flavor which is "Borrowing" as "best" (and vice versa). It is the new feature gate FlavorFungibilityImplicitPreferenceDefault which determines the "best" selection logic in the second phase.

cc @pajakd to keep me honest here.

### 2025-10-03T13:54:43Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3365771602)

The original enums are misleading for many reasons. For example if `whenCanPreempt=Preempt`, `whenCanBorrow=TryNextFlavor` and we find a perfect flavor that has `(Fit,NoBorrow)` then we obviously pick it and we don't preempt (because we don't need to).

In general this API is a little bit outdated since for instance borrowing is no longer binary (and there are cases where every CQ is borrowing from some cohort). So, we have to move towards the API that can express these two-phases (restrict flavors to choose + preference) in an intuitive way. And this rename is a good step towards this.

### 2025-10-03T19:25:54Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6187#issuecomment-3366946589)

Okay let me... repeat what y'all are saying:

Part 1: 
So when running through the list of flavors...
- `TryNextFlavor`: will construct a set of all flavors where the workload fits (or requires borrow/preemption to fit)
- Preempt/Borrow (replaced by ReadToUse): will stop at the first flavor you find that the workload fits (or requires preemption/borrow to fit)

Part 2:
FlavorFungibilityImplicitPreferenceDefault=true/false then picks out of the set of flavors you constructed above?

- 2025-10-14T09:37:38Z · @k8s-ci-robot closed this (completed)
- 2025-10-23T11:19:16Z · @mimowo referenced in issue [#7361](https://github.com/kubernetes-sigs/kueue/issues/7361)
- 2025-11-12T23:57:40Z · @olekzabl referenced in kubernetes/org issue [#5977](https://github.com/kubernetes/org/issues/5977)
