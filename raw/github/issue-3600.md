---
kind: issue
number: 3600
title: "[multiKueue flakes] Creating a multikueue admission check Should run a job on worker if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/3600"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-20T10:11:03Z
updated: 2024-12-03T11:13:41Z
closed: 2024-12-03T11:13:06Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi", "IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #3600: [multiKueue flakes] Creating a multikueue admission check Should run a job on worker if admitted

## Description

/kind flake

**What happened**:

The multikueue e2e test failed on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3591/pull-kueue-test-multikueue-e2e-main/1859173059118764032

**What you expected to happen**:

To flakes

**How to reproduce it (as minimally and precisely as possible)**:

Run on CI

**Anything else we need to know?**:

```
{Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:229 with:
Expected
    <bool>: true
to be false failed [FAILED] Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:229 with:
Expected
    <bool>: true
to be false
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:230 @ 11/20/24 10:02:46.412
}
```

## Timeline

- 2024-11-20T10:11:03Z · @mimowo labels: added `kind/bug`
- 2024-11-20T10:11:07Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-11-20T10:11:13Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3600#issuecomment-2488154093)

cc @mszadkow @mbobrovskyi 
PTAL

- 2024-11-20T10:12:21Z · @mimowo referenced in PR [#3591](https://github.com/kubernetes-sigs/kueue/pull/3591)

### 2024-11-21T10:51:32Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3600#issuecomment-2490782815)

/assign

- 2024-11-21T10:51:35Z · @k8s-ci-robot assigned @IrvingMg
- 2024-11-27T09:32:05Z · @IrvingMg referenced in issue [#3664](https://github.com/kubernetes-sigs/kueue/issues/3664)
- 2024-11-28T17:31:14Z · @IrvingMg referenced in PR [#3685](https://github.com/kubernetes-sigs/kueue/pull/3685)

### 2024-12-02T15:18:06Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3600#issuecomment-2511818513)

/assign

- 2024-12-02T15:18:10Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-12-03T11:13:01Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3600#issuecomment-2514252013)

/close 

Due to duplicate of https://github.com/kubernetes-sigs/kueue/issues/3581

- 2024-12-03T11:13:06Z · @k8s-ci-robot closed this (completed)
- 2024-12-03T11:13:07Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3600#issuecomment-2514252175)
