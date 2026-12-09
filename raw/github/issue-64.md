---
kind: issue
number: 64
title: "Add user guide"
url: "https://github.com/kubernetes-sigs/kueue/issues/64"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-02-24T16:48:49Z
updated: 2022-04-06T18:40:26Z
closed: 2022-04-06T18:40:26Z
labels: ["kind/feature", "good first issue", "help wanted", "kind/documentation"]
milestone: null
assignees: ["alculquicondor"]
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [177, 186]
reactions: 0
comments: 8
---

# Issue #64: Add user guide

## Description

/kind feature
/size M

Something more comprehensive that the existing README. Some of the use cases in bit.ly/kueue-apis can be dumped into samples/guides.

If possible, generate some documentation out of the APIs, similar to https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/

Contents (not necessarily each one will be a page, but they could be sections on existing pages).
- [x] Single CQ setup
- [x] Multiple flavors
- [x] Multiple CQ setup (cohorts)
- [x] Namespace selectors
- [ ] Cohorts
- [x] Running a Job
- [ ] Configuring RBAC
- [ ] Monitoring usage (kubectl describe)

## Timeline

- 2022-02-24T16:48:50Z · @k8s-ci-robot labels: added `kind/feature`
- 2022-02-24T16:49:05Z · @alculquicondor referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)

### 2022-03-20T11:52:23Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/64#issuecomment-1073234512)

Could we use github pages? or just a folder with markdown is ok for now? 
GitHub pages is easy to manage using prow automation

### 2022-03-20T11:52:44Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/64#issuecomment-1073234561)

/kind documentation 
/good-first-issue

- 2022-03-20T11:52:45Z · @k8s-ci-robot (bot): @ArangoGutierrez: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are th… · [link](https://github.com/kubernetes-sigs/kueue/issues/64#issuecomment-1073234565)
- 2022-03-20T11:52:45Z · @k8s-ci-robot labels: added `kind/documentation`, `good first issue`, `help wanted`

### 2022-03-21T13:20:59Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/64#issuecomment-1073889674)

We can probably start with markdown and move it to github pages when there is some useful content :)

### 2022-03-22T18:27:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/64#issuecomment-1075480918)

I'll start this

/assign

- 2022-03-22T18:29:33Z · @k8s-ci-robot assigned @alculquicondor
- 2022-03-22T19:44:53Z · @alculquicondor referenced in PR [#141](https://github.com/kubernetes-sigs/kueue/pull/141)
- 2022-03-23T20:36:08Z · @alculquicondor referenced in PR [#142](https://github.com/kubernetes-sigs/kueue/pull/142)
- 2022-03-28T20:12:16Z · @alculquicondor referenced in PR [#157](https://github.com/kubernetes-sigs/kueue/pull/157)

### 2022-03-28T20:19:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/64#issuecomment-1081101449)

I just added in the description a list of things I would like to cover. Anything else?

### 2022-03-28T20:45:22Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/64#issuecomment-1081124927)

for a v0.0.1 , we are ok i Think

- 2022-03-30T17:48:06Z · @alculquicondor referenced in PR [#165](https://github.com/kubernetes-sigs/kueue/pull/165)
- 2022-03-30T19:25:49Z · @alculquicondor referenced in PR [#166](https://github.com/kubernetes-sigs/kueue/pull/166)

### 2022-04-05T15:36:06Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/64#issuecomment-1088880490)

one more thing to add to CQ concept is queueing strategy

- 2022-04-05T17:10:36Z · @alculquicondor referenced in PR [#175](https://github.com/kubernetes-sigs/kueue/pull/175)
- 2022-04-05T21:23:30Z · @alculquicondor referenced in PR [#177](https://github.com/kubernetes-sigs/kueue/pull/177)
- 2022-04-06T13:38:03Z · @alculquicondor referenced in PR [#180](https://github.com/kubernetes-sigs/kueue/pull/180)
- 2022-04-06T18:40:26Z · @k8s-ci-robot closed this (completed)
- 2022-04-07T14:07:47Z · @ArangoGutierrez referenced in PR [#186](https://github.com/kubernetes-sigs/kueue/pull/186)
