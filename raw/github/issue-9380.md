---
kind: issue
number: 9380
title: "CI Job for e2e testing MultiKueue + TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/9380"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-19T18:53:32Z
updated: 2026-03-03T15:09:25Z
closed: 2026-03-03T15:09:25Z
labels: ["kind/feature"]
milestone: null
assignees: ["ikchifo"]
participants: ["ikchifo", "mimowo"]
mentioned: ["irvingmg", "kshalot", "olekzabl"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9396]
reactions: 0
comments: 2
---

# Issue #9380: CI Job for e2e testing MultiKueue + TAS

## Description

**What would you like to be added**:

A CI Job for provisioning and testing e2e the MultiKueue + TAS setup.

**Why is this needed**:

- to test the important two features combined
- to provide an easy to provision environment for manual testing which does not require manual maintanence, following the MultiKueue+DRA setup, see: https://github.com/kubernetes-sigs/kueue/pull/9308#issuecomment-3929236554

This could basically script the setup: https://kueue.sigs.k8s.io/docs/tasks/dev/setup_multikueue_development_environment/#setup-multikueue-with-tas

and we could setup just by `E2E_MODE=dev make kind-image-build test-multikueue-tas-e2e`

## Timeline

- 2026-02-19T18:53:33Z · @mimowo labels: added `kind/feature`

### 2026-02-19T18:53:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9380#issuecomment-3929249134)

cc @olekzabl @kshalot @IrvingMg

- 2026-02-19T18:54:01Z · @mimowo referenced in PR [#9308](https://github.com/kubernetes-sigs/kueue/pull/9308)

### 2026-02-20T03:22:22Z · @ikchifo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9380#issuecomment-3931381823)

/assign

- 2026-02-20T03:22:25Z · @k8s-ci-robot assigned @ikchifo
- 2026-02-20T13:50:09Z · @ikchifo referenced in PR [#9396](https://github.com/kubernetes-sigs/kueue/pull/9396)
- 2026-03-03T15:09:25Z · @k8s-ci-robot closed this (completed)
