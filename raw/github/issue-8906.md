---
kind: issue
number: 8906
title: "Re-enable running make verify in parallel"
url: "https://github.com/kubernetes-sigs/kueue/issues/8906"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-01-30T11:28:50Z
updated: 2026-02-10T11:04:01Z
closed: 2026-02-10T11:04:01Z
labels: ["kind/bug", "kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mbobrovskyi", "mimowo", "vladikkuzn"]
mentioned: ["vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8988]
reactions: 0
comments: 17
---

# Issue #8906: Re-enable running make verify in parallel

## Description

**What happened**:

**What you expected to happen**:

No issue 

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8895/pull-kueue-verify-main/2017169977206902784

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

- 2026-01-30T11:28:52Z · @mbobrovskyi labels: added `kind/bug`

### 2026-01-30T11:28:59Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823225050)

/cc @vladikkuzn

### 2026-01-30T11:48:23Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823299420)

/kind flake

- 2026-01-30T11:48:26Z · @k8s-ci-robot labels: added `kind/flake`
- 2026-01-30T11:49:01Z · @mbobrovskyi referenced in PR [#8893](https://github.com/kubernetes-sigs/kueue/pull/8893)

### 2026-01-30T11:55:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823332309)

One more possible error:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8891/pull-kueue-verify-main/2017169642539192320.

```
make[1]: *** [Makefile-deps.mk:245: kueuectl-docs] Error 1
```

But I believe it's related.

### 2026-01-30T11:56:22Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823336374)

Probably it's happening due to race conditions introduced in https://github.com/kubernetes-sigs/kueue/pull/8731.

### 2026-01-30T11:56:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823337911)

@vladikkuzn could you please take a look?

### 2026-01-30T12:00:57Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823356092)

One more:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8894/pull-kueue-verify-main/2017169933586141184.

- 2026-01-30T12:02:14Z · @mbobrovskyi referenced in PR [#8894](https://github.com/kubernetes-sigs/kueue/pull/8894)
- 2026-01-30T12:07:52Z · @mbobrovskyi referenced in PR [#8891](https://github.com/kubernetes-sigs/kueue/pull/8891)

### 2026-01-30T12:14:11Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823415241)

/assign

- 2026-01-30T12:14:13Z · @k8s-ci-robot assigned @vladikkuzn

### 2026-01-30T13:16:20Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823699446)

@vladikkuzn, any ideas here? This issue happens very often – almost in every PR. If we don’t have a quick fix, I’d suggest reverting https://github.com/kubernetes-sigs/kueue/pull/8731 for now. WDYT?

### 2026-01-30T13:21:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823724002)

Good point, if we don't have a fix in 30min or so I suggest to revert and test well/ fix before re-applying the PR.

### 2026-01-30T13:48:28Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823857374)

Let me revert it then, I just can't spot it for now locally

### 2026-01-30T13:55:42Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823889143)

https://github.com/kubernetes-sigs/kueue/pull/8916

### 2026-01-30T13:57:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3823896892)

or maybe better just reverting just use -j1?

### 2026-01-30T14:56:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3824179737)

/retitle Re-enable running make verify in parallel
After we merged https://github.com/kubernetes-sigs/kueue/pull/8916 I think we can remove flake, let's call it 
/remove-kind flake

btw, is `E0130 14:30:16.594688   30912 types.go:298] External link source for 'k8s.io/client-go/tools/clientcmd/api.ExecConfig' is not found.` due to the same issue - parallel execution?

- 2026-01-30T14:56:14Z · @k8s-ci-robot changed the title from "[Flaky Verify] not all generators ran successfully"
- 2026-01-30T14:56:14Z · @k8s-ci-robot labels: removed `kind/flake`

### 2026-01-30T14:57:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3824185860)

/kind cleanup

- 2026-01-30T14:57:34Z · @k8s-ci-robot labels: added `kind/cleanup`
- 2026-01-30T14:59:11Z · @mimowo referenced in issue [#8907](https://github.com/kubernetes-sigs/kueue/issues/8907)

### 2026-01-30T15:42:10Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3824377113)

> btw, is E0130 14:30:16.594688   30912 types.go:298] External link source for 'k8s.io/client-go/tools/clientcmd/api.ExecConfig' is not found. due to the same issue - parallel execution?

No. This is another one.

### 2026-01-30T15:56:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3824435375)

Do you know which PR introduced the "ExecConfig" flake? I didn't see it before the "parallel make verify"

### 2026-01-30T16:17:00Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8906#issuecomment-3824539378)

> Do you know which PR introduced the "ExecConfig" flake? I didn't see it before the "parallel make verify"

Actually, I’m not sure. But it’s just a warning, and I saw it a few months ago.

- 2026-02-10T10:32:56Z · @vladikkuzn referenced in PR [#8988](https://github.com/kubernetes-sigs/kueue/pull/8988)
- 2026-02-10T11:04:01Z · @k8s-ci-robot closed this (completed)
- 2026-02-13T07:03:10Z · @mbobrovskyi referenced in PR [#9203](https://github.com/kubernetes-sigs/kueue/pull/9203)
- 2026-02-13T09:28:46Z · @mbobrovskyi referenced in PR [#9212](https://github.com/kubernetes-sigs/kueue/pull/9212)
- 2026-02-19T10:36:11Z · @gabesaba referenced in PR [#9363](https://github.com/kubernetes-sigs/kueue/pull/9363)
- 2026-11-05T12:40:33Z · @vladikkuzn referenced in vladikkuzn/kueue PR [#7](https://github.com/vladikkuzn/kueue/pull/7)
- 2026-11-06T12:39:50Z · @vladikkuzn referenced in PR [#18431](https://github.com/kubernetes-sigs/kueue/pull/18431)
- 2026-11-06T13:39:49Z · @vladikkuzn referenced in issue [#18441](https://github.com/kubernetes-sigs/kueue/issues/18441)
