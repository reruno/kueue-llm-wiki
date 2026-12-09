---
kind: issue
number: 4040
title: "Extract multikueue integration tests to a dedicated CI job"
url: "https://github.com/kubernetes-sigs/kueue/issues/4040"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-01-23T08:58:21Z
updated: 2025-01-28T13:33:25Z
closed: 2025-01-28T13:33:25Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mbobrovskyi", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4080]
reactions: 1
comments: 3
---

# Issue #4040: Extract multikueue integration tests to a dedicated CI job

## Description

**What would you like to be cleaned**:

I would like to extract the integration multikueue tests to a dedicated suite.

**Why is this needed**:

The multikueue integration tests are quite heavy in nature, because:
- we run 3 instances of Kueue to simulate execution of 3 clusters (see [here](https://github.com/kubernetes-sigs/kueue/blob/fd2519a76bc4d51b3b464d1f27525136a69b080e/test/integration/multikueue/suite_test.go#L236-L256))
- we install opt-in CRDs to test MultiKueue with different frameworks (see [here](https://github.com/kubernetes-sigs/kueue/blob/fd2519a76bc4d51b3b464d1f27525136a69b080e/test/integration/multikueue/suite_test.go#L95-L98))
- they run INTEGRATION_NPROC=4 as other "lightweight" integration tests

For the experiments in the context of [Kuberay multikueue integrations tests](https://github.com/kubernetes-sigs/kueue/pull/3986) we learned that:
- increasing resources for the job for integration tests helped a little bit, but didn't fully solve the problem with running Ray (see [comment](https://github.com/kubernetes-sigs/kueue/pull/3986#issuecomment-2609155189))
- we know that setting INTEGRATION_NPROC=3 makes the tests usually pass, but it means lower parallelism enforced on the lightweight tests, which is not ideal

Another argument for the separate CI job is that the integration tests take long (around 18 min currently): https://prow.k8s.io/job-history/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main. 

The MK integration tests take around 1min 50s of the time, so we could offload the main integration suite and allow for lower parallelism on the MK suite.

## Timeline

- 2025-01-23T08:58:21Z · @mimowo labels: added `kind/cleanup`

### 2025-01-23T08:58:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4040#issuecomment-2609210725)

cc @mszadkow @mbobrovskyi 
WDYT @tenzen-y ?

### 2025-01-23T11:37:23Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4040#issuecomment-2609584419)

/assign

- 2025-01-23T11:37:25Z · @k8s-ci-robot assigned @mszadkow
- 2025-01-23T16:35:12Z · @mszadkow referenced in PR [#4042](https://github.com/kubernetes-sigs/kueue/pull/4042)
- 2025-01-23T16:41:08Z · @mszadkow referenced in kubernetes/test-infra PR [#34202](https://github.com/kubernetes/test-infra/pull/34202)
- 2025-01-24T10:55:40Z · @mszadkow referenced in PR [#4054](https://github.com/kubernetes-sigs/kueue/pull/4054)

### 2025-01-27T08:44:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4040#issuecomment-2615145268)

> cc [@mszadkow](https://github.com/mszadkow) [@mbobrovskyi](https://github.com/mbobrovskyi) WDYT [@tenzen-y](https://github.com/tenzen-y) ?

As we consider expanding the MultiKueue feature to support Job types more and more, I would prefer the proposed solution so that we can make developments faster.

- 2025-01-28T13:01:34Z · @mszadkow referenced in PR [#4080](https://github.com/kubernetes-sigs/kueue/pull/4080)
- 2025-01-28T13:33:25Z · @k8s-ci-robot closed this (completed)
- 2025-10-01T09:12:16Z · @mimowo referenced in issue [#7078](https://github.com/kubernetes-sigs/kueue/issues/7078)
