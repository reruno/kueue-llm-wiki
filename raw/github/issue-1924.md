---
kind: issue
number: 1924
title: "Investigate and use RetryWatcher (if feasible) to handle connections closed by the API server"
url: "https://github.com/kubernetes-sigs/kueue/issues/1924"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-03-28T09:20:41Z
updated: 2024-04-11T07:14:55Z
closed: 2024-04-11T07:14:54Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "mimowo", "trasc"]
mentioned: ["mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 9
---

# Issue #1924: Investigate and use RetryWatcher (if feasible) to handle connections closed by the API server

## Description

**What would you like to be cleaned**:

The craft in MultiKueue to handle error logging when API server closes the connection. Here is the upstream summary of the issue: https://github.com/kubernetes/client-go/issues/1340, and the corresponding summary in Kueue: https://github.com/kubernetes-sigs/kueue/pull/1823#issuecomment-2022454868. 

Until the issue is fixed upstream we could investigate the use of RetryWatcher, which seems to take care of that: https://github.com/kubernetes/kubernetes/blob/f4e246bc93ffb68b33ed67c7896c379efa4207e7/staging/src/k8s.io/client-go/tools/watch/retrywatcher.go#L211-L214. As a higher level abstraction it may also help us with other corner cases not discovered yet.

**Why is this needed**:

To simplify the code by eliminating our custom logic to do not log the errors. Here is the logic, which uses the `V(3).Info` instead of `Error` (or `V(2)`), which means we may actually be covering some real errors:  https://github.com/kubernetes-sigs/kueue/blob/c8078b507d3342c0a6c2772f0451ede7a2c04864/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L202-L207

## Timeline

- 2024-03-28T09:20:41Z · @mimowo labels: added `kind/cleanup`
- 2024-03-28T09:21:21Z · @mimowo referenced in PR [#1823](https://github.com/kubernetes-sigs/kueue/pull/1823)

### 2024-04-04T14:52:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1924#issuecomment-2037430655)

/assign @trasc

- 2024-04-04T14:52:52Z · @k8s-ci-robot assigned @trasc

### 2024-04-09T07:34:52Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1924#issuecomment-2044333328)

/assign

- 2024-04-09T07:34:54Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-04-09T07:35:33Z · @trasc unassigned @trasc

### 2024-04-09T11:09:37Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1924#issuecomment-2044748349)

@mimowo in case of multikueue we are doing the retry in any cases, what we can take from https://github.com/kubernetes/kubernetes/blob/f4e246bc93ffb68b33ed67c7896c379efa4207e7/staging/src/k8s.io/client-go/tools/watch/retrywatcher.go#L211-L214 is just skip the logging if `http.StatusGatewayTimeout, http.StatusInternalServerError`.

The problem in my opinion is that `http.StatusInternalServerError` is very generic in my opinion and I'm not sure which is better:
- Ignore all `http.StatusInternalServerError` and potentially miss error that is not related to this timeout.
- Keep it as is and continue to receive a "false positive" error until this gets a fix upstream.

### 2024-04-09T11:56:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1924#issuecomment-2044947783)

I see, if this is just for silencing the error, then I'm ok to park it.

I was hoping it could also replace our custom logic for retries, would it be feasible?

### 2024-04-09T13:59:54Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1924#issuecomment-2045248310)

We are already retrying, it's just a matter of logging.

### 2024-04-09T14:37:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1924#issuecomment-2045345383)

I know, but maybe it is worth to take a look how much we could simplify the code by reusing this helper? 

If we cannot simplify much then I guess we can close the issue, but the class seems to be solving a similar problem.

### 2024-04-10T05:51:48Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1924#issuecomment-2046586678)

The problem is that the helper wraps a different kind of `Watcher` interface.

- 2024-04-10T17:26:26Z · @mbobrovskyi referenced in PR [#1971](https://github.com/kubernetes-sigs/kueue/pull/1971)

### 2024-04-11T07:14:49Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1924#issuecomment-2049064553)

Let's not do this for now.
/close

- 2024-04-11T07:14:54Z · @k8s-ci-robot (bot): @trasc: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1924#issuecomment-2049064662)
- 2024-04-11T07:14:54Z · @k8s-ci-robot closed this (completed)
- 2026-10-31T00:16:41Z · @aburanrbx referenced in issue [#18115](https://github.com/kubernetes-sigs/kueue/issues/18115)
