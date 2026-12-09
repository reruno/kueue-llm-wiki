---
kind: issue
number: 5971
title: "Replace GroupVersionKind defenitioin with autoscaling one"
url: "https://github.com/kubernetes-sigs/kueue/issues/5971"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-07-14T13:54:42Z
updated: 2025-07-14T18:38:25Z
closed: 2025-07-14T18:38:25Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5975]
reactions: 0
comments: 1
---

# Issue #5971: Replace GroupVersionKind defenitioin with autoscaling one

## Description

**What would you like to be cleaned**:

I would like to replace the following hardcoded GroupVersionKinds with `autoscaling.SchemeGroupVersion.WithKind("ProvisioningRequest")`.

```go
schema.GroupVersionKind{
	Group:   "autoscaling.x-k8s.io",
	Version: "v1",
	Kind:    "ProvisioningRequest"
}
```

**Why is this needed**:

Avoiding hardcoded strings would be better.

## Timeline

- 2025-07-14T13:54:43Z · @tenzen-y labels: added `kind/cleanup`
- 2025-07-14T13:55:46Z · @tenzen-y referenced in PR [#4444](https://github.com/kubernetes-sigs/kueue/pull/4444)

### 2025-07-14T18:10:59Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5971#issuecomment-3070508901)

/assign

- 2025-07-14T18:11:01Z · @k8s-ci-robot assigned @kannon92
- 2025-07-14T18:15:39Z · @kannon92 referenced in PR [#5975](https://github.com/kubernetes-sigs/kueue/pull/5975)
- 2025-07-14T18:38:25Z · @k8s-ci-robot closed this (completed)
