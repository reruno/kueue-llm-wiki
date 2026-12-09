---
kind: issue
number: 3359
title: "Delete redundant retry logic in multikueue controller"
url: "https://github.com/kubernetes-sigs/kueue/issues/3359"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-10-29T12:24:46Z
updated: 2024-11-06T19:49:31Z
closed: 2024-11-06T19:49:31Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "PBundyra", "tenzen-y"]
mentioned: ["mbobrovskyi", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3470]
reactions: 0
comments: 6
---

# Issue #3359: Delete redundant retry logic in multikueue controller

## Description

**What would you like to be cleaned**:
Multikueue controller sets AdmissionCheck to Pending after it was set to Retry. Workload controller already does, after the #3323 

**Why is this needed**:
Cleanup

## Timeline

- 2024-10-29T12:24:46Z · @PBundyra labels: added `kind/cleanup`

### 2024-10-29T12:27:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3359#issuecomment-2444072275)

/cc @mbobrovskyi @tenzen-y

### 2024-10-29T12:32:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3359#issuecomment-2444083198)

@PBundyra Will you work on this part of https://github.com/kubernetes-sigs/kueue/issues/3231?
Or separately?

### 2024-10-29T12:35:26Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3359#issuecomment-2444090031)

> @PBundyra Will you work on this part of #3231? Or separately?

I believe it should be approached separately

### 2024-10-29T12:37:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3359#issuecomment-2444093470)

> > @PBundyra Will you work on this part of #3231? Or separately?
> 
> I believe it should be approached separately

That makes sense. In that case, you can focus on #3231, and anyone can help with this issue.

### 2024-10-29T12:49:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3359#issuecomment-2444121137)

FYI I summarized the redundant code in the https://github.com/kubernetes-sigs/kueue/issues/3351#issuecomment-2444059575.

### 2024-10-30T10:16:53Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3359#issuecomment-2446457231)

/assign

- 2024-10-30T10:16:56Z · @k8s-ci-robot assigned @mszadkow
- 2024-11-06T08:47:50Z · @mszadkow referenced in PR [#3470](https://github.com/kubernetes-sigs/kueue/pull/3470)
- 2024-11-06T19:49:31Z · @k8s-ci-robot closed this (completed)
