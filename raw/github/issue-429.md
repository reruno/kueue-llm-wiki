---
kind: issue
number: 429
title: "Run unit/integration/e2e tests on a daily basis."
url: "https://github.com/kubernetes-sigs/kueue/issues/429"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2022-11-21T20:07:48Z
updated: 2023-03-26T12:58:43Z
closed: 2023-03-26T12:58:42Z
labels: ["kind/feature", "good first issue", "help wanted"]
milestone: null
assignees: ["AxeZhan", "Sajiyah-Salat"]
participants: ["alculquicondor", "AxeZhan", "carlory", "indevi", "kannon92", "Sajiyah-Salat"]
mentioned: ["carlory", "kannon92", "shivamtyagi12345"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 29
---

# Issue #429: Run unit/integration/e2e tests on a daily basis.

## Description

**What would you like to be added**:
Since it is now possible to view all unit/integration/e2e tests in the testgrid, we can now run these tests periodically so we can detect fickle tests. 
**Why is this needed**:

Running tests on a scheduled basis will allow us to detect fickle tests.  
**Completion requirements**:

Prow is able to run Unit/Integration/E2E tests on a scheduled basis.  

Note:

I believe that we could follow something similar as https://github.com/kubernetes/test-infra/blob/master/config/jobs/kubernetes-sigs/kind/kind-release-blocking.yaml.

## Timeline

- 2022-11-21T20:07:48Z · @kannon92 labels: added `kind/feature`
- 2022-11-21T20:08:11Z · @k8s-ci-robot (bot): @kannon92: The label(s) `kind/good-first-issue, kind/help-wanted` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1322583946)

### 2022-11-21T21:43:19Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1322688934)

/help
/good-first-issue

- 2022-11-21T21:43:21Z · @k8s-ci-robot (bot): @kannon92: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1322688950)
- 2022-11-21T21:43:21Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2022-11-22T17:58:18Z · @carlory commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1324050903)

/assign

- 2022-11-22T17:58:19Z · @k8s-ci-robot assigned @carlory

### 2022-11-25T22:23:34Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1327914397)

Hey @carlory thanks for taking the issue. Let us know if you need any help. I think you’ll need to open a PR on the test infra repo so just like that here in this issue.

### 2022-12-01T06:13:46Z · @carlory commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1333265343)

@kannon92 sorry for too late reply, I will do it in this week.

### 2022-12-11T04:37:24Z · @indevi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1345455508)

Are you still working on it? I would like to take this up

### 2022-12-11T11:50:37Z · @carlory commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1345532728)

/unassign

@ShivamTyagi12345  you can pick up

- 2022-12-11T11:50:38Z · @k8s-ci-robot unassigned @carlory

### 2022-12-11T11:51:15Z · @indevi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1345532848)

Thanks

### 2023-02-17T02:05:18Z · @Sajiyah-Salat commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1433993577)

/assign

- 2023-02-17T02:05:19Z · @k8s-ci-robot assigned @Sajiyah-Salat

### 2023-02-17T02:06:25Z · @Sajiyah-Salat commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1433994596)

Hello @ShivamTyagi12345 are you still working on this. if not Have you worked before? Do you have some insights to share?

### 2023-02-17T02:07:56Z · @Sajiyah-Salat commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1433995897)

I got the issue. But do you have some guide to solution? Its a confusion for me. Thank you.

### 2023-02-17T13:22:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1434645482)

Our presubmits configurations live here: https://github.com/kubernetes/test-infra/blob/master/config/jobs/kubernetes-sigs/kueue/kueue-presubmits.yaml

As stated by @kannon92, we probably need to add a new file for periodic runs, following a pattern similar to https://github.com/kubernetes/test-infra/blob/master/config/jobs/kubernetes-sigs/kind/kind-release-blocking.yaml

### 2023-03-12T10:05:52Z · @AxeZhan commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1465147093)

Submit this [file](https://github.com/kubernetes/test-infra/blob/dc2befd47deffb0e801ced41153af1a6ad1ceb20/config/jobs/kubernetes-sigs/kueue/kueue-release-blocking.yaml) to test-infra?
I'm not familar with both test-infra and kueue. So I'd like to post it here to let you guys check it first.
Here're something that I'm not very clear:

1. our `testgrid-alert-email` ?
2. can `testgrid-dashboards` and `testgrid-tab-name` have the same name with tests in `kueue-presubmits.yaml`?

### 2023-03-12T13:19:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1465197755)

I think that’s good enough to open on test-infra for a review. Not sure on the answers to your questions but it’s easier to review on a PR imo.

### 2023-03-12T13:42:02Z · @AxeZhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1465203473)

> I think that’s good enough to open on test-infra for a review. Not sure on the answers to your questions but it’s easier to review on a PR imo.

/assign
Created [#28999](https://github.com/kubernetes/test-infra/pull/28999)

- 2023-03-12T13:42:04Z · @k8s-ci-robot assigned @AxeZhan

### 2023-03-15T08:51:56Z · @AxeZhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1469595103)

Sorry guys, a mistake has been made by me, and the tests are continuously failing.
Created [#29050](https://github.com/kubernetes/test-infra/pull/29050)  to fix this.

### 2023-03-15T11:46:36Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1469858347)

> Sorry guys, a mistake has been made by me, and the tests are continuously failing.
> Created [#29050](https://github.com/kubernetes/test-infra/pull/29050) to fix this.

Thank you for your due diligence on following up!

### 2023-03-15T12:24:19Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1469911068)

Should we include 1.26 in our tests?

### 2023-03-15T14:14:59Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1470087893)

yes please, I guess we can add it both to presubmit and periodic

### 2023-03-15T14:31:42Z · @AxeZhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1470114739)

I can add that, I think we are using this env to control kubernetes version in ci. What's the value of it for 1.26? `v1.26.?`
```
        env:
        - name: E2E_KIND_VERSION
          value: kindest/node:v1.24.7
```

### 2023-03-15T14:41:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1470132419)

use the latest possible https://hub.docker.com/r/kindest/node/tags

### 2023-03-15T14:42:56Z · @AxeZhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1470135072)

also should we remove `pull-kueue-test-e2e-main-1-23` from presubmit?

### 2023-03-15T14:45:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1470139772)

yes

### 2023-03-15T15:08:18Z · @AxeZhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1470178206)

created [#29053](https://github.com/kubernetes/test-infra/pull/29053)

- 2023-03-15T15:13:47Z · @tenzen-y referenced in kubernetes/test-infra PR [#29053](https://github.com/kubernetes/test-infra/pull/29053)

### 2023-03-25T18:18:51Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1483889377)

Can we close this issue and mark it as done?

### 2023-03-26T04:48:42Z · @AxeZhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1483994750)

I'm +1 with close it.

### 2023-03-26T12:58:38Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1484088959)

/close

- 2023-03-26T12:58:43Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/429#issuecomment-1484088982)
- 2023-03-26T12:58:43Z · @k8s-ci-robot closed this (completed)
