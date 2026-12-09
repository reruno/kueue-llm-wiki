---
kind: issue
number: 8028
title: "Default `KUEUEVIZ_ALLOWED_ORIGINS` is invalid"
url: "https://github.com/kubernetes-sigs/kueue/issues/8028"
state: closed
state_reason: completed
author: tjcuddihy
author_association: CONTRIBUTOR
created: 2025-12-02T03:37:01Z
updated: 2025-12-12T16:35:54Z
closed: 2025-12-12T16:35:54Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["tjcuddihy"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8027]
reactions: 0
comments: 0
---

# Issue #8028: Default `KUEUEVIZ_ALLOWED_ORIGINS` is invalid

## Description

**What happened**:
The [default values](https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/values.yaml) for KueueViz offer `frontend.kueueviz.local` as the `KUEUEVIZ_ALLOWED_ORIGIN`.

However, the origins are validated [here](https://github.com/kubernetes-sigs/kueue/blob/1f6804fc5ea95f17e868b8a603689f49ac666eff/cmd/kueueviz/backend/middleware/cors.go#L33) which has a [specific check](https://github.com/kubernetes-sigs/kueue/blob/1f6804fc5ea95f17e868b8a603689f49ac666eff/cmd/kueueviz/backend/middleware/cors.go#L45) to ensure that the url has a scheme of either HTTP or HTTPS. I.e. the provided default value is invalid.

**Environment**:
- Kubernetes version (use `kubectl version`):
```
Client Version: v1.30.1
Kustomize Version: v5.0.4-0.20230601165947-6ce0bf390ce3
Server Version: v1.32.9-eks-3cfe0ce
```
- Kueue version (use `git describe --tags --dirty --always`): `v0.14.1`
- KueueViz Version: `v0.14.1`

## Timeline

- 2025-12-02T03:37:02Z · @tjcuddihy labels: added `kind/bug`
- 2025-12-02T03:37:17Z · @tjcuddihy referenced in PR [#8027](https://github.com/kubernetes-sigs/kueue/pull/8027)
- 2025-12-12T16:35:54Z · @k8s-ci-robot closed this (completed)
