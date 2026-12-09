---
kind: issue
number: 1997
title: "Split Makefile"
url: "https://github.com/kubernetes-sigs/kueue/issues/1997"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-04-17T13:04:12Z
updated: 2024-05-09T21:01:40Z
closed: 2024-05-09T21:01:40Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn", "trasc"]
participants: ["alculquicondor", "trasc", "vladikkuzn"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2116]
reactions: 3
comments: 3
---

# Issue #1997: Split Makefile

## Description

**What would you like to be cleaned**:

We can at least split all tool installations to a separate Makefile (`build/tools`) and external CRDs (`build/crds`).

We can also consider the debug image in `build/debug`, although this is just one rule.

And finally, we can put the different test rules inside the `test` folder.

**Why is this needed**:

The Makefile is getting too big to follow. Since the Makefile sometimes serves as documentation for developers, it's still useful to have the widely used directives in the root file.

## Timeline

- 2024-04-17T13:04:12Z · @alculquicondor labels: added `kind/cleanup`

### 2024-04-17T13:04:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1997#issuecomment-2061216337)

/assign @trasc

- 2024-04-17T13:04:35Z · @k8s-ci-robot assigned @trasc
- 2024-04-18T12:41:33Z · @alculquicondor referenced in kubernetes/test-infra PR [#32462](https://github.com/kubernetes/test-infra/pull/32462)

### 2024-04-26T11:51:23Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1997#issuecomment-2079235648)

/assign

- 2024-04-26T11:51:25Z · @k8s-ci-robot assigned @vladikkuzn

### 2024-04-26T14:41:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1997#issuecomment-2079531900)

When splitting the Makefile, keep in mind that there is CI job that depends on the current target: https://github.com/kubernetes/test-infra/blob/7520ad96a99792cf20e7ed6e2387589d2801952e/config/jobs/kubernetes-sigs/kueue/kueue-presubmits-main.yaml#L299

I think you can just leave the target with the same name and make it call the target in the other makefile.

- 2024-05-02T22:52:09Z · @vladikkuzn referenced in PR [#2116](https://github.com/kubernetes-sigs/kueue/pull/2116)
- 2024-05-09T21:01:40Z · @k8s-ci-robot closed this (completed)
