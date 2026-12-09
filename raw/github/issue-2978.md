---
kind: issue
number: 2978
title: "[kjobctl] The example does not work as copy-paste"
url: "https://github.com/kubernetes-sigs/kueue/issues/2978"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-04T11:04:10Z
updated: 2024-09-04T12:53:24Z
closed: 2024-09-04T12:53:24Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2979]
reactions: 1
comments: 1
---

# Issue #2978: [kjobctl] The example does not work as copy-paste

## Description

**What happened**:

I tried to use the example from kjobctl help as copy-paste

```
  kjobctl create job \ 
	--profile my-application-profile  \
	--cmd "sleep 5" \
	--parallelism 4 \
	--completions 4 \ 
	--request cpu=500m,ram=4Gi \
	--localqueue my-local-queue-name
```
but it fails with 
```
Error: Job.batch "sample-profile-5xcvd" is invalid: [spec.template.spec.containers[0].resources.requests[ram]: Invalid value: ram: must be a standard resource type or fully qualified, spec.template.spec.containers[0].resources.requests[ram]: Invalid value: ram: must be a standard resource for containers]
```
It works fine when replacing `ram` with `memory`.

**What you expected to happen**:

The examples should be copy-paste.

**How to reproduce it (as minimally and precisely as possible)**:

Use the example from the help.

## Timeline

- 2024-09-04T11:04:10Z · @mimowo labels: added `kind/bug`

### 2024-09-04T11:04:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2978#issuecomment-2328598510)

/assign @mbobrovskyi 
/cc @mwysokin

- 2024-09-04T11:04:26Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-09-04T12:43:34Z · @mbobrovskyi referenced in PR [#2979](https://github.com/kubernetes-sigs/kueue/pull/2979)
- 2024-09-04T12:53:24Z · @k8s-ci-robot closed this (completed)
