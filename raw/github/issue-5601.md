---
kind: issue
number: 5601
title: "Remove redundant setup code for scheme in unit tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/5601"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-10T12:02:42Z
updated: 2025-06-11T06:27:01Z
closed: 2025-06-11T06:27:01Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: ["kaisoz", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5612]
reactions: 1
comments: 2
---

# Issue #5601: Remove redundant setup code for scheme in unit tests

## Description

**What would you like to be cleaned**:

drop the setup code from unit tests:
```golang
	// Setup.
	scheme := runtime.NewScheme()
	if err := kueue.AddToScheme(scheme); err != nil {
		t.Fatalf("Failed adding kueue scheme: %s", err)
	}
```

**Why is this needed**:

this code is not needed in some tests like TestGetPendingWorkloadsInfo. Maybe it was needed historically, but not since we are using utiltesting.NewFakeClient() as indicated in the comment: https://github.com/kubernetes-sigs/kueue/pull/5587#discussion_r2137545613

## Timeline

- 2025-06-10T12:02:43Z · @mimowo labels: added `kind/cleanup`

### 2025-06-10T12:02:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5601#issuecomment-2958938382)

cc @kaisoz @tenzen-y

- 2025-06-10T12:02:57Z · @mimowo referenced in PR [#5587](https://github.com/kubernetes-sigs/kueue/pull/5587)

### 2025-06-10T13:58:01Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5601#issuecomment-2959368352)

/assign 
Thanks!

- 2025-06-10T13:58:03Z · @k8s-ci-robot assigned @kaisoz
- 2025-06-10T21:02:26Z · @kaisoz referenced in PR [#5612](https://github.com/kubernetes-sigs/kueue/pull/5612)
- 2025-06-11T06:27:01Z · @k8s-ci-robot closed this (completed)
