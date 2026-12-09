---
kind: issue
number: 1755
title: "Introduce the docsy style Note"
url: "https://github.com/kubernetes-sigs/kueue/issues/1755"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-02-19T09:49:53Z
updated: 2024-07-22T14:50:09Z
closed: 2024-07-22T14:50:09Z
labels: ["help wanted", "kind/cleanup", "kind/documentation"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2645]
reactions: 0
comments: 5
---

# Issue #1755: Introduce the docsy style Note

## Description

**What would you like to be cleaned**:
It would be better to replace a simple markdown style Note with the docsy style shortcode.

The sample of Docsy style: https://github.com/kubernetes-sigs/kueue/blob/main/site/content/en/docs/tasks/setup_sequential_admission.md#enabling-waitforpodsready

**Why is this needed**:
The shortcode could be emphasize the Notes.

/kind documentation

## Timeline

- 2024-02-19T09:49:53Z · @tenzen-y labels: added `kind/cleanup`
- 2024-02-19T09:49:56Z · @k8s-ci-robot labels: added `kind/documentation`

### 2024-05-16T20:51:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1755#issuecomment-2116153911)

Is the ask to go through all of the documentation and find the cases where we are not using a Docsy alert when it would be useful?

### 2024-05-21T16:43:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1755#issuecomment-2123031686)

> Is the ask to go through all of the documentation and find the cases where we are not using a Docsy alert when it would be useful?

I meant the I would propose to replace the GitHub style Notes with Docsy style once:

GitHub Style: https://github.com/kubernetes-sigs/kueue/blob/0db23a7d8431b25ea77281fc6b7504db247c34dc/site/content/en/docs/installation/_index.md?plain=1#L149-L151

Doccy Style: https://github.com/kubernetes-sigs/kueue/blob/0db23a7d8431b25ea77281fc6b7504db247c34dc/site/content/en/docs/tasks/manage/setup_sequential_admission.md?plain=1#L53-L61

### 2024-05-21T20:08:32Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1755#issuecomment-2123359992)

/help

- 2024-05-21T20:08:34Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/1755#issuecomment-2123360045)
- 2024-05-21T20:08:35Z · @k8s-ci-robot labels: added `help wanted`
- 2024-05-27T13:30:18Z · @alculquicondor referenced in PR [#2279](https://github.com/kubernetes-sigs/kueue/pull/2279)

### 2024-07-19T08:45:56Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1755#issuecomment-2238681026)

/assign

- 2024-07-19T08:45:58Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-19T08:59:22Z · @mbobrovskyi referenced in PR [#2645](https://github.com/kubernetes-sigs/kueue/pull/2645)
- 2024-07-22T14:50:09Z · @k8s-ci-robot closed this (completed)
