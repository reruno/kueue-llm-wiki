---
kind: issue
number: 6772
title: "Improve emitting logs and metrics in the HA setup"
url: "https://github.com/kubernetes-sigs/kueue/issues/6772"
state: closed
state_reason: completed
author: mwysokin
author_association: MEMBER
created: 2025-09-09T12:57:18Z
updated: 2025-12-17T08:38:10Z
closed: 2025-12-17T08:38:10Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["amy", "IrvingMg", "mimowo", "mwysokin", "tenzen-y"]
mentioned: ["mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8080]
reactions: 0
comments: 9
---

# Issue #6772: Improve emitting logs and metrics in the HA setup

## Description

**What would you like to be added**:
I'd like to propose that we modify our existing HA behavior where we all Kueue replicas in a multi-replica setup emit logs and metrics. A solution to that would be to stop emitting logs and metrics from follower replicas or to have some kind of field in the logs and metrics to know whether they come from the leader or the followers.

**Why is this needed**:
Because we don't attach any information to the logs whether they were emitted by the leader or followers it gets unnecessarily noisy when browsing or searching through logs.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-09-09T12:57:20Z · @mwysokin labels: added `kind/feature`

### 2025-09-14T04:31:08Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6772#issuecomment-3289177825)

/cc

### 2025-10-07T12:51:33Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6772#issuecomment-3376756459)

@mimowo @tenzen-y WDYT?

### 2025-10-07T12:54:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6772#issuecomment-3376767463)

For the scheduler and controller, we can emit the logs, I guess.
But, for webhook servers, it would be better to keep output logs since in HA mode, all webhook server replicas actually process and handle requests.

### 2025-10-07T12:55:53Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6772#issuecomment-3376773357)

What if we always have a tag that states whether the log was emitted by the leader or followers?

### 2025-10-07T13:04:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6772#issuecomment-3376805536)

> What if we always have a tag that states whether the log was emitted by the leader or followers?

That seems helpful to understand logs more precisely.
Once we implement the mechanism to dynamically obtain the information on whether the replica is a leader or a follower, we can provide the replica role information throughout loggers.
Because the loggers are initialized in the manager startup phase.
So I guess we need to reinitialize loggers based on leader replica change events.

### 2025-10-07T13:06:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6772#issuecomment-3376812374)

> A solution to that would be to stop emitting logs and metrics from follower replicas or to have some kind of field in the logs and metrics to know whether they come from the leader or the followers.

Let's go with the second proposal of the field. The logs from followers may still be useful because:
- the followers execute the webhook code
- the followers keep track of the cache events, so if cache gets out of sync we want to have a tool to investigate why

### 2025-10-08T07:33:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6772#issuecomment-3380129513)

Ok, so there is the `LogConstructor` option which could be used when wiring a controller, eg [here](https://github.com/kubernetes-sigs/kueue/blob/ad4a71fd5b93bdc2dc57cdfbd9d34eb9c638f3af/pkg/controller/core/cohort_controller.go#L101-L104).

It would require also Kueue to get into the leader election "state" changes, but should be possible.

Alternatively, I'm wondering if there is an option to add this capability to the controller-runtime as "native". controller-runtime already injects a bunch of key-value pairs and is aware of the leader election.

- 2025-10-08T08:15:49Z · @mimowo referenced in kubernetes-sigs/controller-runtime issue [#3342](https://github.com/kubernetes-sigs/controller-runtime/issues/3342)

### 2025-10-08T08:17:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6772#issuecomment-3380277813)

x-referencing the question: https://github.com/kubernetes-sigs/controller-runtime/issues/3342

### 2025-12-02T14:24:49Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6772#issuecomment-3602320755)

/assign

- 2025-12-02T14:24:51Z · @k8s-ci-robot assigned @IrvingMg
- 2025-12-04T16:51:56Z · @IrvingMg referenced in PR [#8080](https://github.com/kubernetes-sigs/kueue/pull/8080)
- 2025-12-05T21:35:32Z · @IrvingMg referenced in PR [#8107](https://github.com/kubernetes-sigs/kueue/pull/8107)
- 2025-12-10T09:42:10Z · @IrvingMg referenced in PR [#8159](https://github.com/kubernetes-sigs/kueue/pull/8159)
- 2025-12-10T12:30:08Z · @IrvingMg referenced in PR [#8166](https://github.com/kubernetes-sigs/kueue/pull/8166)
- 2025-12-17T08:38:10Z · @k8s-ci-robot closed this (completed)
