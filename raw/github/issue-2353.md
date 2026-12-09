---
kind: issue
number: 2353
title: "Flaky integration test: Should print workloads list with paging"
url: "https://github.com/kubernetes-sigs/kueue/issues/2353"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-06-04T17:45:12Z
updated: 2024-06-11T15:46:08Z
closed: 2024-06-11T15:46:08Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2364, 2395, 2399]
reactions: 0
comments: 9
---

# Issue #2353: Flaky integration test: Should print workloads list with paging

## Description

/kind flake

**What happened**:

Integration test failed: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2314/pull-kueue-test-integration-main/1798039851593895936

**What you expected to happen**:

No flake

**How to reproduce it (as minimally and precisely as possible)**:

Repeat the build.

**Anything else we need to know?**:

```
  [FAILED] Expected
      <string>: "...     1s
      "
  to equal               |
      <string>: "...     0s
      "
  In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/kueuectl/list_test.go:206 @ 06/04/24 17:19:10.001
```

## Timeline

- 2024-06-04T17:45:12Z · @mbobrovskyi labels: added `kind/bug`
- 2024-06-04T17:45:14Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-06-04T17:45:54Z · @mbobrovskyi referenced in PR [#2314](https://github.com/kubernetes-sigs/kueue/pull/2314)
- 2024-06-04T17:49:15Z · @mbobrovskyi changed the title from "Flaky integration test: Kueuectl List when List ClusterQueue when List Workloads [It] Should print workloads list with paging"

### 2024-06-04T19:04:30Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2353#issuecomment-2148212316)

/assign

- 2024-06-04T19:04:32Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-06-04T19:22:14Z · @mbobrovskyi referenced in PR [#2354](https://github.com/kubernetes-sigs/kueue/pull/2354)

### 2024-06-05T12:07:36Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2353#issuecomment-2149671266)

As discussed [here](https://github.com/kubernetes-sigs/kueue/pull/2354#discussion_r1627577356) need to fix tests using fake clock.

### 2024-06-06T06:43:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2353#issuecomment-2151524310)

It seems the fake clock is WIP here: https://github.com/kubernetes-sigs/kueue/pull/2364

- 2024-06-06T06:44:51Z · @mimowo referenced in PR [#2364](https://github.com/kubernetes-sigs/kueue/pull/2364)
- 2024-06-07T14:14:53Z · @k8s-ci-robot closed this (completed)

### 2024-06-10T15:30:13Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2353#issuecomment-2158666004)

/reopen

- 2024-06-10T15:30:17Z · @k8s-ci-robot reopened this
- 2024-06-10T15:30:18Z · @k8s-ci-robot (bot): @mbobrovskyi: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2353#issuecomment-2158666182)

### 2024-06-10T15:31:38Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2353#issuecomment-2158668997)

Still have issue https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2392/pull-kueue-test-integration-main/1800186041294917632.

```
{Expected
    <string>: "...     0s
    wl1..."
to equal               |
    <string>: "...     1s
    wl1..." failed [FAILED] Expected
    <string>: "...     0s
    wl1..."
to equal               |
    <string>: "...     1s
    wl1..."
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/kueuectl/list_test.go:227 @ 06/10/24 15:26:45.03
}
```

- 2024-06-10T15:36:23Z · @mimowo referenced in issue [#2393](https://github.com/kubernetes-sigs/kueue/issues/2393)
- 2024-06-10T16:27:07Z · @mbobrovskyi referenced in PR [#2346](https://github.com/kubernetes-sigs/kueue/pull/2346)
- 2024-06-10T18:11:07Z · @mbobrovskyi unassigned @mbobrovskyi

### 2024-06-11T06:28:40Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2353#issuecomment-2159897688)

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2346/pull-kueue-test-integration-main/1800200554622750720

```
{Expected
    <string>: "...     true  ..."
to equal               |
    <string>: "...     false ..." failed [FAILED] Expected
    <string>: "...     true  ..."
to equal               |
    <string>: "...     false ..."
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/kueuectl/list_test.go:168 @ 06/10/24 16:24:51.58
}
```

- 2024-06-11T06:31:51Z · @mbobrovskyi referenced in PR [#2395](https://github.com/kubernetes-sigs/kueue/pull/2395)
- 2024-06-11T14:02:13Z · @mbobrovskyi referenced in PR [#2399](https://github.com/kubernetes-sigs/kueue/pull/2399)
- 2024-06-11T15:28:17Z · @k8s-ci-robot closed this (completed)

### 2024-06-11T15:37:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2353#issuecomment-2161071423)

/reopen 
For the https://github.com/kubernetes-sigs/kueue/pull/2399 fix.

- 2024-06-11T15:38:00Z · @k8s-ci-robot reopened this
- 2024-06-11T15:38:01Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2353#issuecomment-2161071619)
- 2024-06-11T15:46:08Z · @k8s-ci-robot closed this (completed)
