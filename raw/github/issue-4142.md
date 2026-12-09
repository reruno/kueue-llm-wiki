---
kind: issue
number: 4142
title: "[Flaky test] Provisioning when A workload is using a provision admission check Should not set AdmissionCheck status to Rejected..."
url: "https://github.com/kubernetes-sigs/kueue/issues/4142"
state: closed
state_reason: not_planned
author: mbobrovskyi
author_association: MEMBER
created: 2025-02-04T08:30:16Z
updated: 2025-12-08T09:41:36Z
closed: 2025-12-08T09:41:36Z
labels: ["kind/bug", "kind/flake", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #4142: [Flaky test] Provisioning when A workload is using a provision admission check Should not set AdmissionCheck status to Rejected...

## Description

/kind flake

**What happened**:

Provisioning admission check suite: [It] Provisioning when A workload is using a provision admission check Should not set AdmissionCheck status to Rejected, deactivate Workload, emit an event, and bump metrics when workload is Finished, and the ProvisioningRequest's condition is set to CapacityRevoked

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:626 with:
Expected
    <[]v1beta1.AdmissionCheckState | len:1, cap:1>: [
        {
            Name: "ac-prov",
            State: "Rejected",
            LastTransitionTime: {
                Time: 2025-02-03T16:08:02Z,
            },
            Message: "",
            PodSetUpdates: [
                {
                    Name: "ps1",
                    Labels: nil,
                    Annotations: {
                        "autoscaling.x-k8s.io/consume-provisioning-request": "wl-ac-prov-1",
                        "autoscaling.x-k8s.io/provisioning-class-name": "provisioning-class",
                        "cluster-autoscaler.kubernetes.io/consume-provisioning-request": "wl-ac-prov-1",
                        "cluster-autoscaler.kubernetes.io/provisioning-class-name": "provisioning-class",
                    },
                    NodeSelector: nil,
                    Tolerations: nil,
                },
                {
                    Name: "ps2",
                    Labels: nil,
                    Annotations: {
                        "cluster-autoscaler.kubernetes.io/provisioning-class-name": "provisioning-class",
                        "autoscaling.x-k8s.io/consume-provisioning-request": "wl-ac-prov-1",
                        "autoscaling.x-k8s.io/provisioning-class-name": "provisioning-class",
                        "cluster-autoscaler.kubernetes.io/consume-provisioning-request": "wl-ac-prov-1",
                    },
                    NodeSelector: nil,
                    Tolerations: nil,
                },
            ],
        },
    ]
to contain element matching
    <*matchers.BeComparableToMatcher | 0xc000e44030>: {
        Expected: <v1beta1.AdmissionCheckState>{
            Name: "ac-prov",
            State: "Ready",
            LastTransitionTime: {
                Time: 0001-01-01T00:00:00Z,
            },
            Message: "",
            PodSetUpdates: nil,
        },
        Options: [
            <*cmp.pathFilter | 0xc000b383a8>{
                core: {},
                fnc: 0x79d560,
                opt: <cmp.ignore>{core: {}},
            },
        ],
    } failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:626 with:
Expected
    <[]v1beta1.AdmissionCheckState | len:1, cap:1>: [
        {
            Name: "ac-prov",
            State: "Rejected",
            LastTransitionTime: {
                Time: 2025-02-03T16:08:02Z,
            },
            Message: "",
            PodSetUpdates: [
                {
                    Name: "ps1",
                    Labels: nil,
                    Annotations: {
                        "autoscaling.x-k8s.io/consume-provisioning-request": "wl-ac-prov-1",
                        "autoscaling.x-k8s.io/provisioning-class-name": "provisioning-class",
                        "cluster-autoscaler.kubernetes.io/consume-provisioning-request": "wl-ac-prov-1",
                        "cluster-autoscaler.kubernetes.io/provisioning-class-name": "provisioning-class",
                    },
                    NodeSelector: nil,
                    Tolerations: nil,
                },
                {
                    Name: "ps2",
                    Labels: nil,
                    Annotations: {
                        "cluster-autoscaler.kubernetes.io/provisioning-class-name": "provisioning-class",
                        "autoscaling.x-k8s.io/consume-provisioning-request": "wl-ac-prov-1",
                        "autoscaling.x-k8s.io/provisioning-class-name": "provisioning-class",
                        "cluster-autoscaler.kubernetes.io/consume-provisioning-request": "wl-ac-prov-1",
                    },
                    NodeSelector: nil,
                    Tolerations: nil,
                },
            ],
        },
    ]
to contain element matching
    <*matchers.BeComparableToMatcher | 0xc000e44030>: {
        Expected: <v1beta1.AdmissionCheckState>{
            Name: "ac-prov",
            State: "Ready",
            LastTransitionTime: {
                Time: 0001-01-01T00:00:00Z,
            },
            Message: "",
            PodSetUpdates: nil,
        },
        Options: [
            <*cmp.pathFilter | 0xc000b383a8>{
                core: {},
                fnc: 0x79d560,
                opt: <cmp.ignore>{core: {}},
            },
        ],
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:636 @ 02/03/25 16:08:13.817
}
```

**What you expected to happen**:
No errors.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4081/pull-kueue-test-integration-main/1886445469324808192

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-02-04T08:30:16Z · @mbobrovskyi labels: added `kind/bug`
- 2025-02-04T08:30:19Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-02-04T08:31:04Z · @mbobrovskyi referenced in PR [#4081](https://github.com/kubernetes-sigs/kueue/pull/4081)
- 2025-02-04T12:01:55Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-02-04T14:17:22Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2025-03-14T07:20:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4142#issuecomment-2723843262)

Recent occurence: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4591/pull-kueue-test-integration-main/1900260147398184960

- 2025-03-14T07:22:08Z · @mimowo referenced in PR [#4591](https://github.com/kubernetes-sigs/kueue/pull/4591)
- 2025-06-12T08:13:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4142#issuecomment-2965588617)
- 2025-06-12T08:13:18Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-11T08:43:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4142#issuecomment-3061287939)

/remove-lifecycle stale

- 2025-07-11T08:43:25Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-09T09:08:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4142#issuecomment-3384908065)
- 2025-10-09T09:08:27Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-08T09:11:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4142#issuecomment-3506237016)
- 2025-11-08T09:11:07Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-08T09:41:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4142#issuecomment-3625961926)
- 2025-12-08T09:41:36Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4142#issuecomment-3625962245)
- 2025-12-08T09:41:36Z · @k8s-ci-robot closed this (not_planned)
