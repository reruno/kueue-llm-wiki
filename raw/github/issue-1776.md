---
kind: issue
number: 1776
title: "A mechanism to list the Workloads that are admitted and not finished"
url: "https://github.com/kubernetes-sigs/kueue/issues/1776"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-02-27T18:48:38Z
updated: 2024-08-15T07:18:42Z
closed: 2024-08-15T07:18:41Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "astefanutti", "KunWuLuan", "tenzen-y"]
mentioned: ["kunwuluan"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 21
---

# Issue #1776: A mechanism to list the Workloads that are admitted and not finished

## Description

**What would you like to be added**:

Some way of querying the list of Workloads that are still "running", that is, they are admitted and don't have a Finished condition. Querying by ClusterQueue would be ideal too.

Some options (not necessarily exclusive to each other):
- The kueue CLI
- A visibility endpoint.
- Is there a way to do this just with a kubectl jsonpath?

**Why is this needed**:

For basic diagnostics of the state of the cluster.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change?
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-02-27T18:48:38Z · @alculquicondor labels: added `kind/feature`

### 2024-02-27T18:52:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1967389665)

Do you expect that we extend the on-demand visibility server or save information on any CustomResource like ClusterQueue?

### 2024-02-27T18:53:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1967391710)

I don't think we should save it. This is more for on-demand queries.

### 2024-02-27T18:55:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1967393659)

> I don't think we should save it. This is more for on-demand queries.

It makes sense.

### 2024-02-28T08:27:34Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1968464243)

Tangentially, do you think adding a `running_worloads` metric could be useful too?

### 2024-02-28T08:30:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1968468048)

> Tangentially, do you think adding a `running_worloads` metric could be useful too?

Does it mean Prometheus metric?

### 2024-02-28T08:32:09Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1968470879)

> > Tangentially, do you think adding a `running_worloads` metric could be useful too?
> 
> Does it mean Prometheus metric?

Yes, a Prometheus metric, that would complement the existing `pending_workloads` metric.

### 2024-02-28T14:47:32Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1969144827)

we already have it https://github.com/kubernetes-sigs/kueue/blob/9afd7e6aadd49e2c44fcafb67b11cf78c5d751ae/pkg/metrics/metrics.go#L120-L126

### 2024-02-28T16:37:04Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1969384723)

> we already have it
> 
> https://github.com/kubernetes-sigs/kueue/blob/9afd7e6aadd49e2c44fcafb67b11cf78c5d751ae/pkg/metrics/metrics.go#L120-L126

Ah right, this is the one, thanks!

### 2024-02-28T17:18:36Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1969472245)

Would you like to propose something for this area? Maybe along the lines of a new visibility endpoint?

### 2024-02-28T17:59:05Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1969542094)

Yes. Do you want it to be initially proposed as a KEP?

### 2024-02-28T18:03:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1969549545)

Given that it's an API change, a KEP would be good.

### 2024-02-28T19:25:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-1969691905)

Feel free to assign yourself with `/assign`.
Since you joined this org, the command should work well :)

### 2024-04-25T07:28:07Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-2076546233)

If no one working for this, I can help.

### 2024-04-25T07:29:44Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-2076548964)

@KunWuLuan I haven't got the chance to work on it. Feel free to assign it to you.

- 2024-04-29T18:01:18Z · @alculquicondor referenced in PR [#2093](https://github.com/kubernetes-sigs/kueue/pull/2093)

### 2024-05-06T03:38:25Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-2095136974)

Do we still need the new endpoints if we already have the KueueCtl?

### 2024-05-06T12:35:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-2095919430)

Maybe less so? One slight advantage would be to filter on the server side.

But maybe it would add unnecessary load to the kueue binary?

- 2024-05-07T02:14:29Z · @KunWuLuan referenced in PR [#2145](https://github.com/kubernetes-sigs/kueue/pull/2145)
- 2024-08-04T13:12:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-2267538952)
- 2024-08-04T13:12:57Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-08-14T16:19:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-2289232993)

/remove-lifecycle stale

- 2024-08-14T16:19:50Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-08-14T17:23:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-2289395961)

This is supported using kueuectl https://kueue.sigs.k8s.io/docs/reference/kubectl-kueue/commands/kueuectl_list/kueuectl_list_workload/

Should we close this?

### 2024-08-15T07:18:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-2290801911)

> This is supported using kueuectl https://kueue.sigs.k8s.io/docs/reference/kubectl-kueue/commands/kueuectl_list/kueuectl_list_workload/
> 
> Should we close this?

Oh, you're right. Let me close this.
/close

- 2024-08-15T07:18:41Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1776#issuecomment-2290801995)
- 2024-08-15T07:18:41Z · @k8s-ci-robot closed this (completed)
