---
kind: issue
number: 947
title: "Feature Request: Python Examples"
url: "https://github.com/kubernetes-sigs/kueue/issues/947"
state: closed
state_reason: completed
author: vsoch
author_association: CONTRIBUTOR
created: 2023-07-05T07:54:34Z
updated: 2023-07-06T22:25:05Z
closed: 2023-07-06T22:25:05Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "tenzen-y", "vsoch"]
mentioned: ["vsoch"]
issue_type: null
parent: null
sub_issues: []
closed_by: [950, 962]
reactions: 0
comments: 5
---

# Issue #947: Feature Request: Python Examples

## Description

**What would you like to be added**:

A handle to interact with Kueue from Python.

**Why is this needed**:

Kueue is a nice interface for multi-tenancy running of jobs (and CRDs that implement them) but for extending it easily to workflow tools, we would ideally be able to programmatically control it one level up, meaning the workflow tool with a DAG would generate and submit jobs in a logical way on behalf of the user.

**Completion requirements**:

I would say completion requirements should include:

- [ ] An automated generation of the Python SDK (with tests)
- [ ] Basic examples for usage

This enhancement requires the following artifacts:

I'm not sure about the below - likely we don't need a design doc if we use an automated tool, nor do we need an API change. Docs would make sense!

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-05T07:54:35Z · @vsoch labels: added `kind/feature`

### 2023-07-05T07:58:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/947#issuecomment-1621236551)

@vsoch Does that mean that you would like to manage ClusterQueue, LocalQueue, ResourceFlavor, and Workload by workflows?

### 2023-07-05T08:04:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/947#issuecomment-1621244475)

I'm not sure of use cases in which batch-users want to operate ClusterQueue, LocalQueue, ResourceFlavor, and Workload by workflows.

### 2023-07-05T12:09:55Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/947#issuecomment-1621631351)

Perhaps the need is even easier then - we just need examples of using the Kubernetes Python SDK to submit labeled jobs / MiniCluster, etc. that will be given to batch. Yes, I do think it would be nice to have a handle to the different queues / resource flavors (because this could be useful in the context of running workflows)  but it sounds like you do not agree.

### 2023-07-05T12:16:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/947#issuecomment-1621641016)

In general, end-users (the ones running workflows) shouldn't need to deal with the queues or quotas. So this mostly makes sense just for the job objects (Job, MPIJob, etc). For Job, you should be able to use the generic k8s python client. For other CRDs, you can still use the generic python client, but for more "native" support, I would expect you to use the python client from the respective CRD. I know MPIJob has one.

In any case, I agree that examples would be useful. I would welcome a PR to the documentation.

### 2023-07-05T12:20:50Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/947#issuecomment-1621647575)

Yep I like that idea too - will get in some examples hopefully this week. Thanks to you both!

- 2023-07-05T20:43:24Z · @vsoch changed the title from "Feature Request: Python SDK"
- 2023-07-05T20:45:33Z · @vsoch referenced in PR [#950](https://github.com/kubernetes-sigs/kueue/pull/950)
- 2023-07-06T22:25:05Z · @k8s-ci-robot closed this (completed)
- 2023-07-07T22:23:16Z · @vsoch referenced in PR [#962](https://github.com/kubernetes-sigs/kueue/pull/962)
