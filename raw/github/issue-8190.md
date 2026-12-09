---
kind: issue
number: 8190
title: "Provide the ability to configure TLS settings like TLSMinVersion and Ciphersuites on kueue servers"
url: "https://github.com/kubernetes-sigs/kueue/issues/8190"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-12-11T20:48:32Z
updated: 2026-01-23T15:25:30Z
closed: 2026-01-23T15:25:30Z
labels: ["kind/feature", "priority/important-soon"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8563]
reactions: 1
comments: 3
---

# Issue #8190: Provide the ability to configure TLS settings like TLSMinVersion and Ciphersuites on kueue servers

## Description

**What would you like to be added**:

All kueue apiservers (webhooks, metrics, controller, visibility) should provide an ability to set tls min versions and cipher suite.

There should be a configuration that allows one to set minTLSVersion and ciphersuites for servers that we pass into the TLSOpts for apiservers.

**Why is this needed**:

In a Go project, explicitly configuring the accepted TLS ciphers and the minimum TLS version, typically using a tls.Config struct, is crucial for security, compatibility, and compliance.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-12-11T20:48:33Z · @kannon92 labels: added `kind/feature`
- 2025-12-15T16:12:33Z · @kannon92 referenced in PR [#8246](https://github.com/kubernetes-sigs/kueue/pull/8246)

### 2025-12-15T16:12:55Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8190#issuecomment-3656471039)

KEP: https://github.com/kubernetes-sigs/kueue/pull/8246

- 2025-12-15T19:43:57Z · @kannon92 referenced in PR [#8251](https://github.com/kubernetes-sigs/kueue/pull/8251)
- 2025-12-16T07:51:50Z · @mimowo referenced in issue [#8019](https://github.com/kubernetes-sigs/kueue/issues/8019)

### 2025-12-16T07:52:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8190#issuecomment-3659253528)

ack, tentatively adding to the plan for 0.16: https://github.com/kubernetes-sigs/kueue/issues/8019

### 2025-12-19T09:36:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8190#issuecomment-3674300705)

/priority important-soon

- 2025-12-19T09:36:39Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2025-12-19T20:16:36Z · @kannon92 referenced in kubernetes-sigs/jobset issue [#1107](https://github.com/kubernetes-sigs/jobset/issues/1107)
- 2025-12-19T20:19:00Z · @kannon92 referenced in kubernetes-sigs/lws issue [#723](https://github.com/kubernetes-sigs/lws/issues/723)
- 2026-01-14T16:15:51Z · @kannon92 referenced in PR [#8563](https://github.com/kubernetes-sigs/kueue/pull/8563)
- 2026-01-23T15:25:30Z · @k8s-ci-robot closed this (completed)
