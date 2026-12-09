---
kind: issue
number: 7935
title: "[flaky test] SchedulerWithExcludeResourcePrefixes should use exact prefix matching"
url: "https://github.com/kubernetes-sigs/kueue/issues/7935"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-27T08:15:15Z
updated: 2025-11-27T10:00:24Z
closed: 2025-11-27T10:00:24Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mimowo", "mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["kannon92", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7941]
reactions: 0
comments: 4
---

# Issue #7935: [flaky test] SchedulerWithExcludeResourcePrefixes should use exact prefix matching

## Description

**What happened**:

failure: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7933/pull-kueue-test-integration-baseline-main/1993948535971647488

**What you expected to happen**:

no flake

**How to reproduce it (as minimally and precisely as possible)**:

ci
**Anything else we need to know?**:
```
Scheduler with Exclude Resource Prefixes Suite: [It] SchedulerWithExcludeResourcePrefixes should use exact prefix matching expand_less	1s
{failed to run manager
Unexpected error:
    <*net.OpError | 0xc0006c1ea0>: 
    listen tcp 127.0.0.1:33465: bind: address already in use
    {
        Op: "listen",
        Net: "tcp",
        Source: nil,
        Addr: <*net.TCPAddr | 0xc0014127e0>{
            IP: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 255, 255, 127, 0, 0, 1],
            Port: 33465,
            Zone: "",
        },
        Err: <*os.SyscallError | 0xc0013288a0>{
            Syscall: "bind",
            Err: <syscall.Errno>0x62,
        },
    }
occurred failed [FAILED] failed to run manager
Unexpected error:
    <*net.OpError | 0xc0006c1ea0>: 
    listen tcp 127.0.0.1:33465: bind: address already in use
    {
        Op: "listen",
        Net: "tcp",
        Source: nil,
        Addr: <*net.TCPAddr | 0xc0014127e0>{
            IP: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 255, 255, 127, 0, 0, 1],
            Port: 33465,
            Zone: "",
        },
        Err: <*os.SyscallError | 0xc0013288a0>{
            Syscall: "bind",
            Err: <syscall.Errno>0x62,
        },
    }
occurred
In [It] at: /usr/local/go/src/runtime/asm_amd64.s:1693 @ 11/27/25 08:00:00.616
}
```

## Timeline

- 2025-11-27T08:15:17Z · @mimowo labels: added `kind/bug`

### 2025-11-27T08:15:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7935#issuecomment-3584660648)

cc @kannon92 
/assign @mbobrovskyi 
tentatively

- 2025-11-27T08:15:37Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-11-27T08:15:57Z · @mimowo referenced in PR [#7933](https://github.com/kubernetes-sigs/kueue/pull/7933)

### 2025-11-27T08:26:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7935#issuecomment-3584699316)

http://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1993936402559012864

### 2025-11-27T08:57:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7935#issuecomment-3584807111)

/kind flake

- 2025-11-27T08:57:24Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-11-27T08:57:28Z · @mimowo referenced in PR [#7932](https://github.com/kubernetes-sigs/kueue/pull/7932)

### 2025-11-27T09:34:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7935#issuecomment-3584939492)

/assign
I have a bit of time, and confirmed with @mbobrovskyi to take it

- 2025-11-27T09:34:55Z · @k8s-ci-robot assigned @mimowo
- 2025-11-27T09:35:05Z · @mimowo referenced in PR [#7941](https://github.com/kubernetes-sigs/kueue/pull/7941)
- 2025-11-27T10:00:24Z · @k8s-ci-robot closed this (completed)
