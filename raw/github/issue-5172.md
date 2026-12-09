---
kind: issue
number: 5172
title: "[Documentation] Describe the two-step admission cycle with ProvisioningRequest"
url: "https://github.com/kubernetes-sigs/kueue/issues/5172"
state: open
author: "PBundyra"
author_association: MEMBER
created: 2025-05-06T13:24:33Z
updated: 2026-10-15T08:22:53Z
closed: null
labels: ["good first issue", "help wanted", "kind/documentation"]
milestone: null
assignees: ["JasminPradhan"]
participants: ["7xuanlu", "JasminPradhan", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["jasminpradhan", "mimowo", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #5172: [Documentation] Describe the two-step admission cycle with ProvisioningRequest

## Description

**What would you like to be cleaned**:
Relying on those KEPs:
- [Two-step admission](https://github.com/kubernetes-sigs/kueue/tree/main/keps/993-two-phase-admission)
- [ProvisioningRequest support](https://github.com/kubernetes-sigs/kueue/tree/main/keps/1136-provisioning-request-support)
extend existing documentation with the description and a diagram of admission cycle including ProvisionigRequest happpy path and retries

**Why is this needed**:

## Timeline

- 2025-05-06T13:24:34Z · @PBundyra labels: added `kind/cleanup`

### 2025-05-06T13:26:04Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5172#issuecomment-2854580135)

/kind documentation
/good-first-issue

- 2025-05-06T13:26:07Z · @k8s-ci-robot (bot): @PBundyra: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/5172#issuecomment-2854580242)
- 2025-05-06T13:26:07Z · @k8s-ci-robot labels: added `kind/documentation`, `good first issue`, `help wanted`
- 2025-05-06T13:26:38Z · @PBundyra referenced in issue [#3473](https://github.com/kubernetes-sigs/kueue/issues/3473)

### 2025-05-07T15:09:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5172#issuecomment-2858982255)

/remove-kind cleanup

- 2025-05-07T15:09:07Z · @k8s-ci-robot labels: removed `kind/cleanup`

### 2025-06-04T17:53:54Z · @JasminPradhan commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5172#issuecomment-2940894798)

Hi @PBundyra @tenzen-y  ! I’m new to open source and would love to work on this issue. I have been reading the KEPs, but I’d appreciate some guidance to work on this:

Is there a specific section or file where you’d like the documentation added?
Is there any style or format to be followed for the diagram?
Is this the documentation - https://kueue.sigs.k8s.io/docs/  where the changes are to be reflected?  Or we are to make changes in the  above mentioned markdown files?
Thanks in advance for your help!

### 2025-06-09T11:34:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5172#issuecomment-2955530167)

@JasminPradhan Hello. Thank you for interesting this issue.
We intended to refine the ProvReq state transition diagram with RetryStrategy: https://kueue.sigs.k8s.io/docs/tasks/troubleshooting/troubleshooting_provreq/#what-is-the-current-state-of-my-provisioning-request

The diagram is stored in https://github.com/kubernetes-sigs/kueue/blob/main/site/static/images/prov-req-states.svg

@PBundyra Do you have any thoughts?

### 2025-06-12T10:42:15Z · @PBundyra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5172#issuecomment-2966100054)

Hi @JasminPradhan, thanks for reaching out!

> Is there a specific section or file where you’d like the documentation added?
Is there any style or format to be followed for the diagram?
Is this the documentation - https://kueue.sigs.k8s.io/docs/ where the changes are to be reflected? Or we are to make changes in the above mentioned markdown files?

I was considering extending `Admission` section [here](https://kueue.sigs.k8s.io/docs/concepts/#admission). You can do so be editing [this file](https://github.com/kubernetes-sigs/kueue/blob/main/site/content/en/docs/concepts/_index.md).

As for the style, there are some k8s documentation guides but I'd say we follow them rather loosely in Kueue documentation. Maybe @tenzen-y will have some more thoughts about it.

In the first iteration I would focus only on describing the two-step admission with an example of Provisioning AdmissionCheck. 

Later on  it would be super beneficial to describe admission cycle with [TAS](https://github.com/kubernetes-sigs/kueue/blob/main/keps/2724-topology-aware-scheduling/README.md#support-for-provisioningrequests)

cc @mimowo

### 2025-06-12T11:32:03Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5172#issuecomment-2966274398)

> I was considering extending Admission section [here](https://kueue.sigs.k8s.io/docs/concepts/#admission). You can do so be editing [this file](https://github.com/kubernetes-sigs/kueue/blob/main/site/content/en/docs/concepts/_index.md).

Makes sense, we are missing for sure a note about the 2-phase admission cycle in the concepts page 

I think we also need some more hands on tutorial with examples on setting up CQ with ProvReq in https://kueue.sigs.k8s.io/docs/tasks/manage/, but this could be another follow up (possibly another issue).

### 2025-06-16T12:18:42Z · @JasminPradhan commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5172#issuecomment-2976439284)

Thank you so much for the detailed guidance, @PBundyra , @tenzen-y , and @mimowo !

I’ll begin by extending the Admission section in the concepts page, describing the two-step admission as suggested. I'll make the edits to the linked file accordingly.

Also noted the suggestion about describing the admission cycle with TAS — I’ll keep that in mind for a follow-up iteration.
And yes, a tutorial with examples on setting up CQ with ProvReq sounds like a great enhancement too — happy to work on that in a follow-up PR if that’s helpful.

### 2025-06-17T20:02:50Z · @JasminPradhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5172#issuecomment-2981673194)

/assign

- 2025-06-17T20:02:53Z · @k8s-ci-robot assigned @JasminPradhan
- 2025-06-17T20:31:11Z · @JasminPradhan referenced in PR [#5677](https://github.com/kubernetes-sigs/kueue/pull/5677)

### 2025-06-18T17:59:57Z · @JasminPradhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5172#issuecomment-2985229723)

Hi @mimowo @tenzen-y @PBundyra ! Based on our earlier discussions, I’ve added the updates to the Admission section as suggested. I have also fixed a few broken links in the page as part of this PR. Feedback on correctness  is very welcome. Thank you for reviewing!

### 2026-10-15T08:22:53Z · @7xuanlu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5172#issuecomment-6187762487)

Hi, I'd like to pick up what's left here.

From the thread: #5677 added `site/content/en/docs/concepts/admission.md` with the two-phase admission cycle, and #6553 restructured it. 

What still looks open from me
- a hands-on task page for a ClusterQueue with a ProvisioningRequest admission check under `docs/tasks/manage/` (@mimowo's suggestion)
- updating `prov-req-states.svg` for RetryStrategy (@tenzen-y)
- the admission cycle with TAS (@PBundyra)

I'd like to start with the task page. Rough outline: prerequisites (cluster autoscaler with ProvisioningRequest support), create a ProvisioningRequestConfig, create the AdmissionCheck, reference it from the ClusterQueue, submit a Job, then what to look at in the Workload's admission check states and in the ProvisioningRequest object, plus a link to troubleshooting. The diagram update could be a second PR.

Does that sound right, or is any of this already covered or in progress?

- 2026-10-22T17:39:24Z · @saylee21 referenced in PR [#17641](https://github.com/kubernetes-sigs/kueue/pull/17641)
