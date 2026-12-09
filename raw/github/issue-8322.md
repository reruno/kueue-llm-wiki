---
kind: issue
number: 8322
title: "Workload priority class value changes are not reconciled"
url: "https://github.com/kubernetes-sigs/kueue/issues/8322"
state: closed
state_reason: completed
author: olekzabl
author_association: MEMBER
created: 2025-12-18T11:17:52Z
updated: 2026-01-09T04:45:39Z
closed: 2026-01-09T04:45:39Z
labels: ["kind/bug", "priority/important-longterm"]
milestone: null
assignees: ["ASverdlov"]
participants: ["ASverdlov", "mimowo", "olekzabl"]
mentioned: ["mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8442]
reactions: 0
comments: 3
---

# Issue #8322: Workload priority class value changes are not reconciled

## Description

Kueue version: 0.15.0

Since #7289, changing the `WorkloadPriorityClass` assigned to a `Workload` may be reconciled (i.e. lead to immediate change of workload's priority, up to some preemptions).

However, changing the `value` of a (fixed) `WorkloadPriorityClass` assigned to a `Workload` is still not reconciled, and has no effect on the workload.

Real repro: run [this script](https://github.com/olekzabl/kueue/blob/repro-8322/hack/bug-repro/wpc-value-change.sh) (see [its output](https://github.com/olekzabl/kueue/blob/repro-8322/hack/bug-repro/wpc-value-change.out.txt)). In short:
- Set up 2 priority classes: `prio-1` (value 1000) and `prio-2` (value 2000)
- Create `job-1` with `prio-1` (gets queued) and `job-2` with `prio-2` (gets admitted)
- Downgrade `prio-2` to have `.value = 500`
- Upgrade `prio-1` to have `.value = 3000`
- Neither of the 2 updates does any change to the workloads. (So, it doesn't matter if the workload is admitted or suspended).
  The picture is still the original one:
  ```
  NAME                    RESERVED_IN   PRIORITY
  job-repro-job-1-b77a9   <none>        1000
  job-repro-job-2-5004d   repro-cq      2000
  ```

## Timeline

- 2025-12-18T11:17:53Z · @olekzabl labels: added `kind/bug`
- 2025-12-18T11:22:28Z · @olekzabl changed the title from "Workload priority class changes are not reconciled"

### 2025-12-18T11:26:45Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8322#issuecomment-3669831236)

CC @mwielgus - do you have opinion on what priority this deserves?

### 2025-12-19T08:30:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8322#issuecomment-3674090598)

/priority important-longterm
tentatively

- 2025-12-19T08:30:29Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-01-03T17:45:36Z · @ASverdlov commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8322#issuecomment-3707234429)

Hi folks! I'd like to work on this issue if you don't mind.

/assign

- 2026-01-03T17:45:39Z · @k8s-ci-robot assigned @ASverdlov
- 2026-01-05T22:07:53Z · @ASverdlov referenced in PR [#8442](https://github.com/kubernetes-sigs/kueue/pull/8442)
- 2026-01-09T04:45:40Z · @k8s-ci-robot closed this (completed)
