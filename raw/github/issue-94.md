---
kind: issue
number: 94
title: "Migrate GINKO framework to V2"
url: "https://github.com/kubernetes-sigs/kueue/issues/94"
state: closed
state_reason: completed
author: "ArangoGutierrez"
author_association: MEMBER
created: 2022-03-04T19:48:38Z
updated: 2022-03-09T22:56:02Z
closed: 2022-03-09T22:56:02Z
labels: ["priority/backlog"]
milestone: null
assignees: []
participants: ["ahg-g", "ArangoGutierrez"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [107]
reactions: 0
comments: 0
---

# Issue #94: Migrate GINKO framework to V2

## Description

Spin off https://github.com/kubernetes-sigs/kueue/pull/89#discussion_r819686679

We should consider upgrading ginko to v2 as stated in their logs 

-  Learn more at: https://github.com/onsi/ginkgo/blob/ver2/docs/MIGRATING_TO_V2.md#removed-custom-reporters

for now we can work around by using `ACK_GINKGO_DEPRECATIONS=1.16.5` env var when running the integration tests

## Timeline

- 2022-03-04T19:48:50Z · @ArangoGutierrez referenced in PR [#89](https://github.com/kubernetes-sigs/kueue/pull/89)
- 2022-03-04T19:55:54Z · @ArangoGutierrez changed the title from "migrate GINKO framework to V2"
- 2022-03-09T01:23:20Z · @ahg-g labels: added `priority/backlog`
- 2022-03-09T21:18:27Z · @ArangoGutierrez referenced in PR [#107](https://github.com/kubernetes-sigs/kueue/pull/107)
- 2022-03-09T22:56:02Z · @k8s-ci-robot closed this (completed)
