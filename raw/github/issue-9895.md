---
kind: issue
number: 9895
title: "Introduce less verbose ginkgo formatter"
url: "https://github.com/kubernetes-sigs/kueue/issues/9895"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-16T12:26:25Z
updated: 2026-03-16T17:25:41Z
closed: 2026-03-16T17:25:41Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["reruno"]
participants: ["mbobrovskyi", "mimowo", "reruno"]
mentioned: ["mbobrovskyi", "reruno"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9896]
reactions: 1
comments: 4
---

# Issue #9895: Introduce less verbose ginkgo formatter

## Description

**What would you like to be cleaned**:

I would like to register less verbose ginkgo formatter, at least for types known to Kueue.

**Why is this needed**:

We observe a lot of lines which are useless, and take space, see discussion in https://github.com/kubernetes-sigs/kueue/pull/9890#issuecomment-4066997129

Example from the discussion:
```
EphemeralContainers: nil,
RestartPolicy: "Never",
TerminationGracePeriodSeconds: nil,
ActiveDeadlineSeconds: nil,
DNSPolicy: "",
NodeSelector: nil,
ServiceAccountName: "",
DeprecatedServiceAccount: "",
AutomountServiceAccountToken: nil,
NodeName: "",
HostNetwork: false,
HostPID: false,
HostIPC: false,
ShareProcessNamespace: nil,
SecurityContext: nil,
ImagePullSecrets: nil,
Hostname: "",
Subdomain: "",
```

## Timeline

- 2026-03-16T12:26:26Z · @mimowo labels: added `kind/cleanup`

### 2026-03-16T12:26:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9895#issuecomment-4067299725)

cc @mbobrovskyi @reruno

- 2026-03-16T12:36:46Z · @reruno referenced in PR [#9896](https://github.com/kubernetes-sigs/kueue/pull/9896)

### 2026-03-16T16:56:41Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9895#issuecomment-4069163812)

/assign @reruno

- 2026-03-16T16:56:46Z · @k8s-ci-robot (bot): @mbobrovskyi: GitHub didn't allow me to assign the following users: reruno. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on… · [link](https://github.com/kubernetes-sigs/kueue/issues/9895#issuecomment-4069164378)

### 2026-03-16T17:02:54Z · @reruno commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9895#issuecomment-4069201089)

/assign

- 2026-03-16T17:02:58Z · @k8s-ci-robot assigned @reruno
- 2026-03-16T17:25:41Z · @k8s-ci-robot closed this (completed)
- 2026-04-17T10:37:20Z · @reruno referenced in kubernetes/org issue [#6300](https://github.com/kubernetes/org/issues/6300)
