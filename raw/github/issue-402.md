---
kind: issue
number: 402
title: "Expand testgrids per test"
url: "https://github.com/kubernetes-sigs/kueue/issues/402"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-09-19T20:47:47Z
updated: 2022-11-18T15:36:31Z
closed: 2022-11-18T15:36:31Z
labels: ["help wanted", "kind/cleanup"]
milestone: null
assignees: ["kannon92"]
participants: ["alculquicondor", "BenTheElder", "kannon92"]
mentioned: ["alculquicondor", "bentheelder", "kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [423]
reactions: 0
comments: 9
---

# Issue #402: Expand testgrids per test

## Description

**What would you like to be cleaned**:

Currently, the testgrids for unit and integration tests only mark whether the entire suite passed or not.

- https://testgrid.k8s.io/sig-scheduling#pull-kueue-test-unit-main
- https://testgrid.k8s.io/sig-scheduling#pull-kueue-test-integration-main

It would useful to have rows for each test.

**Why is this needed**:

To be able to track flakiness of specific tests.

**Notes**:

I don't know how to achieve this, but here is where the presubmits are defined:

https://github.com/kubernetes/test-infra/blob/master/config/jobs/kubernetes-sigs/kueue/kueue-presubmits.yaml

## Timeline

- 2022-09-19T20:47:47Z · @alculquicondor labels: added `kind/cleanup`

### 2022-09-19T20:47:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/402#issuecomment-1251531657)

/help

- 2022-09-19T20:47:57Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/402#issuecomment-1251531678)
- 2022-09-19T20:47:58Z · @k8s-ci-robot labels: added `help wanted`

### 2022-09-19T21:03:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/402#issuecomment-1251544542)

It probably has to do with using the kubekins image https://github.com/kubernetes/test-infra/blob/0aef7a83d0f5d74467667e4d13eef2589c5d740d/config/jobs/kubernetes/sig-testing/make-test.yaml#L18

### 2022-09-19T21:11:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/402#issuecomment-1251553171)

Or producing a junit XML report 🤷

### 2022-09-19T22:44:55Z · @BenTheElder commented · [link](https://github.com/kubernetes-sigs/kueue/issues/402#issuecomment-1251646018)

junit xml, not kubekins

see for example https://github.com/kubernetes-sigs/kind/blob/b6bc112522651d98c81823df56b7afa511459a3b/hack/make-rules/test.sh / https://github.com/kubernetes/registry.k8s.io/blob/main/hack/make-rules/test.sh

### 2022-10-19T21:42:56Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/402#issuecomment-1284605006)

So if I'm reading this right, we need to generate junit-xml reports for our tests.  How exactly do these artifacts get uploaded to testgrid?  

@alculquicondor Since I will be opening a PR to testgrid once I get https://github.com/kubernetes-sigs/kueue/pull/421 merged, I'll experiment with junit for that and then apply these findings to the other tests?

### 2022-10-19T21:47:52Z · @BenTheElder commented · [link](https://github.com/kubernetes-sigs/kueue/issues/402#issuecomment-1284608735)

> So if I'm reading this right, we need to generate junit-xml reports for our tests. How exactly do these artifacts get uploaded to testgrid?

Testgrid reads junit.xml artifacts from what the CI uploads ($ARTIFACTS directory).

- 2022-10-21T20:59:11Z · @kannon92 referenced in PR [#423](https://github.com/kubernetes-sigs/kueue/pull/423)

### 2022-10-21T21:07:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/402#issuecomment-1287437309)

/assign @kannon92

- 2022-10-21T21:07:13Z · @k8s-ci-robot assigned @kannon92

### 2022-10-31T17:05:00Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/402#issuecomment-1297397933)

Hello @BenTheElder, thank you for your help.  I believe I figured out how to add testgrid per test.  

https://github.com/kubernetes-sigs/kueue/pull/423

- 2022-11-18T15:36:31Z · @k8s-ci-robot closed this (completed)
