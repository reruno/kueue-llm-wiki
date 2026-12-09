---
kind: issue
number: 5437
title: "ingress for kueueViz in Helmchart"
url: "https://github.com/kubernetes-sigs/kueue/issues/5437"
state: closed
state_reason: not_planned
author: "likku123"
author_association: NONE
created: 2025-06-02T09:14:46Z
updated: 2025-10-31T03:31:09Z
closed: 2025-10-31T03:31:08Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "likku123"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #5437: ingress for kueueViz in Helmchart

## Description

Can the kueueViz has some more flexibility using Helmchart in passing ingress class ,hostnames and annotations?

https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/templates/kueueviz/frontend-ingress.yaml

## Timeline

- 2025-06-02T09:14:48Z · @likku123 labels: added `kind/feature`
- 2025-06-02T09:15:18Z · @likku123 changed the title from "ingress for kueueViz"

### 2025-06-03T02:27:21Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5437#issuecomment-2933149971)

I don't see why not! Would you like to contribute a fix?

- 2025-06-24T17:06:35Z · @btwseeu78 referenced in PR [#5754](https://github.com/kubernetes-sigs/kueue/pull/5754)
- 2025-06-30T12:59:58Z · @btwseeu78 referenced in PR [#5815](https://github.com/kubernetes-sigs/kueue/pull/5815)
- 2025-09-01T02:33:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5437#issuecomment-3240693452)
- 2025-09-01T02:33:35Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-01T03:16:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5437#issuecomment-3354566479)
- 2025-10-01T03:17:00Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-10-31T03:31:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5437#issuecomment-3471182797)
- 2025-10-31T03:31:09Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5437#issuecomment-3471182947)
- 2025-10-31T03:31:09Z · @k8s-ci-robot closed this (not_planned)
