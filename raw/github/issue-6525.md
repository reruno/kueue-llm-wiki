---
kind: issue
number: 6525
title: "[Flaky e2e] MultiKueue when Incremental mode Should run a job on worker if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/6525"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-11T12:40:37Z
updated: 2025-08-12T07:12:57Z
closed: 2025-08-12T07:12:56Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6546]
reactions: 0
comments: 5
---

# Issue #6525: [Flaky e2e] MultiKueue when Incremental mode Should run a job on worker if admitted

## Description

/kind flake

**What happened**:

faiilure https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6436/pull-kueue-test-e2e-multikueue-main/1954872287161225216

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:904 with:
Expected object to be comparable, diff:   &v1beta1.AdmissionCheckState{
  	Name:  "ac1",
- 	State: "Pending",
+ 	State: "Ready",
  	... // 1 ignored field
- 	Message:       "",
+ 	Message:       `The workload got reservation on "worker2"`,
  	PodSetUpdates: nil,
  }
 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:904 with:
Expected object to be comparable, diff:   &v1beta1.AdmissionCheckState{
  	Name:  "ac1",
- 	State: "Pending",
+ 	State: "Ready",
  	... // 1 ignored field
- 	Message:       "",
+ 	Message:       `The workload got reservation on "worker2"`,
  	PodSetUpdates: nil,
  }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:910 @ 08/11/25 12:01:48.477
}
```

## Timeline

- 2025-08-11T12:40:38Z · @mimowo labels: added `kind/bug`
- 2025-08-11T12:40:39Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-08-11T16:37:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6525#issuecomment-3175830038)

cc @mszadkow

### 2025-08-11T16:41:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6525#issuecomment-3175839731)

This failed on 10s timeout, which often isn't enough for e2e tests when the machines are under load.

So, I would probably suggest to just bump timeout to LongTimeout and see if this repeats.

Unless there are other / better ideas.

### 2025-08-11T17:16:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6525#issuecomment-3175988667)

iiuc this is done here https://github.com/kubernetes-sigs/kueue/pull/6546

- 2025-08-11T17:16:42Z · @mimowo referenced in PR [#6546](https://github.com/kubernetes-sigs/kueue/pull/6546)

### 2025-08-12T07:12:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6525#issuecomment-3177998412)

/close 
Let's reopen if this re-occurs despite the extended timeout.

- 2025-08-12T07:12:56Z · @k8s-ci-robot closed this (completed)
- 2025-08-12T07:12:57Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6525#issuecomment-3177998660)
