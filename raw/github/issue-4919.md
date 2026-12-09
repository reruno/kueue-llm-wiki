---
kind: issue
number: 4919
title: "Failing test: pull-kueue-test-e2e-multikueue-main"
url: "https://github.com/kubernetes-sigs/kueue/issues/4919"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-04-09T17:34:43Z
updated: 2025-04-09T17:35:26Z
closed: 2025-04-09T17:35:25Z
labels: []
milestone: null
assignees: []
participants: ["kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 1
---

# Issue #4919: Failing test: pull-kueue-test-e2e-multikueue-main

## Description

We have https://testgrid.k8s.io/sig-scheduling#pull-kueue-test-e2e-multikueue-main failing on main.

There is no reporting on the tests run so it is difficult to see what is going wrong. Is it possible to expose junit on this job so we can see what tests are failing?

I realize that this is a presubmit so it may just be a PR..

## Timeline

### 2025-04-09T17:35:25Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4919#issuecomment-2790473992)

okay.. this was just a flake actually..

- 2025-04-09T17:35:25Z · @kannon92 closed this (completed)
