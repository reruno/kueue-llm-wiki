---
kind: issue
number: 8252
title: "[Discussion] Deprecate External Frameworks in MK config"
url: "https://github.com/kubernetes-sigs/kueue/issues/8252"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-12-15T20:47:14Z
updated: 2025-12-16T14:59:03Z
closed: 2025-12-16T14:59:02Z
labels: []
milestone: null
assignees: []
participants: ["kannon92", "mimowo"]
mentioned: ["khrm", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #8252: [Discussion] Deprecate External Frameworks in MK config

## Description

Hi.

I'm looking at how to enable MK with external frameworks. I notice that we have a config api for external frameworks in MK. 

I am curious why we would have different integrations specified in config/integrations/frameworks and mk/integrations.

It would make the most sense to me that MK supports all the workloads specified in integrations/framework. So I think it would be ideal if there was no MK configuration for external frameworks.

And when a user specifies the external frameworks in config/integrations then it should automatically be enabled for MK.

Otherwise I worry that we hit an unecessary bug where someone can configure the hub cluster for external frameworks but the spoke clusters do not have this enabled. So in this case, I would think that the MK environment for external frameworks would not be fully functional.

cc @khrm @mimowo

## Timeline

### 2025-12-16T08:32:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8252#issuecomment-3659384073)

This is actually done by purpose. It is possible that some external frameworks don't support MultiKueue. To support MultiKueue the external framework needs to have the `spec.managedBy` which is not guaranteed. 

Also, in the future we are planning to expand that configuration to introduce external controllers for syncing MultiKueue Jobs, and only a small subset of them will use it.

> Otherwise I worry that we hit an unecessary bug where someone can configure the hub cluster for external frameworks but the spoke clusters do not have this enabled.

Yeah, syncing configuration for MultiKueue is a challange overall probably not limited to just this potential issue. Maybe we can mitigate it better with error messages.

### 2025-12-16T14:58:57Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8252#issuecomment-3660985189)

Sounds good.

/close

- 2025-12-16T14:59:02Z · @k8s-ci-robot closed this (completed)
- 2025-12-16T14:59:03Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8252#issuecomment-3660985625)
