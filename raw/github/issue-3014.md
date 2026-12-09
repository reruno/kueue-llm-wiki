---
kind: issue
number: 3014
title: "Optimize waiting for API to poll REST mapper only when the CRD is installed"
url: "https://github.com/kubernetes-sigs/kueue/issues/3014"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-09T07:41:44Z
updated: 2024-09-09T13:04:40Z
closed: 2024-09-09T13:04:39Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "christianzaccaria", "tenzen-y", "varshaprasad96"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #3014: Optimize waiting for API to poll REST mapper only when the CRD is installed

## Description

**What would you like to be added**:

An optimization to the CRD tracker https://github.com/kubernetes-sigs/kueue/blob/7fed1235a645da375c332c470ecd4b9be6971322/pkg/controller/jobframework/setup.go#L123 to start the polling for REST mapper only when the CRD is installed.

**Why is this needed**:

- reduce the amount of logging for not installed CRDs
- shorten the time for the API to be ready - currently due to the exponential backoff the detection of API is likely to take 2min (max period). if we start active polling after the CRD is installed the REST mapper will be detected quickly.

## Timeline

- 2024-09-09T07:41:44Z · @mimowo labels: added `kind/feature`

### 2024-09-09T07:41:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3014#issuecomment-2337364053)

/cc @ChristianZaccaria @alculquicondor @tenzen-y

### 2024-09-09T07:43:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3014#issuecomment-2337366735)

This is a follow up to https://github.com/kubernetes-sigs/kueue/pull/2574
/cc @varshaprasad96

### 2024-09-09T13:00:07Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3014#issuecomment-2338062882)

Once we migrate from manually polling to reconcilers (https://github.com/kubernetes-sigs/kueue/issues/2837), this is not needed Isn't it?

### 2024-09-09T13:04:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3014#issuecomment-2338073320)

I would rather say this is a duplicate as I missed the other one. 
/close

- 2024-09-09T13:04:39Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3014#issuecomment-2338073518)
- 2024-09-09T13:04:39Z · @k8s-ci-robot closed this (completed)
