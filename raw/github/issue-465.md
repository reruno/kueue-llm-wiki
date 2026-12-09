---
kind: issue
number: 465
title: "Validate using open API where possible"
url: "https://github.com/kubernetes-sigs/kueue/issues/465"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-12-06T18:18:32Z
updated: 2023-01-03T15:48:29Z
closed: 2023-01-03T15:48:28Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["nayihz"]
participants: ["alculquicondor", "nayihz"]
mentioned: ["cmssczy"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #465: Validate using open API where possible

## Description

**What would you like to be cleaned**:

We do validation through webhooks. Some validations could be translated to openAPI using this documentation https://book.kubebuilder.io/reference/markers/crd-validation.html

When doing so, we should remove the go code that does the same validation, to avoid duplication. And we need to make sure the validation is covered in integration tests, as opposed to unit tests. Maybe we should be running the integrations tests in 1.23, the oldest k8s supported version.

**Why is this needed**:

We eventually want to get rid of webhooks #463. Before CEL support is widespread, we can at least start migrating some logic.

## Timeline

- 2022-12-06T18:18:32Z · @alculquicondor labels: added `kind/cleanup`

### 2022-12-06T18:18:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/465#issuecomment-1339787639)

cc @cmssczy, would you like to work on this?

### 2022-12-07T03:13:45Z · @nayihz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/465#issuecomment-1340316128)

Yes.
/assign

- 2022-12-07T03:13:47Z · @k8s-ci-robot assigned @nayihz
- 2022-12-08T13:39:31Z · @nayihz referenced in PR [#466](https://github.com/kubernetes-sigs/kueue/pull/466)

### 2022-12-27T02:12:14Z · @nayihz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/465#issuecomment-1365555108)

closed this as completed in https://github.com/kubernetes-sigs/kueue/pull/466
/close

- 2022-12-27T02:12:17Z · @k8s-ci-robot (bot): @cmssczy: You can't close an active issue/PR unless you authored it or you are a collaborator. · [link](https://github.com/kubernetes-sigs/kueue/issues/465#issuecomment-1365555124)

### 2023-01-03T15:48:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/465#issuecomment-1369925005)

/close
Thanks!

- 2023-01-03T15:48:28Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/465#issuecomment-1369925082)
- 2023-01-03T15:48:28Z · @k8s-ci-robot closed this (completed)
- 2023-04-10T11:38:46Z · @nayihz referenced in kubernetes/org issue [#4154](https://github.com/kubernetes/org/issues/4154)
