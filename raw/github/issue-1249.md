---
kind: issue
number: 1249
title: "Add pages with automatically generated API documentation"
url: "https://github.com/kubernetes-sigs/kueue/issues/1249"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-24T13:15:17Z
updated: 2023-10-27T14:50:33Z
closed: 2023-10-27T14:32:43Z
labels: ["kind/feature", "kind/documentation"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "stuton", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1263]
reactions: 0
comments: 4
---

# Issue #1249: Add pages with automatically generated API documentation

## Description

**What would you like to be added**:

API documentation auto-generated from the types.go files.

/kind documentation

**Why is this needed**:

This is an easy way to browse the definition of every field of the API.

We should investigate how kubernetes API reference is generated and use similar tools

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-24T13:15:17Z · @alculquicondor labels: added `kind/feature`
- 2023-10-24T13:15:20Z · @k8s-ci-robot labels: added `kind/documentation`
- 2023-10-24T13:15:30Z · @alculquicondor referenced in PR [#1242](https://github.com/kubernetes-sigs/kueue/pull/1242)

### 2023-10-24T13:17:21Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1249#issuecomment-1777187671)

/assign @trasc

- 2023-10-24T13:17:23Z · @k8s-ci-robot assigned @trasc
- 2023-10-26T08:06:56Z · @trasc referenced in PR [#1263](https://github.com/kubernetes-sigs/kueue/pull/1263)

### 2023-10-26T08:16:13Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1249#issuecomment-1780631513)

Preview link (using kubernetes-sigs/reference-docs/genref) https://deploy-preview-1263--kubernetes-sigs-kueue.netlify.app/docs/reference/kueue.v1beta1/

### 2023-10-27T13:58:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1249#issuecomment-1782967305)

/assign stuton
Can you add links from each Concept page into the relevant Reference docs?

- 2023-10-27T13:59:00Z · @k8s-ci-robot assigned @stuton
- 2023-10-27T14:32:43Z · @k8s-ci-robot closed this (completed)
- 2023-10-27T14:50:06Z · @alculquicondor referenced in issue [#1281](https://github.com/kubernetes-sigs/kueue/issues/1281)

### 2023-10-27T14:50:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1249#issuecomment-1783049549)

/unassign stuton

I opened a separate issue #1281

- 2023-10-27T14:50:34Z · @k8s-ci-robot unassigned @stuton
