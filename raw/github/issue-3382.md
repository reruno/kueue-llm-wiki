---
kind: issue
number: 3382
title: "Cleanup use of deref cancel in tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/3382"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-30T17:17:58Z
updated: 2024-11-05T11:47:37Z
closed: 2024-11-05T11:47:37Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3451]
reactions: 1
comments: 5
---

# Issue #3382: Cleanup use of deref cancel in tests

## Description

**What would you like to be cleaned**:

Instead of `deref cancel()` it is better to use `t.Cleanup(cancel)` where possible.

**Why is this needed**:

To better practice to use t.Cleanup in tests: https://stackoverflow.com/questions/61609085/what-is-useful-for-t-cleanup.

## Timeline

- 2024-10-30T17:17:58Z · @mimowo labels: added `kind/cleanup`

### 2024-10-30T17:18:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3382#issuecomment-2447860071)

cc @tenzen-y

### 2024-10-30T17:18:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3382#issuecomment-2447860821)

cc @mbobrovskyi

- 2024-10-30T17:18:28Z · @mimowo referenced in PR [#3361](https://github.com/kubernetes-sigs/kueue/pull/3361)

### 2024-11-04T04:36:20Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3382#issuecomment-2453812948)

IIUC from [this comment](https://stackoverflow.com/a/61609670/5571851), the difference is that `defer` runs at the end of the function, whereas `t.Cleanup()` runs at the end of the test. I'm not sure it’s correct in our case to use t.Cleanup(). If we call context.WithCancel() in this function, we should cancel it here, not at the end of the test.

### 2024-11-04T05:55:58Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3382#issuecomment-2453877230)

However I think `t.Cleanup()` can be very useful on this case:

https://github.com/kubernetes-sigs/kueue/blob/243f270a34db0fd85ed76b8ff2fb3ddaafd96b57/cmd/experimental/kjobctl/pkg/builder/slurm_builder_test.go#L75-L93

Like this:

``` 
func beforeSlurmTest(t *testing.T, tc *slurmBuilderTestCase) error {
	file, err := os.CreateTemp("", "slurm")
	if err != nil {
		return err
	}
	defer file.Close()
	t.Cleanup(func() {
		os.Remove(tc.tempFile)
	})

	if _, err := file.WriteString("#!/bin/bash\nsleep 300'"); err != nil {
		return err
	}

	tc.tempFile = file.Name()

	return nil
}
```

### 2024-11-04T06:24:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3382#issuecomment-2453905575)

I see, let's use it whenever applicable. FYI it was originally started in this comment https://github.com/kubernetes-sigs/kueue/pull/3361#discussion_r1822921952.

- 2024-11-05T10:09:55Z · @mbobrovskyi referenced in PR [#3451](https://github.com/kubernetes-sigs/kueue/pull/3451)
- 2024-11-05T10:42:07Z · @mbobrovskyi referenced in PR [#3452](https://github.com/kubernetes-sigs/kueue/pull/3452)
- 2024-11-05T11:47:37Z · @k8s-ci-robot closed this (completed)
