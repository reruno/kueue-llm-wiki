---
kind: issue
number: 9107
title: "[Flaky E2E] Metrics when workload is admitted should continue to expose metrics after the secret is re-created"
url: "https://github.com/kubernetes-sigs/kueue/issues/9107"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-11T08:21:27Z
updated: 2026-02-12T08:00:02Z
closed: 2026-02-12T08:00:02Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "sohankunkerkar"]
mentioned: ["maysamacedo", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9116]
reactions: 0
comments: 5
---

# Issue #9107: [Flaky E2E] Metrics when workload is admitted should continue to expose metrics after the secret is re-created

## Description

**Which test is flaking?**:

End To End Cert Manager Integration Suite: kindest/node:v1.34.3: [It] Metrics when workload is admitted should continue to expose metrics after the secret is re-created 

**First observed in** (PR or commit, if known):

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9103/pull-kueue-test-e2e-certmanager-main/2021494906102484992

**Failure message or logs**:
```
{Timed out after 10.059s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/certmanager/metrics_test.go:254 with:
Unexpected error:
    <exec.CodeExitError>: 
    command terminated with exit code 60
    {
        Err: <*errors.errorString | 0xc0005ba400>{
            s: "command terminated with exit code 60",
        },
        Code: 60,
    }
occurred failed [FAILED] Timed out after 10.059s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/certmanager/metrics_test.go:254 with:
Unexpected error:
    <exec.CodeExitError>: 
    command terminated with exit code 60
    {
        Err: <*errors.errorString | 0xc0005ba400>{
            s: "command terminated with exit code 60",
        },
        Code: 60,
    }
occurred
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/certmanager/metrics_test.go:257 @ 02/11/26 08:15:18.763
}
```

**Anything else we need to know?**:

## Timeline

- 2026-02-11T08:21:29Z · @mbobrovskyi labels: added `kind/bug`, `kind/flake`
- 2026-02-11T08:21:44Z · @mbobrovskyi referenced in PR [#9103](https://github.com/kubernetes-sigs/kueue/pull/9103)

### 2026-02-11T08:22:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9107#issuecomment-3882984119)

/cc @MaysaMacedo

### 2026-02-11T08:31:21Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9107#issuecomment-3883017322)

The timeout of 10s seems very small (especially for e2e cert management), should we try increasing that?

- 2026-02-11T08:53:32Z · @mbobrovskyi referenced in PR [#9108](https://github.com/kubernetes-sigs/kueue/pull/9108)
- 2026-02-11T10:50:01Z · @mbobrovskyi referenced in PR [#9104](https://github.com/kubernetes-sigs/kueue/pull/9104)
- 2026-02-11T10:54:58Z · @mbobrovskyi referenced in PR [#9116](https://github.com/kubernetes-sigs/kueue/pull/9116)

### 2026-02-11T14:09:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9107#issuecomment-3884668853)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-certmanager-release-0-15/2021580975758118912

- 2026-02-11T14:34:59Z · @gabesaba referenced in PR [#9124](https://github.com/kubernetes-sigs/kueue/pull/9124)
- 2026-02-11T16:42:06Z · @mbobrovskyi referenced in PR [#9131](https://github.com/kubernetes-sigs/kueue/pull/9131)

### 2026-02-11T16:48:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9107#issuecomment-3885663116)

This is failing pretty often now cc @sohankunkerkar

### 2026-02-11T17:32:35Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9107#issuecomment-3885893187)

I think [this](https://github.com/kubernetes-sigs/kueue/pull/9116) should fix the issue.

- 2026-02-12T08:00:02Z · @k8s-ci-robot closed this (completed)
