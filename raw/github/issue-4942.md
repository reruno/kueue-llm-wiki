---
kind: issue
number: 4942
title: "Promote the LocalQueueDefaulting feature to Beta in 0.12"
url: "https://github.com/kubernetes-sigs/kueue/issues/4942"
state: closed
state_reason: completed
author: "dgrove-oss"
author_association: MEMBER
created: 2025-04-11T20:15:04Z
updated: 2025-05-06T18:25:18Z
closed: 2025-05-06T18:25:18Z
labels: ["kind/feature"]
milestone: null
assignees: ["dgrove-oss", "MaysaMacedo"]
participants: ["dgrove-oss", "kannon92", "MaysaMacedo", "mimowo", "tenzen-y"]
mentioned: ["dgrove-oss", "maysamacedo", "mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5038]
reactions: 1
comments: 9
---

# Issue #4942: Promote the LocalQueueDefaulting feature to Beta in 0.12

## Description

**What would you like to be added**:

The LocalQueueDefaulting feature was introduced at the Alpha level in 0.10.  
I would like to promote to Beta and enable by default in 0.12.

**Why is this needed**:

Promoting to Beta and enabling by default is the best way to get user feedback on the feature.

The feature provides a simpler and potentially less surprising mechanism than 
`manageJobsWithoutQueueName` for allowing batch admins to enable quota enforcement in
selected user-namespaces.  As such, I expect there would be user demand for the feature.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-04-11T20:15:04Z · @dgrove-oss labels: added `kind/feature`

### 2025-04-11T20:17:17Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4942#issuecomment-2797934956)

I think this should be fairly straightforward to enable.

If we agree this should be done, I think I can find time to make the code changes before a 0.12 release in mid-May.

### 2025-04-14T05:10:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4942#issuecomment-2800490792)

Awesome. We need some e2e tests. cc @tenzen-y @mbobrovskyi

### 2025-04-14T05:57:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4942#issuecomment-2800551984)

SGTM

### 2025-04-14T17:31:38Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4942#issuecomment-2802407117)

/assign

- 2025-04-14T17:31:40Z · @k8s-ci-robot assigned @dgrove-oss

### 2025-04-14T20:24:41Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4942#issuecomment-2802901876)

Hello @dgrove-oss, do you mind if I contribute to this issue?
Thanks in advance.

### 2025-04-14T20:28:55Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4942#issuecomment-2802910925)

Hi @MaysaMacedo that would be great; I will assign to you.  Happy to answer questions if you have any along the way.
/assign @MaysaMacedo

- 2025-04-14T20:28:57Z · @k8s-ci-robot assigned @MaysaMacedo
- 2025-04-16T11:55:08Z · @mimowo referenced in issue [#5002](https://github.com/kubernetes-sigs/kueue/issues/5002)
- 2025-04-17T19:50:46Z · @MaysaMacedo referenced in PR [#5038](https://github.com/kubernetes-sigs/kueue/pull/5038)

### 2025-04-18T00:44:38Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4942#issuecomment-2814266348)

As we enable this for beta which I assume means feature gate on, I think we should consider a configuration for this. I think as we promote this to beta, we will probably need a configuration to opt in or opt out of this feature.

The configuration could be a simple configuration for LocalQueueDefault and if it’s empty, then we assume feature is disabled. If it’s specified then we can assume localQueueDefaulting is set.

I also think we can maybe validate that LocalQueurDefsulting and ManagedJobWithoitQueueName cannot both be set.

### 2025-04-18T13:32:25Z · @dgrove-oss commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4942#issuecomment-2815459992)

> As we enable this for beta which I assume means feature gate on, I think we should consider a configuration for this. I think as we promote this to beta, we will probably need a configuration to opt in or opt out of this feature.
> 

I'm not convinced we need this.  A batch-admin opts into LocalQueueDefaulting on a namespace-by-namespace basis by creating a local queue named `default` in a namespace.  We need to document this clearly and highlight in the release note, but I don't see the need for adding an operator-level config.

> I also think we can maybe validate that LocalQueurDefsulting and ManagedJobWithoitQueueName cannot both be set.

These can interoperate just fine.  If a namespace has a localqueue named `default` then LocalQueueDefaulting kicks in.  If a namespace doesn't have such a local queue then `ManangeJobsWithoutQueueName` can come into play (if the ManagedJobsNamespaceSelector matches).  It's a bit of an odd configuration choice, but it is not invalid.

### 2025-04-22T15:05:52Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4942#issuecomment-2821638678)

I see @dgrove-oss. Yea I think documentation may be sufficient here.

- 2025-05-06T18:25:18Z · @k8s-ci-robot closed this (completed)
