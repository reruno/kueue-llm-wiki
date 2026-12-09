---
kind: issue
number: 8302
title: "MultiKueue should redo the admission process once the workload looses Admission in the worker cluster"
url: "https://github.com/kubernetes-sigs/kueue/issues/8302"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2025-12-17T13:51:35Z
updated: 2026-01-15T13:36:30Z
closed: 2026-01-15T10:01:38Z
labels: ["kind/bug", "kind/feature", "priority/important-soon", "area/multikueue"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "mwielgus"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8477]
reactions: 0
comments: 4
---

# Issue #8302: MultiKueue should redo the admission process once the workload looses Admission in the worker cluster

## Description

**What happened**:

Currently only the cluster that previously run the workload tries to readmit the workload.

**What you expected to happen**:

If a MK workload looses admission (due to preemption, node failure, etc), it should get back to the MK admission process and be attempted on multiple clusters.

**How to reproduce it (as minimally and precisely as possible)**:

Preempt MK workload at the worker cluster level.

**Anything else we need to know?**:

It is a generalization of #8089

## Timeline

- 2025-12-17T13:51:36Z · @mwielgus labels: added `kind/bug`

### 2025-12-19T08:19:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8302#issuecomment-3674052406)

/area multikueue
/priority important-soon

- 2025-12-19T08:19:09Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-soon`

### 2026-01-02T07:43:55Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8302#issuecomment-3704685565)

/assign

- 2026-01-02T07:43:57Z · @k8s-ci-robot assigned @mszadkow

### 2026-01-07T13:14:00Z · @mszadkow commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8302#issuecomment-3718812980)

Clarified with @mimowo on sync meeting:
Eviction on the worker should restart the admission on the manager.

- 2026-01-09T14:24:25Z · @mszadkow referenced in PR [#8477](https://github.com/kubernetes-sigs/kueue/pull/8477)
- 2026-01-15T10:01:38Z · @k8s-ci-robot closed this (completed)
- 2026-01-15T11:46:28Z · @mszadkow referenced in PR [#8610](https://github.com/kubernetes-sigs/kueue/pull/8610)

### 2026-01-15T13:36:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8302#issuecomment-3754881323)

/kind feature
Handling as a feature (no backporting of https://github.com/kubernetes-sigs/kueue/pull/8477) for now, because this behavior is actually unspecified in the KEP. 

I'm happy to cherrypick in the future if someone raises this as a blocker for them (there is no API change, and we have a feature gate so it should be relatively safe), so let me know.

- 2026-01-15T13:36:30Z · @k8s-ci-robot labels: added `kind/feature`
- 2026-02-18T11:46:44Z · @olekzabl referenced in issue [#9338](https://github.com/kubernetes-sigs/kueue/issues/9338)
