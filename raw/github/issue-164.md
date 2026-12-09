---
kind: issue
number: 164
title: "Use server-side apply for admission?"
url: "https://github.com/kubernetes-sigs/kueue/issues/164"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-03-30T13:39:44Z
updated: 2022-08-19T16:35:53Z
closed: 2022-08-19T16:35:53Z
labels: ["kind/feature", "priority/backlog", "kind/productionization"]
milestone: null
assignees: ["alculquicondor"]
participants: ["ahg-g", "alculquicondor", "denkensk", "lavalamp"]
mentioned: ["lavalamp"]
issue_type: null
parent: null
sub_issues: []
closed_by: [337]
reactions: 1
comments: 8
---

# Issue #164: Use server-side apply for admission?

## Description

**What would you like to be added**:

Today, we use Update to admit a workload. If the workload resource version has changed, this request fails. This is good, it might prevent us from double scheduling if the workload is updated while we are scheduling an older version of it.

However, the update happens asynchronously. The workload is no longer at the queue, so a followup scheduling cycle might schedule a workload with lower priority.

SSA might allows to just modify the admission section and hopefully only fail if there is a conflict in there.

**Why is this needed**:

To guarantee priority when admitting workloads.

## Timeline

- 2022-03-30T13:39:44Z · @alculquicondor labels: added `kind/feature`

### 2022-03-30T13:52:13Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/164#issuecomment-1083167987)

Can we re-get it before update? For latest version
And check for the admission if existed or other needed before upadting.

### 2022-03-30T17:04:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/164#issuecomment-1083394946)

I had a brief chat with @lavalamp. This is one of the points of SSA, so we should try to use it.

These are the options to fail if something changed:

1. you can "try" to set the generation field. That will cause the request to fail if the generation is different, since you can't change that field. As opposed to "resourceVersion" that covers the whole object (metadata and status included), the generation only covers the spec. This is great, because it would fail if something changed the resource requests or affinities, etc.
2. you can use the "fail on conflict" option and set the fields which you want to ensure don't change. This only works if the fields you want to change are unowned or already owned by you (this should be the case for the `.spec.admission`).

I think we should use SSA. Otherwise we are implementing conflict detection in the client, which will always have a chance to be outdated, even if we just got the object.

### 2022-03-30T17:29:08Z · @lavalamp commented · [link](https://github.com/kubernetes-sigs/kueue/issues/164#issuecomment-1083420702)

If you decide to fail on conflicts, you need a mechanism to notice when someone is trying to own your field. (Usually controllers ignore conflicts because it's more useful for humans to get the conflict messages.)

### 2022-04-04T01:43:01Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/164#issuecomment-1087025901)

It seems to me that option 1 is the better choice; we should fail to set the admission field if the workload spec changed.

### 2022-04-05T15:39:21Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/164#issuecomment-1088885226)

Is this complicated to do? or just a flag we pass to the update call?

### 2022-04-05T16:01:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/164#issuecomment-1088928368)

There is a special client for it. It might just be a week of experimentation + implementation.

- 2022-04-06T14:42:04Z · @alculquicondor referenced in PR [#179](https://github.com/kubernetes-sigs/kueue/pull/179)

### 2022-04-11T21:55:29Z · @lavalamp commented · [link](https://github.com/kubernetes-sigs/kueue/issues/164#issuecomment-1095606517)

Fail or not on conflicts is just a flag passed to the special client (which was put together with existing controllers converting over to use it in mind; let us know how it goes).

- 2022-04-13T02:11:05Z · @ahg-g labels: added `kind/productionization`
- 2022-04-13T02:20:33Z · @ahg-g labels: added `priority/backlog`
- 2022-04-15T14:38:25Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-05-02T13:52:00Z · @alculquicondor referenced in issue [#241](https://github.com/kubernetes-sigs/kueue/issues/241)
- 2022-06-06T15:15:26Z · @alculquicondor changed the title from "Should we use server-side apply for admission?"

### 2022-08-11T21:01:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/164#issuecomment-1212488055)

/assign
I'll try to get this done.

- 2022-08-11T21:01:11Z · @k8s-ci-robot assigned @alculquicondor
- 2022-08-16T20:09:56Z · @alculquicondor referenced in PR [#337](https://github.com/kubernetes-sigs/kueue/pull/337)
- 2022-08-19T16:35:53Z · @k8s-ci-robot closed this (completed)
