---
kind: issue
number: 1619
title: "Add the possibility to add custom annotations to manager pods via helm chart"
url: "https://github.com/kubernetes-sigs/kueue/issues/1619"
state: closed
state_reason: completed
author: "woehrl01"
author_association: CONTRIBUTOR
created: 2024-01-19T11:50:46Z
updated: 2024-04-24T11:58:11Z
closed: 2024-04-24T11:58:11Z
labels: ["kind/feature", "good first issue", "help wanted"]
milestone: null
assignees: ["tozastation"]
participants: ["tenzen-y", "tozastation", "woehrl01"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2030]
reactions: 0
comments: 5
---

# Issue #1619: Add the possibility to add custom annotations to manager pods via helm chart

## Description

**What would you like to be added**:

I would like to be able to add additional annotations to the pod via the helm chart

**Why is this needed**:

In order to be able to enable automatic scraping via prometheus (without the CRDs) additional annotations are needed:

```
        prometheus.io/path: /metrics
        prometheus.io/port: '8080'
        prometheus.io/scrape: 'true'
```

Could be a potential fix for #663 as well (because port 8080 is the unprotected port for metrics)

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-01-19T11:50:46Z · @woehrl01 labels: added `kind/feature`
- 2024-04-18T12:18:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1619#issuecomment-2063733880)
- 2024-04-18T12:18:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-04-19T06:09:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1619#issuecomment-2065828363)

/remove-lifecycle stale

- 2024-04-19T06:09:59Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-04-19T06:10:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1619#issuecomment-2065829068)

/good-first-issue

- 2024-04-19T06:10:41Z · @k8s-ci-robot (bot): @tenzen-y: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/1619#issuecomment-2065829112)
- 2024-04-19T06:10:42Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2024-04-22T12:04:36Z · @tozastation commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1619#issuecomment-2069223397)

/assign

- 2024-04-22T12:04:38Z · @k8s-ci-robot assigned @tozastation
- 2024-04-22T13:26:06Z · @tozastation referenced in PR [#2030](https://github.com/kubernetes-sigs/kueue/pull/2030)
- 2024-04-24T11:58:11Z · @k8s-ci-robot closed this (completed)
