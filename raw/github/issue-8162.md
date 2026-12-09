---
kind: issue
number: 8162
title: "MultiKueue doesn't convey full up-to-date status upon workload suspension"
url: "https://github.com/kubernetes-sigs/kueue/issues/8162"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2025-12-10T11:03:14Z
updated: 2025-12-19T07:22:40Z
closed: 2025-12-19T07:22:40Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mwielgus"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8308]
reactions: 0
comments: 1
---

# Issue #8162: MultiKueue doesn't convey full up-to-date status upon workload suspension

## Description

**What happened**:

When a MK jobset workload is suspended, some of the status information may be not up to date:

```
spec:
  suspend: true
status:
  replicatedJobsStatus:
  - active: 1
    ready: 1
```

**What you expected to happen**:

There are no active and ready Jobs in Jobset when the whole thing is suspended.

**Environment**:

- Kueue version: 0.14.4

## Timeline

- 2025-12-10T11:03:15Z · @mwielgus labels: added `kind/bug`

### 2025-12-15T13:40:40Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8162#issuecomment-3655709761)

/assign

- 2025-12-15T13:40:42Z · @k8s-ci-robot assigned @IrvingMg
- 2025-12-17T16:30:55Z · @IrvingMg referenced in PR [#8308](https://github.com/kubernetes-sigs/kueue/pull/8308)
- 2025-12-19T07:22:40Z · @k8s-ci-robot closed this (completed)
- 2026-03-20T08:09:52Z · @trilamsr referenced in issue [#10040](https://github.com/kubernetes-sigs/kueue/issues/10040)
- 2026-03-20T08:10:05Z · @trilamsr referenced in PR [#10041](https://github.com/kubernetes-sigs/kueue/pull/10041)
- 2026-03-20T20:23:29Z · @trilamsr referenced in PR [#10058](https://github.com/kubernetes-sigs/kueue/pull/10058)
