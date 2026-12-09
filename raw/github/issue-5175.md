---
kind: issue
number: 5175
title: "Use replacements instead of vars"
url: "https://github.com/kubernetes-sigs/kueue/issues/5175"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-05-06T14:25:31Z
updated: 2026-02-09T09:35:26Z
closed: 2026-02-09T09:35:26Z
labels: ["good first issue", "help wanted", "kind/cleanup"]
milestone: null
assignees: ["TapanManu"]
participants: ["mbobrovskyi", "TapanManu"]
mentioned: ["mbobrovskyi", "tapanmanu"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9047]
reactions: 0
comments: 11
---

# Issue #5175: Use replacements instead of vars

## Description

**What would you like to be cleaned**:

When running `kustomize build` with CertManager enabled, we see the following warning:

```
# Warning: 'vars' is deprecated. Please use 'replacements' instead. [EXPERIMENTAL] Run 'kustomize edit fix' to update your Kustomization automatically.
```

As suggested we should use 'replacements' instead.

**Why is this needed**:

To avoid using a deprecated feature, and as mentioned [here](https://kubectl.docs.kubernetes.io/references/kustomize/kustomization/vars/), it will not be included in the kustomize.config.k8s.io/v1 Kustomization API.

**How to reproduce it (as minimally and precisely as possible)**:

```
make kustomize
./bin/kustomize build ./test/e2e/config/certmanager
```

## Timeline

- 2025-05-06T14:25:32Z · @mbobrovskyi labels: added `kind/cleanup`
- 2025-05-06T14:26:03Z · @mbobrovskyi changed the title from "Use replacements instead of vars in"
- 2025-08-04T15:04:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5175#issuecomment-3151160631)
- 2025-08-04T15:04:41Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-04T15:05:39Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5175#issuecomment-3151165088)

/remove-lifecycle stale

- 2025-08-04T15:05:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-02T16:02:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5175#issuecomment-3478068579)
- 2025-11-02T16:02:07Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-02T17:07:10Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5175#issuecomment-3478112744)

/remove-lifecycle stale

- 2025-11-02T17:07:13Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-31T17:42:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5175#issuecomment-3828897676)
- 2026-01-31T17:42:39Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-31T23:39:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5175#issuecomment-3829624659)

/remove-lifecycle stale

- 2026-01-31T23:39:41Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-01-31T23:40:03Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5175#issuecomment-3829626097)

/good-first-issue

- 2026-01-31T23:40:05Z · @k8s-ci-robot (bot): @mbobrovskyi: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there… · [link](https://github.com/kubernetes-sigs/kueue/issues/5175#issuecomment-3829626239)
- 2026-01-31T23:40:06Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2026-02-01T09:47:00Z · @TapanManu commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5175#issuecomment-3830740275)

Hi, I would like to work on this issue, can someone assign this issue to me ?
@mbobrovskyi

### 2026-02-01T11:21:38Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5175#issuecomment-3830904628)

> Hi, I would like to work on this issue, can someone assign this issue to me ?
@mbobrovskyi

Thank you 🙏

/assign @TapanManu

- 2026-02-01T11:21:40Z · @k8s-ci-robot assigned @TapanManu
- 2026-02-07T09:47:55Z · @TapanManu referenced in PR [#9047](https://github.com/kubernetes-sigs/kueue/pull/9047)

### 2026-02-07T09:52:41Z · @TapanManu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5175#issuecomment-3864057606)

@mbobrovskyi I have opened the [PR](https://github.com/kubernetes-sigs/kueue/pull/9047) as a fix for the same issue, could you please have a look when you are available ? Feel free to provide any feedback.

- 2026-02-09T09:35:26Z · @k8s-ci-robot closed this (completed)
