---
kind: issue
number: 8340
title: "[TAS] TAS unnecessarily reacts on Nodes heartbeats"
url: "https://github.com/kubernetes-sigs/kueue/issues/8340"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-12-18T17:32:56Z
updated: 2025-12-19T09:06:34Z
closed: 2025-12-19T09:06:34Z
labels: ["kind/bug", "priority/critical-urgent"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8342]
reactions: 1
comments: 1
---

# Issue #8340: [TAS] TAS unnecessarily reacts on Nodes heartbeats

## Description

**What happened**:
`checkNodeSchedulingPropertiesChanged`  return `true` if the only difference is a resourceVersion.

As a result, `tas_resource_flavor_controller` regularly called `r.queues.QueueInadmissibleWorkloads(ctx, cqNames)` when it was not needed impacting BestEffortFIFO throughput

**What you expected to happen**:
Return `true` only on changes to fields that impact scheduling

**How to reproduce it (as minimally and precisely as possible)**:
Add UT to `pkg/controller/tas/resource_flavor_test.go`:

```
		"ResourceVersion changed": {
			oldNode:     baseNode.Clone().ResourceVersion("1").Obj(),
			newNode:     baseNode.Clone().ResourceVersion("2").Obj(),
			wantChanged: false,
		},
```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-12-18T17:32:57Z · @PBundyra labels: added `kind/bug`
- 2025-12-18T21:11:55Z · @PBundyra changed the title from "[TAS] TAS unnecessarily reacts onto changes of Nodes' resourceVersion"
- 2025-12-18T21:23:04Z · @PBundyra referenced in PR [#8342](https://github.com/kubernetes-sigs/kueue/pull/8342)

### 2025-12-19T08:29:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8340#issuecomment-3674087138)

/priority critical-urgent

- 2025-12-19T08:29:23Z · @k8s-ci-robot labels: added `priority/critical-urgent`
- 2025-12-19T09:06:35Z · @k8s-ci-robot closed this (completed)
- 2026-01-07T10:20:43Z · @mimowo referenced in issue [#8400](https://github.com/kubernetes-sigs/kueue/issues/8400)
