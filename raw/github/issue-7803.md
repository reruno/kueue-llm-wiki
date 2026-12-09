---
kind: issue
number: 7803
title: "[flaky unit tests] TestReconciler/when_workload_is_admitted_and_PodSetUpdates_conflict_between_admission_checks_on_annotations,_the_workload_is_finished_with_failure_WorkloadRequestUseMergePatch_enabled:_false"
url: "https://github.com/kubernetes-sigs/kueue/issues/7803"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-21T08:17:09Z
updated: 2025-11-21T09:58:35Z
closed: 2025-11-21T09:58:35Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7804]
reactions: 0
comments: 3
---

# Issue #7803: [flaky unit tests] TestReconciler/when_workload_is_admitted_and_PodSetUpdates_conflict_between_admission_checks_on_annotations,_the_workload_is_finished_with_failure_WorkloadRequestUseMergePatch_enabled:_false

## Description

**What happened**:

failure: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7312/pull-kueue-test-unit-main/1991776223881072640

**What you expected to happen**:
no fail
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
sigs.k8s.io/kueue/pkg/controller/jobs/job: TestReconciler/when_workload_is_admitted_and_PodSetUpdates_conflict_between_admission_checks_on_annotations,_the_workload_is_finished_with_failure_WorkloadRequestUseMergePatch_enabled:_false expand_more
sigs.k8s.io/kueue/pkg/controller/jobs/job: TestReconciler/when_workload_is_admitted_and_PodSetUpdates_conflict_between_admission_checks_on_annotations,_the_workload_is_finished_with_failure_WorkloadRequestUseMergePatch_enabled:_true expand_more
sigs.k8s.io/kueue/pkg/controller/jobs/job: TestReconciler/when_workload_is_admitted_and_PodSetUpdates_conflict_between_admission_check_nodeSelector_and_current_node_selector,_the_workload_is_finished_with_failure_WorkloadRequestUseMergePatch_enabled:_false expand_more
sigs.k8s.io/kueue/pkg/controller/jobs/job: TestReconciler/when_workload_is_admitted_and_PodSetUpdates_conflict_between_admission_check_nodeSelector_and_current_node_selector,_the_workload_is_finished_with_failure_WorkloadRequestUseMergePatch_enabled:_true expand_more
sigs.k8s.io/kueue/pkg/controller/jobs/job: TestReconciler/when_workload_is_admitted_and_PodSetUpdates_conflict_between_admission_checks_on_labels,_the_workload_is_finished_with_failure_WorkloadRequestUseMergePatch_enabled:_false expand_more
sigs.k8s.io/kueue/pkg/controller/jobs/job: TestReconciler/when_workload_is_admitted_and_PodSetUpdates_conflict_between_admission_checks_on_labels,_the_workload_is_finished_with_failure_WorkloadRequestUseMergePatch_enabled:_true expand_more
sigs.k8s.io/kueue/pkg/controller/jobs/job: TestReconciler/when_job_completes,_workload_is_marked_as_finished_WorkloadRequestUseMergePatch_enabled:_false expand_more
sigs.k8s.io/kueue/pkg/controller/jobs/job: TestReconciler/when_job_completes,_workload_is_marked_as_finished_WorkloadRequestUseMergePatch_enabled:_true expand_more
sigs.k8s.io/kueue/pkg/controller/jobs/job: TestReconciler/when_workload_is_admitted_and_PodSetUpdates_conflict_between_admission_checks_on_nodeSelector,_the_workload_is_finished_with_failure_WorkloadRequestUseMergePatch_enabled:_false expand_more
sigs.k8s.io/kueue/pkg/controller/jobs/job: TestReconciler/when_workload_is_admitted_and_PodSetUpdates_conflict_between_admission_checks_on_nodeSelector,_the_workload_is_finished_with_failure_WorkloadRequestUseMergePatch_enabled:_true expand_more
sigs.k8s.io/kueue/pkg/controller/jobs/job: TestReconciler expand_more
```

## Timeline

- 2025-11-21T08:17:10Z · @mimowo labels: added `kind/bug`

### 2025-11-21T08:17:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7803#issuecomment-3561919902)

cc @mbobrovskyi any ideas?

### 2025-11-21T08:18:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7803#issuecomment-3561922132)

/kind flake

- 2025-11-21T08:18:08Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-11-21T08:32:22Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7803#issuecomment-3561967834)

/assign

- 2025-11-21T08:32:24Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-11-21T09:10:43Z · @mbobrovskyi referenced in PR [#7804](https://github.com/kubernetes-sigs/kueue/pull/7804)
- 2025-11-21T09:58:36Z · @k8s-ci-robot closed this (completed)
- 2025-11-21T12:02:31Z · @mbobrovskyi referenced in issue [#7809](https://github.com/kubernetes-sigs/kueue/issues/7809)
