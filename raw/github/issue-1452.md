---
kind: issue
number: 1452
title: "E2E Tests should export kind logs"
url: "https://github.com/kubernetes-sigs/kueue/issues/1452"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2023-12-13T22:58:26Z
updated: 2023-12-18T17:07:31Z
closed: 2023-12-18T17:07:31Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1453]
reactions: 0
comments: 0
---

# Issue #1452: E2E Tests should export kind logs

## Description

Currently, in Kueue, we directly get the logs of the components of a kind cluster. We are missing some logs and Kind provides a better approach for getting logs of the kind control plane (+ kubelet and others that we are missing).

xpost from https://github.com/kubernetes-sigs/jobset/issues/351#issue-2040591348.

In case of Kueue, we could update https://github.com/kubernetes-sigs/kueue/blob/main/hack/e2e-common.sh#L20 to use `kind export logs $ARTIFACTS`.

## Timeline

- 2023-12-13T22:58:26Z · @kannon92 labels: added `kind/feature`
- 2023-12-14T01:05:16Z · @kannon92 referenced in PR [#1453](https://github.com/kubernetes-sigs/kueue/pull/1453)
- 2023-12-18T17:07:32Z · @k8s-ci-robot closed this (completed)
