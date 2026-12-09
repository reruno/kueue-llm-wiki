---
kind: issue
number: 7587
title: "Commonize the handling of setting the Finished condition"
url: "https://github.com/kubernetes-sigs/kueue/issues/7587"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-07T16:27:30Z
updated: 2025-11-12T06:36:56Z
closed: 2025-11-12T06:36:56Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["amy", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7588]
reactions: 0
comments: 1
---

# Issue #7587: Commonize the handling of setting the Finished condition

## Description

**What would you like to be cleaned**:

This is follow up to https://github.com/kubernetes-sigs/kueue/pull/7582 as commented in https://github.com/kubernetes-sigs/kueue/pull/7582#issuecomment-3503486675

- use SSA with fallback to patch consistently
- use strict mode consistently
- use force ownership consistently

**Why is this needed**:

There is no reason to handle setting the condition differently from different places, and the differences are just legacy craft. We should align with what we do for Eviction which is very similar case - use SSA by default, but fallback to Patch in configured by FG.

## Timeline

- 2025-11-07T16:27:32Z · @mimowo labels: added `kind/cleanup`

### 2025-11-07T16:27:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7587#issuecomment-3503521911)

/assign @mszadkow 
tentatively
cc @amy

- 2025-11-07T16:27:58Z · @k8s-ci-robot assigned @mszadkow
- 2025-11-07T16:28:21Z · @mimowo referenced in PR [#7582](https://github.com/kubernetes-sigs/kueue/pull/7582)
- 2025-11-10T09:27:13Z · @mszadkow referenced in PR [#7588](https://github.com/kubernetes-sigs/kueue/pull/7588)
- 2025-11-12T06:36:56Z · @k8s-ci-robot closed this (completed)
- 2025-11-18T15:22:52Z · @mszadkow referenced in PR [#7729](https://github.com/kubernetes-sigs/kueue/pull/7729)
