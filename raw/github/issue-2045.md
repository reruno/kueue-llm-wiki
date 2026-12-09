---
kind: issue
number: 2045
title: "[MultiKueue] e2e test fails occassionally"
url: "https://github.com/kubernetes-sigs/kueue/issues/2045"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-23T15:27:47Z
updated: 2024-04-24T14:43:56Z
closed: 2024-04-24T14:43:56Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi", "trasc"]
participants: ["mbobrovskyi", "mimowo", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2049]
reactions: 0
comments: 2
---

# Issue #2045: [MultiKueue] e2e test fails occassionally

## Description

The `MultiKueue when The connection to a worker cluster is unreliable Should update the cluster status to reflect the connection state` e2e test failed on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2044/pull-kueue-test-multikueue-e2e-main-1-29/1782781526652489728

The message (for reference, in case the artifacts get cleaned after a while:
```
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:411 with:
Expected
    <[]v1.Condition | len:1, cap:4>: [
        {
            Type: "Active",
            Status: "False",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-04-23T14:47:13Z,
            },
            Reason: "ClientConnectionFailed",
            Message: "failed to get API group resources: unable to retrieve the complete list of server APIs: kueue.x-k8s.io/v1beta1: Get \"https://kind-worker1-control-plane:6443/apis/kueue.x-k8s.io/v1beta1\": dial tcp: lookup kind-worker1-control-plane on 10.96.0.10:53: no such host",
        },
    ]
to contain element matching
    <*matchers.BeComparableToMatcher | 0xc000a49cb0>: {
        Expected: <v1.Condition>{
            Type: "Active",
            Status: "True",
            ObservedGeneration: 0,
            LastTransitionTime: {
                Time: 0001-01-01T00:00:00Z,
            },
            Reason: "Active",
            Message: "Connected",
        },
        Options: [
            <*cmp.pathFilter | 0xc000013698>{
                core: {},
                fnc: 0x610cc0,
                opt: <cmp.ignore>{core: {}},
            },
        ],
    } failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:411 with:
Expected
    <[]v1.Condition | len:1, cap:4>: [
        {
            Type: "Active",
            Status: "False",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2024-04-23T14:47:13Z,
            },
            Reason: "ClientConnectionFailed",
            Message: "failed to get API group resources: unable to retrieve the complete list of server APIs: kueue.x-k8s.io/v1beta1: Get \"https://kind-worker1-control-plane:6443/apis/kueue.x-k8s.io/v1beta1\": dial tcp: lookup kind-worker1-control-plane on 10.96.0.10:53: no such host",
        },
    ]
to contain element matching
    <*matchers.BeComparableToMatcher | 0xc000a49cb0>: {
        Expected: <v1.Condition>{
            Type: "Active",
            Status: "True",
            ObservedGeneration: 0,
            LastTransitionTime: {
                Time: 0001-01-01T00:00:00Z,
            },
            Reason: "Active",
            Message: "Connected",
        },
        Options: [
            <*cmp.pathFilter | 0xc000013698>{
                core: {},
                fnc: 0x610cc0,
                opt: <cmp.ignore>{core: {}},
            },
        ],
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:419 @ 04/23/24 14:47:34.263
}
```

## Timeline

- 2024-04-23T15:27:47Z · @mimowo labels: added `kind/cleanup`

### 2024-04-23T15:28:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2045#issuecomment-2072705912)

/assign @trasc

- 2024-04-23T15:28:14Z · @k8s-ci-robot assigned @trasc
- 2024-04-23T15:28:51Z · @mimowo referenced in PR [#2044](https://github.com/kubernetes-sigs/kueue/pull/2044)
- 2024-04-24T05:48:18Z · @trasc referenced in PR [#2047](https://github.com/kubernetes-sigs/kueue/pull/2047)

### 2024-04-24T07:06:46Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2045#issuecomment-2074225591)

/assign

- 2024-04-24T07:06:48Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-04-24T07:25:41Z · @mbobrovskyi referenced in PR [#2049](https://github.com/kubernetes-sigs/kueue/pull/2049)
- 2024-04-24T14:43:56Z · @k8s-ci-robot closed this (completed)
