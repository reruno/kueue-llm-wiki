---
kind: issue
number: 8606
title: "Visibility server ignores recommended flags"
url: "https://github.com/kubernetes-sigs/kueue/issues/8606"
state: closed
state_reason: completed
author: olekzabl
author_association: MEMBER
created: 2026-01-15T10:53:20Z
updated: 2026-03-11T13:17:43Z
closed: 2026-03-11T13:17:43Z
labels: ["kind/bug"]
milestone: null
assignees: ["olekzabl", "Nilsachy"]
participants: ["mimowo", "Nilsachy", "olekzabl", "wzshiming"]
mentioned: ["olekzabl", "wzshiming"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9619]
reactions: 0
comments: 8
---

# Issue #8606: Visibility server ignores recommended flags

## Description

Kueue version: 0.15.0

#### Observed error

When trying to deploy Kueue with a custom Kubeconfig (specified in the `--kubeconfig` command-line flag to the container command for `kueue-controller-manager`), I get an error:

```
Unable to create and start visibility server","error":"unable to apply VisibilityServerOptions: failed to get delegated authentication kubeconfig: failed to get delegated authentication kubeconfig: ...
```

where `...` is initially 
```
unable to load in-cluster configuration, KUBERNETES_SERVICE_HOST and KUBERNETES_SERVICE_PORT must be defined
```
which can be by-passed (at least in my case) by passing `localhost` and `443` as the values of env-vars for the container, but then the error comes back with `...` expanding to
```
open /var/run/secrets/kubernetes.io/serviceaccount/token: no such file or directory
```
which I haven't found a way (in my case) to work around easily.

#### Analysis

The root cause, I think, is that the library used to set up the API client enters [this path](https://github.com/kubernetes/apiserver/blob/6b942bcbe7b5563399e5df3e37711e5438298413/pkg/server/options/authentication.go#L473) even though the `--kubeconfig` flag has been used, which should have led to entering [this `if`-branch](https://github.com/kubernetes/apiserver/blob/6b942bcbe7b5563399e5df3e37711e5438298413/pkg/server/options/authentication.go#L466-L469) instead.

That is because the `--kubeconfig` flag is ignored. It could be taken into account by [this code](https://github.com/kubernetes/apiserver/blob/6b942bcbe7b5563399e5df3e37711e5438298413/pkg/server/options/coreapi.go#L50-L52), but that is called only from [here](https://github.com/kubernetes/apiserver/blob/6b942bcbe7b5563399e5df3e37711e5438298413/pkg/server/options/recommended.go#L90), and that is called from no-where, at least when looking at the "Kueue+dependencies" codebase.

#### Proposed fix

Add a call to `.AddFlags()` in the Kueue code setting up the visibility server (see #8605)

## Timeline

- 2026-01-15T10:53:21Z · @olekzabl labels: added `kind/bug`
- 2026-01-15T10:53:35Z · @olekzabl referenced in PR [#8605](https://github.com/kubernetes-sigs/kueue/pull/8605)

### 2026-01-15T10:54:00Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8606#issuecomment-3754158357)

/assign

- 2026-01-15T10:54:03Z · @k8s-ci-robot assigned @olekzabl

### 2026-01-15T15:42:22Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8606#issuecomment-3755480924)

Update: it seems [this fix](https://github.com/kubernetes-sigs/kueue/commit/b8d2700888440dbba9c4f087878b77c2cc9eb6d3) may work - but for now I'd like to continue testing.
(And to remove the logging stuff from that change).

### 2026-01-23T11:17:26Z · @wzshiming commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8606#issuecomment-3789779034)

> Update: it seems [this fix](https://github.com/kubernetes-sigs/kueue/commit/b8d2700888440dbba9c4f087878b77c2cc9eb6d3) may work - but for now I'd like to continue testing.

I'm having the same problem with https://github.com/kubernetes-sigs/kwok/pull/1513, I tested this patch and it worked for me.

### 2026-01-23T13:11:32Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8606#issuecomment-3790172423)

sounds great @wzshiming !

@olekzabl have you been able to test that too? It would be great to include the fix in 0.16.0 if we have a confirmation it works

### 2026-01-23T13:19:27Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8606#issuecomment-3790202582)

* I also tested it locally and it worked _for my purpose_ - that is, passing `--kubeconfig` through.
* Before merging my fix, it'd be certainly good to remove my custom logging there.
* Other than that, I think we could merge.
  However, I have doubts if my fix is really "the good one".
  Because it pay special attention to `--kubeconfig`, which is just 1 flag.
  So I'm not sure "how complete fix" it is for this issue.

Anyway, I'll quickly remove the logs from that commit & send it out; then we can think.

### 2026-01-23T13:24:05Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8606#issuecomment-3790225526)

> However, I have doubts if my fix is really "the good one".
> Because it pay special attention to --kubeconfig, which is just 1 flag.

I think this is ok, it fixes the know failure modes, so we can improve the implementation as we realize there are more issues (eg. more flags need handling).

- 2026-01-23T14:04:17Z · @olekzabl referenced in PR [#8761](https://github.com/kubernetes-sigs/kueue/pull/8761)

### 2026-01-23T14:04:42Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8606#issuecomment-3790397662)

I found it easier to recreate than to rebase. #8761

### 2026-02-27T13:58:31Z · @Nilsachy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8606#issuecomment-3973102178)

/assign

- 2026-02-27T13:58:34Z · @k8s-ci-robot assigned @Nilsachy
- 2026-03-02T08:54:13Z · @Nilsachy referenced in PR [#9619](https://github.com/kubernetes-sigs/kueue/pull/9619)
- 2026-03-11T13:17:43Z · @k8s-ci-robot closed this (completed)
