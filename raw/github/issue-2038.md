---
kind: issue
number: 2038
title: "Fix transitions of Requeued condition"
url: "https://github.com/kubernetes-sigs/kueue/issues/2038"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-23T06:40:20Z
updated: 2024-05-03T19:04:10Z
closed: 2024-05-03T19:04:09Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "mimowo"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2063, 2143]
reactions: 0
comments: 3
---

# Issue #2038: Fix transitions of Requeued condition

## Description

The `Requeued` condition should transition to `False` in the following scenarios:

- When workload.spec.active=false. It should return to True when it's reactivated.
- When evicted due to WaitForPodsReady, the workload will temporarily be in backoff. During this time, Requeued should be false.

As per [comment](https://github.com/kubernetes-sigs/kueue/pull/1977#discussion_r1574949456).

## Timeline

- 2024-04-23T06:40:20Z · @mimowo labels: added `kind/cleanup`
- 2024-04-23T06:42:24Z · @mimowo referenced in PR [#1977](https://github.com/kubernetes-sigs/kueue/pull/1977)

### 2024-04-23T07:11:02Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2038#issuecomment-2071588308)

/assign

- 2024-04-23T07:11:04Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-04-23T07:12:16Z · @mimowo changed the title from "Fix transitions of Requeued conditions"

### 2024-04-23T13:26:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2038#issuecomment-2072323018)

Also, once the transitions are fixed, we can use the timestamp of the `Requeued` condition for scheduling sorting.

### 2024-04-23T14:05:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2038#issuecomment-2072410051)

One thing to keep in mind regarding the transition after backoff:
Currently, the backoff is acted on in the event handlers. This is fine, as it's a quick in-memory operation.
OTOH, doing an API update within an event handler is not acceptable. So the update needs to happen somewhere inside the `Reconcile` method.

If you wanna bounce some ideas of how to get that implemented, feel free to reach out to me or @mimowo over slack.

- 2024-04-25T08:14:46Z · @mbobrovskyi referenced in PR [#2063](https://github.com/kubernetes-sigs/kueue/pull/2063)
- 2024-05-03T19:04:10Z · @k8s-ci-robot closed this (completed)
- 2024-05-06T12:51:56Z · @mbobrovskyi referenced in PR [#2143](https://github.com/kubernetes-sigs/kueue/pull/2143)
