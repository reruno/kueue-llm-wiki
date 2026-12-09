---
kind: issue
number: 4946
title: "Security scanner flagging \"Command Injection\" for kueuectl"
url: "https://github.com/kubernetes-sigs/kueue/issues/4946"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-04-13T16:23:17Z
updated: 2026-10-25T15:24:54Z
closed: 2026-10-25T15:24:53Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "soltysh", "tenzen-y"]
mentioned: ["mbobrovskyi", "mimowo", "soltysh"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 18
---

# Issue #4946: Security scanner flagging "Command Injection" for kueuectl

## Description

If you run `snyk code test` on the kueue code base, the only high vulnerability that occurs from Kueue code:

```
✗ [High] Command Injection 
   Path: cmd/kueuectl/app/passthrough/passthrough.go, line 107 
   Info: Unsanitized input from a CLI argument flows into syscall.Exec, where it is used as a shell command. This may result in a Command Injection vulnerability.
```

Passthrough was added [here](https://github.com/kubernetes-sigs/kueue/tree/main/keps/2076-kueuectl#pass-through)

Code in question:

https://github.com/kubernetes-sigs/kueue/blob/main/cmd/kueuectl/app/passthrough/passthrough.go#L88

## Timeline

### 2025-04-14T06:05:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-2800563702)

I think that this is intended behavior. What are your expected fixes?
cc @mbobrovskyi @mimowo

### 2025-04-14T06:10:01Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-2800571061)

Maybe there is a way to sanitize the arguments before passing  further.Maybe k8s exposes some utility function for that, but im not sure. ptal @mbobrovskyi 

EDIT: but if there is nothing exposed, then I would assume we can just rely on the validation inside kubectl.

### 2025-04-14T14:37:34Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-2801939928)

I don't know if it would resolve the warning but I think we have some requirements on the passthrough.

Maybe rather than just pass the entire arguments we can parse it and fail if there is more than 3 elements. I think the shape is 3 elements for all this (kubectl {get/describe/delete/..} {resource} {resourceName}).

Anything else we don't allow?

### 2025-04-14T14:38:32Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-2801942969)

> get workload|wl|clusterqueue|cq|localqueue|lq|resourceflavor|rf
> describe workload|wl|clusterqueue|cq|localqueue|lq|resourceflavor|rf
> edit workload|wl|clusterqueue|cq|localqueue|lq|resourceflavor|rf
> patch workload|wl|clusterqueue|cq|localqueue|lq|resourceflavor|rf
> delete clusterqueue|cq|localqueue|lq|resourceflavor|rf
> 

Maybe patch would be tricky actually?

### 2025-04-21T12:50:38Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-2818349565)

> Maybe there is a way to sanitize the arguments before passing further.Maybe k8s exposes some utility function for that, but im not sure. ptal [@mbobrovskyi](https://github.com/mbobrovskyi)
> 
> EDIT: but if there is nothing exposed, then I would assume we can just rely on the validation inside kubectl.

Good point.
@soltysh any ideas on validation we can do as a pass through to kubectl?

### 2025-04-29T12:03:20Z · @soltysh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-2838555798)

> [@soltysh](https://github.com/soltysh) any ideas on validation we can do as a pass through to kubectl?

We don't have any logic around that anywhere in kubectl code. What I can suggest is you can use `os/exec#Cmd`, which will work on all platforms. Your current solution limits you to only be usable on linux. When we run plugins [we use exec.Cmd for win, and the rest syscall.Exec](https://github.com/kubernetes/kubernetes/blob/5be79417862d29aecfadb2735cc42da64dff3ba7/staging/src/k8s.io/kubectl/pkg/cmd/cmd.go#L240-L258). The reasoning behind is that the latter will replace the running binary with a new one, but it only works on linux. The former is a workaround for windows. Other than that, [your proposal](https://github.com/kubernetes-sigs/kueue/tree/main/keps/2076-kueuectl#pass-through) explicitly mentions a set of commands you allow, I'd add a strict validation to only allow those. 

Out of curiosity I found [this article](https://semgrep.dev/docs/cheat-sheets/go-command-injection) specifically discussing the use of `cmd.Exec` but I don't see any sanitation inside there which I could suggest you do, other than just limit the potential commands you allow passing through.

- 2025-07-28T13:02:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-3127151947)
- 2025-07-28T13:02:55Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-08-27T13:12:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-3228159571)
- 2025-08-27T13:12:31Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-09-26T13:29:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-3338741866)
- 2025-09-26T13:30:00Z · @k8s-ci-robot closed this (not_planned)
- 2025-09-26T13:30:01Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-3338742210)

### 2025-10-23T23:31:30Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-3439770262)

/reopen

- 2025-10-23T23:31:34Z · @k8s-ci-robot reopened this
- 2025-10-23T23:31:35Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-3439770604)
- 2025-11-23T00:12:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-3567180749)
- 2025-11-23T00:12:22Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-3567180856)
- 2025-11-23T00:12:22Z · @k8s-ci-robot closed this (not_planned)

### 2026-10-25T15:06:40Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-6399286407)

/reopen

- 2026-10-25T15:06:47Z · @kubernetes-prow reopened this
- 2026-10-25T15:06:48Z · @kubernetes-prow (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-6399287723)
- 2026-10-25T15:08:42Z · @kannon92 referenced in issue [#17707](https://github.com/kubernetes-sigs/kueue/issues/17707)

### 2026-10-25T15:24:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-6399482863)

Hmm. I actually can't reproduce this with snyk anymore. Doesn't look like much changed here but maybe snyk filtered this out as a false positive.

/close

- 2026-10-25T15:24:53Z · @kubernetes-prow closed this (completed)
- 2026-10-25T15:24:54Z · @kubernetes-prow (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4946#issuecomment-6399484181)
