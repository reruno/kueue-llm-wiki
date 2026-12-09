---
kind: issue
number: 6394
title: "Restructure documentation for Admission and AdmissionChecks"
url: "https://github.com/kubernetes-sigs/kueue/issues/6394"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-04T06:40:40Z
updated: 2025-09-17T11:11:30Z
closed: 2025-09-17T11:11:30Z
labels: ["kind/documentation"]
milestone: null
assignees: ["JasminPradhan"]
participants: ["JasminPradhan", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["jasminpradhan", "mimowo", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 16
---

# Issue #6394: Restructure documentation for Admission and AdmissionChecks

## Description

This is a follow up to https://github.com/kubernetes-sigs/kueue/pull/5677

Currently the Admission page contains a section about the Provisioning AdmissionCheck: https://kueue.sigs.k8s.io/docs/concepts/admission/#provisioning-admissioncheck

This is a different approach than for MultiKueue admission check: https://kueue.sigs.k8s.io/docs/concepts/multikueue/

So, I'm considering we could:
- Extract the section on ProvReq to a dedicated page
- Move both pages (for ProvReq and MultiKueue) as subpages to Admission Check

## Timeline

### 2025-08-04T06:40:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3149320865)

cc @JasminPradhan @PBundyra @tenzen-y

- 2025-08-04T06:42:17Z · @mimowo referenced in PR [#5677](https://github.com/kubernetes-sigs/kueue/pull/5677)
- 2025-08-04T06:42:36Z · @mimowo changed the title from "Restructure documentation for Admission"
- 2025-08-04T06:42:46Z · @mimowo changed the title from "Restructure documentation for AdmissionChecks"

### 2025-08-04T14:26:12Z · @JasminPradhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3150955375)

/assign

- 2025-08-04T14:26:15Z · @k8s-ci-robot assigned @JasminPradhan

### 2025-08-04T21:03:30Z · @JasminPradhan commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3152401071)

Hi @mimowo ! Should I add this [ProvReq section](https://kueue.sigs.k8s.io/docs/concepts/admission/#provisioning-admissioncheck) to [this](https://kueue.sigs.k8s.io/docs/admission-check-controllers/provisioning/) page? 
Just want to make sure I'm updating the right place. Thanks!

### 2025-08-05T08:14:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3154045744)

My main intention was to document "Provisioning Request" and "MultiKueue" in the same way. 

So, I was thinking about moving the section as a subpage to the "Admission Check" page, along with MultiKueue:

```
Admiossion Check: 
- Provisioning Request
- MultiKueue
```
Alternatively, just make them all as top-level pages:
```
Admission Check
Provisioning Request
MultiKueue
```
@tenzen-y @PBundyra do you have any preferences?

### 2025-08-05T08:33:46Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3154104799)

What do you think about making `AdmissionCheck` subpage of `Concepts`, and then making ProvReq and MultiKueue subpages of AdmissionChecks

### 2025-08-05T08:56:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3154179595)

> What do you think about making AdmissionCheck subpage of Concepts, and then making ProvReq and MultiKueue subpages of AdmissionChecks

yes, that  was my proposal actually. I implicitly assumed we keep "Admission Checks" as a subpage to "Concepts" as currently, so to be more precise:
```
Concepts:
- Admiossion Check: 
  - Provisioning Request
  - MultiKueue
```

### 2025-08-05T12:20:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3154988643)

I'm wondering if we should have both in the following:

```
Concepts:
- Admission
- MultiKueue
- Admission Check: 
  - Provisioning Request
  - MultiKueue
```

In the Concepts.MultiKueue, I would describe MultiKueue functionality the same as today, which means no change.
In the Concepts.Admission Check.MultiKueue, I would describe how that works alongside our Admission Check mechanism.

### 2025-08-05T12:35:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3155035840)

sgtm

### 2025-08-05T12:41:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3155056609)

/kind documentation

- 2025-08-05T12:41:45Z · @k8s-ci-robot labels: added `kind/documentation`

### 2025-08-07T11:46:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3163808867)

And I think we could move the contents of https://kueue.sigs.k8s.io/docs/admission-check-controllers/  into the new place. We don't need "Admission Check controller" at the top-level IMO.

### 2025-08-08T05:21:39Z · @JasminPradhan commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3166614376)

> And I think we could move the contents of https://kueue.sigs.k8s.io/docs/admission-check-controllers/ into the new place. We don't need "Admission Check controller" at the top-level IMO.

How about structuring it like this?
```
Concepts:
- Admission
  - MultiKueue
  - ProvisioningRequest
    - Provisioning Admission Check Controller
  - (.. so on)
 ```

By doing this, we can remove the Admission Check Controller section from the top-level without affecting the Provisioning Admission Check Controller. MultiKueue Admission Mechanism can be added later, under MultiKueue. 

This way, each admission mechanism will have its own concepts organized under its respective section, reducing confusion.

### 2025-08-08T06:09:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3166687220)

This is a possible alternative, but I think the plan from https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3154988643 is already good, too.

```
Concepts:
- Admission
- MultiKueue
- Admission Check: 
  - Provisioning Request
  - MultiKueue
```

I think "Provisioning Admission Check Controller" should be merged with `Concepts.Admission.ProvisioningRequest`. I don't think a "Controller" deserves a page on its own as this is an implementation detail from the user perspective.

### 2025-08-08T07:49:49Z · @JasminPradhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3166899492)

Okay, got it!

- 2025-08-12T07:18:38Z · @JasminPradhan referenced in PR [#6553](https://github.com/kubernetes-sigs/kueue/pull/6553)

### 2025-08-12T07:31:45Z · @JasminPradhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3178072417)

Hey! I have opened the PR addressing this issue #6553. Please have a look.

### 2025-09-17T11:11:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3302499329)

/close 
addressed in https://github.com/kubernetes-sigs/kueue/pull/6553

Thank you 👍

- 2025-09-17T11:11:30Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6394#issuecomment-3302499576)
- 2025-09-17T11:11:30Z · @k8s-ci-robot closed this (completed)
