---
kind: issue
number: 8849
title: "Flaky Test: Setup Controllers Should setup controller and webhook after CRD installation"
url: "https://github.com/kubernetes-sigs/kueue/issues/8849"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-01-28T07:10:02Z
updated: 2026-01-28T07:27:38Z
closed: 2026-01-28T07:27:37Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #8849: Flaky Test: Setup Controllers Should setup controller and webhook after CRD installation

## Description

**What happened**:

Setup Controllers Suite: [It] Setup Controllers Should setup controller and webhook after CRD installation [controller:jobframework, area:jobs, slow]

```
{Unexpected error:
    <*fmt.wrapError | 0xc00109d900>: 
    jobFrameworkName "leaderworkerset.x-k8s.io/leaderworkerset": unable to create noop webhook: no kind is registered for the type v1.LeaderWorkerSet in scheme "sigs.k8s.io/kueue/test/integration/framework/framework.go:124"
    {
        msg: "jobFrameworkName \"leaderworkerset.x-k8s.io/leaderworkerset\": unable to create noop webhook: no kind is registered for the type v1.LeaderWorkerSet in scheme \"sigs.k8s.io/kueue/test/integration/framework/framework.go:124\"",
        err: <*runtime.notRegisteredErr | 0xc0005d2a20>{
            schemeName: "sigs.k8s.io/kueue/test/integration/framework/framework.go:124",
            gvk: {Group: "", Version: "", Kind: ""},
            target: nil,
            t: <*reflect.rtype | 0x3086440>{
                t: {Size_: 0x4c0, PtrBytes: 0x4b8, Hash: 3133746632, TFlag: 7, Align_: 8, FieldAlign_: 8, Kind_: 25, Equal: nil, GCData: 85, Str: 226583, PtrToThis: 5060096},
            },
        },
    }
occurred failed [FAILED] Unexpected error:
    <*fmt.wrapError | 0xc00109d900>: 
    jobFrameworkName "leaderworkerset.x-k8s.io/leaderworkerset": unable to create noop webhook: no kind is registered for the type v1.LeaderWorkerSet in scheme "sigs.k8s.io/kueue/test/integration/framework/framework.go:124"
    {
        msg: "jobFrameworkName \"leaderworkerset.x-k8s.io/leaderworkerset\": unable to create noop webhook: no kind is registered for the type v1.LeaderWorkerSet in scheme \"sigs.k8s.io/kueue/test/integration/framework/framework.go:124\"",
        err: <*runtime.notRegisteredErr | 0xc0005d2a20>{
            schemeName: "sigs.k8s.io/kueue/test/integration/framework/framework.go:124",
            gvk: {Group: "", Version: "", Kind: ""},
            target: nil,
            t: <*reflect.rtype | 0x3086440>{
                t: {Size_: 0x4c0, PtrBytes: 0x4b8, Hash: 3133746632, TFlag: 7, Align_: 8, FieldAlign_: 8, Kind_: 25, Equal: nil, GCData: 85, Str: 226583, PtrToThis: 5060096},
            },
        },
    }
occurred
In [BeforeEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobframework/setup/suite_test.go:54 @ 01/28/26 07:05:31.823
}
```

```
STEP: tearing down the test environment @ 01/28/26 07:05:31.824
  << Timeline
  [FAILED] Unexpected error:
      <*fmt.wrapError | 0xc00109d900>: 
      jobFrameworkName "leaderworkerset.x-k8s.io/leaderworkerset": unable to create noop webhook: no kind is registered for the type v1.LeaderWorkerSet in scheme "sigs.k8s.io/kueue/test/integration/framework/framework.go:124"
      {
          msg: "jobFrameworkName \"leaderworkerset.x-k8s.io/leaderworkerset\": unable to create noop webhook: no kind is registered for the type v1.LeaderWorkerSet in scheme \"sigs.k8s.io/kueue/test/integration/framework/framework.go:124\"",
          err: <*runtime.notRegisteredErr | 0xc0005d2a20>{
              schemeName: "sigs.k8s.io/kueue/test/integration/framework/framework.go:124",
              gvk: {Group: "", Version: "", Kind: ""},
              target: nil,
              t: <*reflect.rtype | 0x3086440>{
                  t: {Size_: 0x4c0, PtrBytes: 0x4b8, Hash: 3133746632, TFlag: 7, Align_: 8, FieldAlign_: 8, Kind_: 25, Equal: nil, GCData: 85, Str: 226583, PtrToThis: 5060096},
              },
          },
      }
  occurred
```

**What you expected to happen**:

No issue

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8843/pull-kueue-test-integration-extended-main/2016405455680573440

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

- 2026-01-28T07:10:03Z · @mbobrovskyi labels: added `kind/bug`
- 2026-01-28T07:10:23Z · @mbobrovskyi referenced in PR [#8843](https://github.com/kubernetes-sigs/kueue/pull/8843)
- 2026-01-28T07:13:50Z · @mbobrovskyi changed the title from "Setup Controllers Should setup controller and webhook after CRD installation"

### 2026-01-28T07:13:59Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8849#issuecomment-3809412733)

/kind flake

- 2026-01-28T07:14:02Z · @k8s-ci-robot labels: added `kind/flake`
- 2026-01-28T07:15:35Z · @mbobrovskyi changed the title from "[Flaky] Setup Controllers Should setup controller and webhook after CRD installation"

### 2026-01-28T07:27:32Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8849#issuecomment-3809499791)

/close 

This is related issue for https://github.com/kubernetes-sigs/kueue/pull/8843.

- 2026-01-28T07:27:37Z · @k8s-ci-robot closed this (completed)
- 2026-01-28T07:27:38Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8849#issuecomment-3809500422)
