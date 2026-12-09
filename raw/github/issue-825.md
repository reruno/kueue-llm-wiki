---
kind: issue
number: 825
title: "Missing rbac role for RayJob"
url: "https://github.com/kubernetes-sigs/kueue/issues/825"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-05-31T20:15:41Z
updated: 2023-06-06T18:56:34Z
closed: 2023-06-06T15:28:13Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["alculquicondor", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [832]
reactions: 0
comments: 5
---

# Issue #825: Missing rbac role for RayJob

## Description

**What happened**:

Job and MPIJob have roles in https://github.com/kubernetes-sigs/kueue/blob/main/config/components/rbac,
RayJobs don't have one

**What you expected to happen**:

RayJob should have roles

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

IIRC, these roles were manually created. Perhaps as output from kubebuilder, but they are not recreated with codegen.
Please double check.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-05-31T20:15:41Z · @alculquicondor labels: added `kind/bug`

### 2023-05-31T20:15:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/825#issuecomment-1570885315)

/assign @trasc

- 2023-05-31T20:15:49Z · @k8s-ci-robot assigned @trasc

### 2023-06-06T08:34:38Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/825#issuecomment-1578188649)

@alculquicondor , they look to be created manually. I, personally,  don't find the added value of having them to be significant. The important part, in my opinion, is to have the manager able to work with the job types which is done by kubebuilder. 

If we insist to have them, I could do it for rayJobs as well.

(also a more clean approach wold be to have `mpijob_editor_role.yaml` defined as an aggregate on `rbac.authorization.kubeflow.org/aggregate-to-kubeflow-mpijobs-admin: "true"`)

- 2023-06-06T14:47:38Z · @trasc referenced in PR [#832](https://github.com/kubernetes-sigs/kueue/pull/832)

### 2023-06-06T15:25:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/825#issuecomment-1578981356)

we do aggregate user roles using labels https://github.com/kubernetes-sigs/kueue/blob/6e3852c9c5eec15d3454f6b37c54d952e989248f/config/components/rbac/job_editor_role.yaml#L6-L8

- 2023-06-06T15:28:14Z · @k8s-ci-robot closed this (completed)

### 2023-06-06T17:48:46Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/825#issuecomment-1579206582)

> we do aggregate user roles using labels
> 
> https://github.com/kubernetes-sigs/kueue/blob/6e3852c9c5eec15d3454f6b37c54d952e989248f/config/components/rbac/job_editor_role.yaml#L6-L8

What I meant to say was that in something like `mpijob_editor_role.yaml` intead of writing Kinds and verbes, write an aggregator rule that selects the "official" (defined in kubeflow) mpijob-editor role.

### 2023-06-06T18:56:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/825#issuecomment-1579291571)

Ah, I see what you mean.

yeah, I would be ok dropping the individual roles from the frameworks that provide them and add the selector to the aggregated role.
