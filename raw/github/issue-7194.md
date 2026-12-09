---
kind: issue
number: 7194
title: "pull-kueue-test-integration-extended-main flakes with \"unable to create CRD \"workloadpriorityclasses.kueue.x-k8s.io\""
url: "https://github.com/kubernetes-sigs/kueue/issues/7194"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-07T14:02:11Z
updated: 2026-03-19T12:50:11Z
closed: 2026-03-19T12:50:09Z
labels: ["kind/bug", "lifecycle/stale", "kind/flake", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #7194: pull-kueue-test-integration-extended-main flakes with "unable to create CRD "workloadpriorityclasses.kueue.x-k8s.io"

## Description

/kind flake

**What happened**:

unrelated branch https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7157/pull-kueue-test-integration-extended-main/1975555739745259520

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
Provisioning admission check suite: [BeforeSuite] expand_less
Run #0: Passed expand_more	20s
Run #1: Failed expand_less	14s
{Unexpected error:
    <*fmt.wrapError | 0xc000808340>: 
    unable to install CRDs onto control plane: unable to create CRD instances: unable to create CRD "workloadpriorityclasses.kueue.x-k8s.io": Post "https://127.0.0.1:44755/apis/apiextensions.k8s.io/v1/customresourcedefinitions": unexpected EOF
    {
        msg: "unable to install CRDs onto control plane: unable to create CRD instances: unable to create CRD \"workloadpriorityclasses.kueue.x-k8s.io\": Post \"https://127.0.0.1:44755/apis/apiextensions.k8s.io/v1/customresourcedefinitions\": unexpected EOF",
        err: <*fmt.wrapError | 0xc0008082c0>{
            msg: "unable to create CRD instances: unable to create CRD \"workloadpriorityclasses.kueue.x-k8s.io\": Post \"https://127.0.0.1:44755/apis/apiextensions.k8s.io/v1/customresourcedefinitions\": unexpected EOF",
            err: <*fmt.wrapError | 0xc0008082a0>{
                msg: "unable to create CRD \"workloadpriorityclasses.kueue.x-k8s.io\": Post \"https://127.0.0.1:44755/apis/apiextensions.k8s.io/v1/customresourcedefinitions\": unexpected EOF",
                err: <*url.Error | 0xc000ca5800>{
                    Op: "Post",
                    URL: "https://127.0.0.1:44755/apis/apiextensions.k8s.io/v1/customresourcedefinitions",
                    Err: <*errors.errorString | 0x4bfefc0>{s: "unexpected EOF"},
                },
            },
        },
    }
occurred failed [FAILED] Unexpected error:
    <*fmt.wrapError | 0xc000808340>: 
    unable to install CRDs onto control plane: unable to create CRD instances: unable to create CRD "workloadpriorityclasses.kueue.x-k8s.io": Post "https://127.0.0.1:44755/apis/apiextensions.k8s.io/v1/customresourcedefinitions": unexpected EOF
    {
        msg: "unable to install CRDs onto control plane: unable to create CRD instances: unable to create CRD \"workloadpriorityclasses.kueue.x-k8s.io\": Post \"https://127.0.0.1:44755/apis/apiextensions.k8s.io/v1/customresourcedefinitions\": unexpected EOF",
        err: <*fmt.wrapError | 0xc0008082c0>{
            msg: "unable to create CRD instances: unable to create CRD \"workloadpriorityclasses.kueue.x-k8s.io\": Post \"https://127.0.0.1:44755/apis/apiextensions.k8s.io/v1/customresourcedefinitions\": unexpected EOF",
            err: <*fmt.wrapError | 0xc0008082a0>{
                msg: "unable to create CRD \"workloadpriorityclasses.kueue.x-k8s.io\": Post \"https://127.0.0.1:44755/apis/apiextensions.k8s.io/v1/customresourcedefinitions\": unexpected EOF",
                err: <*url.Error | 0xc000ca5800>{
                    Op: "Post",
                    URL: "https://127.0.0.1:44755/apis/apiextensions.k8s.io/v1/customresourcedefinitions",
                    Err: <*errors.errorString | 0x4bfefc0>{s: "unexpected EOF"},
                },
            },
        },
    }
occurred
In [BeforeSuite] at: /home/prow/go/src/sigs.k8s.io/kueue/vendor/github.com/onsi/ginkgo/v2/internal/suite.go:328 @ 10/07/25 13:41:52.738
}
```

## Timeline

- 2025-10-07T14:02:12Z · @mimowo labels: added `kind/bug`
- 2025-10-07T14:02:13Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-10-07T14:02:25Z · @mimowo referenced in PR [#7157](https://github.com/kubernetes-sigs/kueue/pull/7157)

### 2025-12-19T10:46:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7194#issuecomment-3674574134)

/priority important-longterm

- 2025-12-19T10:46:59Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T12:48:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7194#issuecomment-4089901360)
- 2026-03-19T12:48:21Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T12:50:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7194#issuecomment-4089910211)

/close
Looks like weird one off. I haven't seen it repeat. The logs are already gone. Let's open a new one if this repeats.

- 2026-03-19T12:50:10Z · @k8s-ci-robot closed this (completed)
- 2026-03-19T12:50:11Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7194#issuecomment-4089910815)
