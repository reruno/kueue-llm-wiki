---
kind: issue
number: 8143
title: "[Multikueue] Admission checks stuck to one cluster"
url: "https://github.com/kubernetes-sigs/kueue/issues/8143"
state: closed
state_reason: completed
author: "yaroslava-serdiuk"
author_association: MEMBER
created: 2025-12-09T10:10:03Z
updated: 2025-12-09T12:38:09Z
closed: 2025-12-09T12:38:09Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["IrvingMg", "yaroslava-serdiuk"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #8143: [Multikueue] Admission checks stuck to one cluster

## Description

Context: The ProvisioningRequest admission controller failed (created ProvisioningRequest has failed status) in one cluster and it stuck on this cluster. 
Expectation: If the ProvisioningRequest admission controller failed in one cluster, kueue should try to create a ProvisioningRequest in another cluster.

## Timeline

- 2025-12-09T10:10:05Z · @yaroslava-serdiuk labels: added `kind/bug`

### 2025-12-09T12:35:55Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8143#issuecomment-3632046939)

This seems to be a duplicate of #8089.

### 2025-12-09T12:38:09Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8143#issuecomment-3632056658)

Correct, thanks for noticing that!

- 2025-12-09T12:38:09Z · @yaroslava-serdiuk closed this (completed)
