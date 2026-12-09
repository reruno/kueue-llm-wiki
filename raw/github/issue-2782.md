---
kind: issue
number: 2782
title: "shell-check errors introduced in kjobctl PRs break PR builds"
url: "https://github.com/kubernetes-sigs/kueue/issues/2782"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-08-06T16:03:16Z
updated: 2024-08-06T17:12:52Z
closed: 2024-08-06T17:12:52Z
labels: []
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2784]
reactions: 1
comments: 1
---

# Issue #2782: shell-check errors introduced in kjobctl PRs break PR builds

## Description

The PR with docs update failed on shell-check errors: https://github.com/kubernetes-sigs/kueue/pull/2781.

This is because the PR https://github.com/kubernetes-sigs/kueue/pull/2642 merged files failing the recently added shell-check which is verified in `pull-kueue-verify-main`. This was possible because PRs to kjobctl don't run `pull-kueue-verify-main`.

The PR https://github.com/kubernetes-sigs/kueue/pull/2780 mitigates this issue, but we should make sure that
kjobctl PRs don't break merging other PRs.

The idea for fix is:
- exclude kjobctl from `pull-kueue-verify-main`
- add a dedicated step during kjobctl to verify shell-check (and potentially other stuff checked in `pull-kueue-verify-main`)

## Timeline

### 2024-08-06T16:03:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2782#issuecomment-2271640517)

/assign @mbobrovskyi

- 2024-08-06T16:03:28Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-08-06T16:04:37Z · @mimowo referenced in kubernetes/test-infra PR [#33237](https://github.com/kubernetes/test-infra/pull/33237)
- 2024-08-06T16:28:45Z · @mbobrovskyi referenced in PR [#2784](https://github.com/kubernetes-sigs/kueue/pull/2784)
- 2024-08-06T17:12:52Z · @k8s-ci-robot closed this (completed)
