---
kind: issue
number: 8320
title: "Adding a priority class to a workload (none -> some) is not reconciled"
url: "https://github.com/kubernetes-sigs/kueue/issues/8320"
state: closed
state_reason: completed
author: olekzabl
author_association: MEMBER
created: 2025-12-18T10:34:51Z
updated: 2026-01-13T08:05:39Z
closed: 2026-01-13T08:05:39Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["andrewseif"]
participants: ["andrewseif", "mimowo", "olekzabl"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8480]
reactions: 0
comments: 3
---

# Issue #8320: Adding a priority class to a workload (none -> some) is not reconciled

## Description

Kueue version: 0.15.0

When a workload's PriorityClass name is _changed_ (from one value to another), its priority is updated accordingly. This has been added in #7289.

However, when a PriorityClass is _added_ (changed from "none" to "some"), this does not happen, because the [reconciliation logic excludes this case](https://github.com/kubernetes-sigs/kueue/blob/b29f1b3a14194b70681524d9cc0a6ca2b3dfc86e/pkg/controller/core/workload_controller.go#L994).

For _running_ workloads, this is not a problem, because _adding_ a priority class is [disallowed](https://github.com/kubernetes-sigs/kueue/blob/b29f1b3a14194b70681524d9cc0a6ca2b3dfc86e/pkg/controller/jobframework/validation.go#L168-L170) for them.

However, for _suspended_ workloads, it is allowed, and is not reconciled.

Real repro: see [this script](https://github.com/olekzabl/kueue/blob/repro-8320/hack/bug-repro/add-wpc.sh) (and its [output](https://github.com/olekzabl/kueue/blob/repro-8320/hack/bug-repro/add-wpc.out.txt)). In short:
- set up 2 priority classes: `prio-1` (value 1000) and `prio-2` (value 2000)
- create `job-1` (with `prio-1`, gets admitted) and `job-2` (no priority class, gets queued)
- update `job-2` to have `prio-2` class
- `job-2` has still `.spec.priority == 0`, and remains suspended:
  ```
  NAME                    RESERVED_IN   PRIORITY
  job-repro-job-1-353d4   repro-cq      1000
  job-repro-job-2-1a7ee   <none>        0
  ```

For contrast: when `job-2` is initially configured with `prio-1`, then updating its priority class to `prio-2` leads to preempting `job-1`, which feels right:

```
NAME                    RESERVED_IN   PRIORITY
job-repro-job-1-08307   <none>        1000
job-repro-job-2-13269   repro-cq      2000
```

---

Ideas how to fix: either of:

- relax [this condition](https://github.com/kubernetes-sigs/kueue/blob/b29f1b3a14194b70681524d9cc0a6ca2b3dfc86e/pkg/controller/core/workload_controller.go#L994) accordingly;
- tighten validation rules to prevent adding WPC to workloads (just like removing is currently disallowed; cf. #5241 and #8334).

---

Note: once #8321 is fixed, I expect the same problem will affect _removing_ workload priority class labels.

## Timeline

- 2025-12-18T10:34:52Z · @olekzabl labels: added `kind/bug`

### 2025-12-18T10:39:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8320#issuecomment-3669625950)

+1, if we haven't covered this with validation then we should fix it by supporting the operation

- 2025-12-18T14:24:50Z · @olekzabl referenced in PR [#8332](https://github.com/kubernetes-sigs/kueue/pull/8332)

### 2025-12-19T08:30:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8320#issuecomment-3674091140)

/priority important-soon

- 2025-12-19T08:30:42Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-05T10:01:38Z · @andrewseif commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8320#issuecomment-3709747209)

I would like to work on this issue 😄 
/assign

- 2026-01-05T10:01:40Z · @k8s-ci-robot assigned @andrewseif
- 2026-01-08T22:48:23Z · @andrewseif referenced in PR [#8479](https://github.com/kubernetes-sigs/kueue/pull/8479)
- 2026-01-08T23:53:36Z · @andrewseif referenced in PR [#8480](https://github.com/kubernetes-sigs/kueue/pull/8480)
- 2026-01-13T08:05:39Z · @k8s-ci-robot closed this (completed)
