---
kind: issue
number: 9248
title: "[FlakyTFJob controller with TopologyAwareScheduling should admit workload which fits in a required topology domain [Redundant]]"
url: "https://github.com/kubernetes-sigs/kueue/issues/9248"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-15T05:23:26Z
updated: 2026-05-11T07:28:46Z
closed: 2026-05-11T07:28:45Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #9248: [FlakyTFJob controller with TopologyAwareScheduling should admit workload which fits in a required topology domain [Redundant]]

## Description

**Which test is flaking?**:

TFJob Controller Suite: [It] TFJob controller with TopologyAwareScheduling should admit workload which fits in a required topology domain [Redundant] 

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9247/pull-kueue-test-integration-extended-release-0-15/2022899914614247424

**Failure message or logs**:
```
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:1121 with:
Expected
    <[]v1.Condition | len:0, cap:0>: nil
to have condition type Active and status True failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:1121 with:
Expected
    <[]v1.Condition | len:0, cap:0>: nil
to have condition type Active and status True
In [BeforeEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobs/tfjob/tfjob_controller_test.go:353 @ 02/15/26 05:21:19.666
}
```

**Anything else we need to know?**:

## Timeline

- 2026-02-15T05:23:26Z · @mbobrovskyi labels: added `kind/bug`, `kind/flake`
- 2026-02-15T05:23:50Z · @mbobrovskyi referenced in PR [#9247](https://github.com/kubernetes-sigs/kueue/pull/9247)

### 2026-05-11T07:28:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9248#issuecomment-4418431536)

/close
Closing stale tickets which haven't re-occur in 2 months, because maybe some of them are already fixed along the way. We will re-open when they re-occur again.

- 2026-05-11T07:28:45Z · @k8s-ci-robot closed this (completed)
- 2026-05-11T07:28:46Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9248#issuecomment-4418432229)
