---
kind: issue
number: 2502
title: "cleanup manipulation of CQ/Cohort resource accounting in tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/2502"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-06-28T15:52:36Z
updated: 2024-11-20T13:43:51Z
closed: 2024-11-20T13:43:49Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow", "vladikkuzn", "highpon"]
participants: ["alculquicondor", "gabesaba", "highpon", "mszadkow", "vladikkuzn"]
mentioned: ["gabesaba", "highpon", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #2502: cleanup manipulation of CQ/Cohort resource accounting in tests

## Description

**What would you like to be cleaned**:
We sometimes manipulate the internal accounting of ClusterQueue and Cohort snapshots. This is brittle. Quota/Lending Limit/Borrowing Limit/Usage should be set by calling public api methods, or by defining the CQs/Cohorts via API objects, adding to cache, and creating snapshot (see #2486 for an example).

See this thread https://github.com/kubernetes-sigs/kueue/pull/2486#discussion_r1658747058

**Why is this needed**:
Tests are brittle, and make cache/snapshot hard to update

## Timeline

- 2024-06-28T15:52:36Z · @gabesaba labels: added `kind/cleanup`
- 2024-06-28T15:52:44Z · @gabesaba referenced in PR [#2486](https://github.com/kubernetes-sigs/kueue/pull/2486)

### 2024-06-28T17:16:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2197355041)

Also https://github.com/kubernetes-sigs/kueue/pull/2486#discussion_r1658976669

### 2024-07-08T07:38:04Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2213253979)

We also test against internal state of usage/quotas/limits. I will link those cleanup PRs to this issue as well.

- 2024-07-08T07:44:09Z · @gabesaba referenced in PR [#2545](https://github.com/kubernetes-sigs/kueue/pull/2545)
- 2024-07-09T13:56:03Z · @gabesaba referenced in PR [#2562](https://github.com/kubernetes-sigs/kueue/pull/2562)
- 2024-07-09T14:50:24Z · @gabesaba referenced in PR [#2563](https://github.com/kubernetes-sigs/kueue/pull/2563)
- 2024-07-10T12:56:55Z · @gabesaba referenced in PR [#2571](https://github.com/kubernetes-sigs/kueue/pull/2571)
- 2024-07-11T12:27:28Z · @gabesaba referenced in PR [#2583](https://github.com/kubernetes-sigs/kueue/pull/2583)
- 2024-07-15T09:21:09Z · @gabesaba referenced in PR [#2610](https://github.com/kubernetes-sigs/kueue/pull/2610)

### 2024-07-15T14:45:50Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2228679747)

- [ ] [clusterqueue_test.go](https://github.com/kubernetes-sigs/kueue/blob/32e3c3313439091f9db58b55ec595a9925103abe/pkg/cache/clusterqueue_test.go#L97-L315)
- [ ] [flavorassigner_test.go](https://github.com/kubernetes-sigs/kueue/blob/32e3c3313439091f9db58b55ec595a9925103abe/pkg/scheduler/flavorassigner/flavorassigner_test.go#L1954-L1957)

These are the (hopefully) last two remaining. See https://github.com/kubernetes-sigs/kueue/pull/2583 for a complete example of refactoring test, changing ClusterQueueSnapshot to API type, and representing cohort capacity/usage via use of a 2nd cluster queue.

### 2024-07-20T17:19:25Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2241234739)

/assign

- 2024-07-20T17:19:27Z · @k8s-ci-robot assigned @highpon
- 2024-07-21T07:38:44Z · @highpon referenced in PR [#2655](https://github.com/kubernetes-sigs/kueue/pull/2655)

### 2024-07-22T13:20:27Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2242946275)

Thanks for helping with the cleanup, @highpon! Will you also be fixing flavorassigner_test.go?

### 2024-07-22T15:07:35Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2243193628)

Yes! I would love to work with you on `flavorassigner_test.go` as well!

### 2024-08-01T07:23:43Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2262236705)

Hi @highpon, will you still cleanup `flavorassigner_test.go`? If not, I will see if @vladikkuzn can work on it

- 2024-08-01T17:43:43Z · @highpon referenced in PR [#2749](https://github.com/kubernetes-sigs/kueue/pull/2749)

### 2024-08-01T17:45:31Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2263620805)

@gabesaba 
Sorry for the delay in responding!
I have now refactored the file up to the halfway point.
Three tests are failing. After fixing them, I will change the [PR](https://github.com/kubernetes-sigs/kueue/pull/2749) from Draft to Open.

### 2024-08-20T07:37:46Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2298176998)

Discussed over Slack with @highpon. @vladikkuzn, could you complete the remaining cleanup please?

/assign @vladikkuzn

- 2024-08-20T07:37:48Z · @k8s-ci-robot assigned @vladikkuzn
- 2024-08-27T12:39:10Z · @gabesaba referenced in PR [#2889](https://github.com/kubernetes-sigs/kueue/pull/2889)

### 2024-10-11T10:49:45Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2407149626)

/assign

- 2024-10-11T10:49:46Z · @k8s-ci-robot assigned @mszadkow
- 2024-10-31T13:17:24Z · @gabesaba referenced in PR [#3398](https://github.com/kubernetes-sigs/kueue/pull/3398)

### 2024-11-05T12:10:27Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2457004935)

@gabesaba can we close this issue now?

### 2024-11-20T13:43:45Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2488623860)

> @gabesaba can we close this issue now?

Missed this message when OOO. Yes, we can close it. Thank you for the cleanup!

/close

- 2024-11-20T13:43:49Z · @k8s-ci-robot closed this (completed)
- 2024-11-20T13:43:50Z · @k8s-ci-robot (bot): @gabesaba: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2502#issuecomment-2488624041)
