---
kind: issue
number: 8907
title: "External link source for 'k8s.io/client-go/tools/clientcmd/api.ExecConfig' is not found"
url: "https://github.com/kubernetes-sigs/kueue/issues/8907"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-01-30T11:34:16Z
updated: 2026-02-02T11:32:36Z
closed: 2026-02-02T11:32:36Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mbobrovskyi", "mimowo", "vladikkuzn"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8921]
reactions: 0
comments: 15
---

# Issue #8907: External link source for 'k8s.io/client-go/tools/clientcmd/api.ExecConfig' is not found

## Description

**What happened**:

When running `make generate-apiref` we have a warning:

```
E0130 09:47:04.566212   30664 types.go:298] External link source for 'k8s.io/client-go/tools/clientcmd/api.ExecConfig' is not found.
```

**What you expected to happen**:

No warnings

**How to reproduce it (as minimally and precisely as possible)**:

Run:

```
make generate-apiref`
```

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

- 2026-01-30T11:34:17Z · @mbobrovskyi labels: added `kind/bug`
- 2026-01-30T11:35:04Z · @mbobrovskyi changed the title from "Resolve external link source Warning"

### 2026-01-30T11:35:48Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3823249076)

/cc @mszadkow

### 2026-01-30T11:37:20Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3823255340)

/remove-kind bug
/kind cleanup

- 2026-01-30T11:37:23Z · @k8s-ci-robot labels: added `kind/cleanup`; removed `kind/bug`
- 2026-01-30T11:39:42Z · @mbobrovskyi referenced in PR [#8904](https://github.com/kubernetes-sigs/kueue/pull/8904)

### 2026-01-30T14:59:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824192821)

I'm wondering if the root cause here was maybe also the parallel verify: https://github.com/kubernetes-sigs/kueue/issues/8906, wdyt?

### 2026-01-30T16:11:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824507611)

/kind flake

- 2026-01-30T16:11:33Z · @k8s-ci-robot labels: added `kind/flake`

### 2026-01-30T16:12:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824511764)

/kind bug
Well, builds should fail to it, so it is a bug

- 2026-01-30T16:12:17Z · @k8s-ci-robot labels: added `kind/bug`

### 2026-01-30T16:12:51Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824515108)

> I'm wondering if the root cause here was maybe also the parallel verify: https://github.com/kubernetes-sigs/kueue/issues/8906, wdyt?

No, this isn’t an error – it’s a warning. We’ve already seen this before.

### 2026-01-30T16:13:42Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824520265)

/remove-kind bug

- 2026-01-30T16:13:45Z · @k8s-ci-robot labels: removed `kind/bug`

### 2026-01-30T16:16:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824537366)

Hmm, I thought my build failed on that one:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8913/pull-kueue-verify-main/2017242111480434688

PTAL:

```
Generating lister code for 5 targets
No depcheck issue
Generating informer code for 5 targets
I0130 14:29:32.561875   30912 main.go:325] Output written to /home/prow/go/src/sigs.k8s.io/kueue/site/content/en/docs/reference/kueue-config.v1beta1.md
I0130 14:29:32.561911   30912 main.go:142] Parsing go packages in sigs.k8s.io/kueue/apis/config/v1beta2
E0130 14:30:16.594688   30912 types.go:298] External link source for 'k8s.io/client-go/tools/clientcmd/api.ExecConfig' is not found.
I0130 14:30:16.603525   30912 main.go:325] Output written to /home/prow/go/src/sigs.k8s.io/kueue/site/content/en/docs/reference/kueue-config.v1beta2.md
make[1]: Leaving directory '/home/prow/go/src/sigs.k8s.io/kueue'
make: *** [Makefile-verify.mk:56: verify] Error 2
```
but maybe indeed the underlying issue was different

### 2026-01-30T16:18:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824544851)

/remove-kind flake
if this is not causing builds to fail then indeed just cleanup. It would be great to cleanup the warning to avoid confusion, +1.

- 2026-01-30T16:18:04Z · @k8s-ci-robot labels: removed `kind/flake`

### 2026-01-30T16:20:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824556088)

Indeed, my build was executing the verify in parallel: `make -j 8 verify-tree-prereqs verify-checks` in https://storage.googleapis.com/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8913/pull-kueue-verify-main/2017242111480434688/build-log.txt

So likely the underlying failure for my build was indeed https://github.com/kubernetes-sigs/kueue/issues/8906, and not `go/tools/clientcmd/api.ExecConfig'`

### 2026-01-30T16:21:21Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824561275)

> Hmm, I thought my build failed on that one:
>
> https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8913/pull-kueue-verify-main/2017242111480434688

No, it failed because of this:

```
make[1]: *** [Makefile-deps.mk:245: kueuectl-docs] Error 1
```

Now that we have parallel targets, the logs appear in random order instead of at the end.

### 2026-01-30T16:22:39Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824567228)

Look here https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8913/pull-kueue-verify-main/2017242111480434688#1:build-log.txt%3A764.

### 2026-01-30T16:23:29Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824570883)

As I mentioned on the PR description you can catch this warning running `make generate-apiref`.

### 2026-01-30T16:24:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3824577270)

Awesome, ok, we need to be more careful before re-enabling concurrent make verify. Probably worth running in a loop for over night :)

- 2026-02-01T10:50:40Z · @vladikkuzn referenced in PR [#8921](https://github.com/kubernetes-sigs/kueue/pull/8921)

### 2026-02-01T10:53:44Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8907#issuecomment-3830873456)

/assign

- 2026-02-01T10:53:47Z · @k8s-ci-robot assigned @vladikkuzn
- 2026-02-02T11:32:36Z · @k8s-ci-robot closed this (completed)
