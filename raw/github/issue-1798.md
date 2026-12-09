---
kind: issue
number: 1798
title: "Improve Helm charts sync from Kustomize manifests"
url: "https://github.com/kubernetes-sigs/kueue/issues/1798"
state: closed
state_reason: completed
author: astefanutti
author_association: MEMBER
created: 2024-03-04T17:42:38Z
updated: 2025-05-12T05:53:15Z
closed: 2025-05-12T05:53:15Z
labels: ["kind/feature", "help wanted"]
milestone: null
assignees: ["IrvingMg"]
participants: ["alculquicondor", "astefanutti", "IrvingMg", "mimowo", "rptaylor", "tenzen-y", "Vandit1604"]
mentioned: ["alculquicondor", "astefanutti", "mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4763]
reactions: 4
comments: 11
---

# Issue #1798: Improve Helm charts sync from Kustomize manifests

## Description

**What would you like to be added**:

The Helm charts are currently synchronised from the Kustomize manifests, that are the source of truth for deploying Kueue, with the `hack/update-helm.sh` script, that performs a series of ad-hoc file manipulations using `yq` and `sed` commands.

It would be great to consider a more robust approach to generate the Helm charts from the Kustomize manifests. Part of the solution could be to move to a strongly typed approach, or (not necessarily mutually exclusive) add some tests that'd guarantee the generated Helm charts are valid. 

**Why is this needed**:

#1695 has added an extra level of complexity to that script, reaching a point where it may become difficult to maintain it, and guarantee non-regression, as discussed in  https://github.com/kubernetes-sigs/kueue/pull/1695#discussion_r1489203905.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-03-04T17:42:38Z · @astefanutti labels: added `kind/feature`
- 2024-03-04T17:43:33Z · @astefanutti referenced in PR [#1695](https://github.com/kubernetes-sigs/kueue/pull/1695)

### 2024-03-25T15:07:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1798#issuecomment-2018223531)

Is this something you or your team is interested in taking?

### 2024-03-25T16:08:27Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1798#issuecomment-2018367507)

That won't be a high priority for us as we're not using Helm charts.

I've created the issue more as a follow up from https://github.com/kubernetes-sigs/kueue/pull/1695#discussion_r1489203905 than something we would really need 🙂.

### 2024-04-02T16:59:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1798#issuecomment-2032583111)

@alculquicondor @astefanutti If this issue is not a high priority in both teams, should we mark this as a good-first-issue?

### 2024-04-02T17:36:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1798#issuecomment-2032661434)

I'm not sure it's a good "first" issue, but we can give it

/help

- 2024-04-02T17:36:54Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/1798#issuecomment-2032661526)
- 2024-04-02T17:36:55Z · @k8s-ci-robot labels: added `help wanted`
- 2024-04-09T15:18:25Z · @alculquicondor referenced in issue [#1849](https://github.com/kubernetes-sigs/kueue/issues/1849)

### 2024-04-12T22:44:03Z · @Vandit1604 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1798#issuecomment-2052648247)

/assign
I'll take a look into this.

- 2024-04-12T22:44:05Z · @k8s-ci-robot assigned @Vandit1604
- 2024-05-17T12:59:27Z · @Vandit1604 unassigned @Vandit1604

### 2024-05-17T13:00:25Z · @Vandit1604 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1798#issuecomment-2117553458)

I'm unable to give time to this right now. Unassigning myself so someone else can give it a go.

### 2025-01-14T22:24:43Z · @rptaylor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1798#issuecomment-2591232991)

Is hack/update-helm.sh still used to generate/modify a Helm chart based on the kustomize manifests?

It seems like it would be complicated and confusing indeed if the current Helm chart in https://github.com/kubernetes-sigs/kueue/tree/main/charts/kueue underwent modifications from that script before being published.

### 2025-01-15T14:22:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1798#issuecomment-2592991047)

Yes, it is used. In some ways, it alerts us if we do changes in kustomize that aren't reflected on the helm charts and vice versa. But there are some changes that currently escape the verifications.

If you can devise a different mechanism that would give us a similar or better level of verification, then it could be considered.

- 2025-01-29T17:41:57Z · @mimowo referenced in PR [#3852](https://github.com/kubernetes-sigs/kueue/pull/3852)

### 2025-01-29T17:43:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1798#issuecomment-2622425951)

cc @mbobrovskyi @mszadkow ptal, bumping the need for a more maintainable way of synchronizing the manifests as it becomes an issue raised in https://github.com/kubernetes-sigs/kueue/pull/3852.

### 2025-02-14T08:44:49Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1798#issuecomment-2658626922)

/assign

- 2025-02-14T08:44:52Z · @k8s-ci-robot assigned @IrvingMg
- 2025-03-24T07:34:17Z · @IrvingMg referenced in PR [#4763](https://github.com/kubernetes-sigs/kueue/pull/4763)
- 2025-05-12T05:53:15Z · @k8s-ci-robot closed this (completed)
