---
kind: issue
number: 5465
title: "[TAS] Update TAS tests so hostnames are not in lexicographical order"
url: "https://github.com/kubernetes-sigs/kueue/issues/5465"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-06-03T10:44:36Z
updated: 2025-10-07T17:35:01Z
closed: 2025-10-07T17:35:01Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["ganczak-commits"]
participants: ["ganczak-commits", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6707]
reactions: 0
comments: 1
---

# Issue #5465: [TAS] Update TAS tests so hostnames are not in lexicographical order

## Description

**What would you like to be cleaned**:
In TAS tests unit, integration and e2e we tend to have nodes with hostnames in lexicographical order e.g.:

```
	//      b1                   b2
	//   /      \             /      \
	//  r1       r2          r1       r2
	//  |      /  |  \       |         |
	//  x1    x2  x3  x4     x5       x6
```

 I'd like adjust the tests so it's no longer the case, by either updating it e.g.

```
	//      b1                   b2
	//   /      \             /      \
	//  r1       r2          r1       r2
	//  |      /  |  \       |         |
	//  x3    x5  x1 x6     x2       x4
```

**Why is this needed**:
Make our test more robust and ensure we don't unintentionally cover any bugs

## Timeline

- 2025-06-03T10:44:38Z · @PBundyra labels: added `kind/cleanup`

### 2025-08-28T08:33:42Z · @ganczak-commits commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5465#issuecomment-3232498615)

/assign

- 2025-08-28T08:33:44Z · @k8s-ci-robot assigned @ganczak-commits
- 2025-08-29T14:29:10Z · @ganczak-commits referenced in PR [#6697](https://github.com/kubernetes-sigs/kueue/pull/6697)
- 2025-09-02T15:10:31Z · @ganczak-commits referenced in PR [#6707](https://github.com/kubernetes-sigs/kueue/pull/6707)
- 2025-09-03T09:45:34Z · @ganczak-commits referenced in PR [#6712](https://github.com/kubernetes-sigs/kueue/pull/6712)
- 2025-10-07T17:35:01Z · @k8s-ci-robot closed this (completed)
