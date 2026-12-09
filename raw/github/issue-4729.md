---
kind: issue
number: 4729
title: "e2e tests: control the specific image for k8s version in Kueue code"
url: "https://github.com/kubernetes-sigs/kueue/issues/4729"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-21T05:13:34Z
updated: 2025-04-16T05:45:07Z
closed: 2025-04-16T05:45:07Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: ["mbobrovskyi", "mszadkow", "mykysha", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [34683]
reactions: 1
comments: 2
---

# Issue #4729: e2e tests: control the specific image for k8s version in Kueue code

## Description

**What would you like to be cleaned**:

Introduce a mapping from the k8s minor version (set by test-infra) to the exact version of the image.

So, I imagine test-infra should only set `E2E_K8S_VERSION=1.31`. Then, Kueue makefile would map this value to the specific full version of the image like `kindest/node:v1.31.1`.

To make this pass on every step we probably need 3 steps:
1. introduce `E2E_K8S_VERSION` in test-infra along with `E2E_KIND_VERSION`
2. support `E2E_K8S_VERSION` in Kueue and map to `E2E_KIND_VERSION`
3. drop setting `E2E_KIND_VERSION`  in test-infra

**Why is this needed**:

Currently bumping the k8s node patch version is in the test-infra repo, and cannot be tested in kueue before merging. This makes it risky.

See https://github.com/kubernetes/test-infra/pull/34564#discussion_r2006322727.

## Timeline

- 2025-03-21T05:13:34Z · @mimowo labels: added `kind/cleanup`

### 2025-03-21T05:14:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4729#issuecomment-2742315419)

/cc @tenzen-y @mbobrovskyi @mszadkow @mykysha @vladikkuzn

- 2025-03-21T05:14:45Z · @mimowo referenced in kubernetes/test-infra PR [#34564](https://github.com/kubernetes/test-infra/pull/34564)

### 2025-03-23T21:56:18Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4729#issuecomment-2746485465)

/assign

I can take this if that's ok for you guys, since I've been working with `test-infra` in my last task. Let me know if anyone of you is already working on it and I'll unassign 👍🏻

- 2025-03-23T21:56:20Z · @k8s-ci-robot assigned @kaisoz
- 2025-04-11T13:41:07Z · @kaisoz referenced in kubernetes/test-infra PR [#34677](https://github.com/kubernetes/test-infra/pull/34677)
- 2025-04-14T08:42:16Z · @kaisoz referenced in PR [#4950](https://github.com/kubernetes-sigs/kueue/pull/4950)
- 2025-04-15T19:57:25Z · @kaisoz referenced in kubernetes/test-infra PR [#34683](https://github.com/kubernetes/test-infra/pull/34683)
- 2025-04-16T05:45:07Z · @k8s-ci-robot closed this (completed)
- 2025-09-04T11:10:52Z · @mimowo referenced in issue [#6724](https://github.com/kubernetes-sigs/kueue/issues/6724)
