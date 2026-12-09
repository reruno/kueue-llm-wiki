---
kind: issue
number: 1795
title: "Address all the disabled warnings given by shell check"
url: "https://github.com/kubernetes-sigs/kueue/issues/1795"
state: closed
state_reason: completed
author: "Vandit1604"
author_association: CONTRIBUTOR
created: 2024-03-04T17:04:56Z
updated: 2024-08-05T16:36:34Z
closed: 2024-08-05T16:36:32Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["Vandit1604"]
participants: ["tenzen-y", "Vandit1604"]
mentioned: ["tenzen-y", "vandit1604"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 14
---

# Issue #1795: Address all the disabled warnings given by shell check

## Description

**What would you like to be cleaned**:
In https://github.com/kubernetes-sigs/kueue/pull/1552, We added shell check to the repository. Currently, we are ignoring a lot of shell check warnings.

```shell
# Currently disabled these errors will take care of them later
DISABLED_ERRORS="SC2002,SC3028,SC3054,SC3014,SC3040,SC3046,SC3030,SC3010,SC3037,SC3045,SC3006,SC3018,SC3016,SC3011,SC3044,SC3043,SC3060,SC3024,SC1091,SC2066,SC2086,SC2034,SC1083,SC1009,SC1073,SC1072,SC2155,SC2046"
```

This issue tracks the progress we make on addressing all the disabled errors/warnings given by shell check. See https://github.com/kubernetes-sigs/kueue/pull/1552 for more information.
 
**Why is this needed**:
The goals of Shell Check and addressing all the warnings are:

- To point out and clarify typical beginner's syntax issues that cause a shell to give cryptic error messages.

- To point out and clarify typical intermediate level semantic problems that cause a shell to behave strangely and counter-intuitively.

- To point out subtle caveats, corner cases and pitfalls that may cause an advanced user's otherwise working script to fail under future circumstances.

## Timeline

- 2024-03-04T17:04:56Z · @Vandit1604 labels: added `kind/cleanup`

### 2024-03-04T17:05:35Z · @Vandit1604 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-1977062794)

/assign

- 2024-03-04T17:05:38Z · @k8s-ci-robot assigned @Vandit1604
- 2024-03-04T17:06:19Z · @Vandit1604 referenced in PR [#1552](https://github.com/kubernetes-sigs/kueue/pull/1552)

### 2024-03-04T18:08:09Z · @Vandit1604 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-1977172832)

https://github.com/kubernetes-sigs/kueue/pull/1552#issuecomment-1976589359 

Leaving this here so I don't forget this.

- 2024-06-06T23:36:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2153568163)
- 2024-06-06T23:36:33Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-07T06:58:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2154214078)

/remove-lifecycle stale

- 2024-06-07T06:58:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-06-07T06:58:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2154214312)

@Vandit1604 Still working on this?

### 2024-06-07T11:07:05Z · @Vandit1604 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2154612317)

Hi @tenzen-y 
Most of the disabled errors and warnings are already solved and taken care of, see https://github.com/kubernetes-sigs/kueue/pull/1840#discussion_r1542880280

Currently, we are ignoring these errors/warnings, see [shellcheckrc](https://github.com/kubernetes-sigs/kueue/blob/main/.shellcheckrc)

```shell
# Currently disabled these errors will take care of them later

# Not following: (error message here)
# https://github.com/koalaman/shellcheck/wiki/SC1091
disable=SC1091
# Since you double quoted this, it will not word split, and the loop will only run once
# https://github.com/koalaman/shellcheck/wiki/SC2066
disable=SC2066
# Double quote to prevent globbing and word splitting
# https://github.com/koalaman/shellcheck/wiki/SC2086
disable=SC2086
# foo appears unused. Verify it or export it
# https://github.com/koalaman/shellcheck/wiki/SC2034
disable=SC2034
# This {/} is literal. Check if ; is missing or quote the expression.
# https://github.com/koalaman/shellcheck/wiki/SC1083
disable=SC1083
# Declare and assign separately to avoid masking return values
# https://github.com/koalaman/shellcheck/wiki/SC2155
disable=SC2155
# Quote this to prevent word splitting
# https://github.com/koalaman/shellcheck/wiki/SC2046
disable=SC2046
```

I checked and disabled all of these and ran `make shell-lint` and there were no errors 🎆 
should I go ahead and remove the [configuration where we are disabling them](https://github.com/kubernetes-sigs/kueue/blob/main/.shellcheckrc#L9-L31) in shell check?

### 2024-06-12T12:12:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2162855350)

> Hi @tenzen-y Most of the disabled errors and warnings are already solved and taken care of, see [#1840 (comment)](https://github.com/kubernetes-sigs/kueue/pull/1840#discussion_r1542880280)
> 
> Currently, we are ignoring these errors/warnings, see [shellcheckrc](https://github.com/kubernetes-sigs/kueue/blob/main/.shellcheckrc)
> 
> ```shell
> # Currently disabled these errors will take care of them later
> 
> # Not following: (error message here)
> # https://github.com/koalaman/shellcheck/wiki/SC1091
> disable=SC1091
> # Since you double quoted this, it will not word split, and the loop will only run once
> # https://github.com/koalaman/shellcheck/wiki/SC2066
> disable=SC2066
> # Double quote to prevent globbing and word splitting
> # https://github.com/koalaman/shellcheck/wiki/SC2086
> disable=SC2086
> # foo appears unused. Verify it or export it
> # https://github.com/koalaman/shellcheck/wiki/SC2034
> disable=SC2034
> # This {/} is literal. Check if ; is missing or quote the expression.
> # https://github.com/koalaman/shellcheck/wiki/SC1083
> disable=SC1083
> # Declare and assign separately to avoid masking return values
> # https://github.com/koalaman/shellcheck/wiki/SC2155
> disable=SC2155
> # Quote this to prevent word splitting
> # https://github.com/koalaman/shellcheck/wiki/SC2046
> disable=SC2046
> ```
> 
> I checked and disabled all of these and ran `make shell-lint` and there were no errors 🎆 should I go ahead and remove the [configuration where we are disabling them](https://github.com/kubernetes-sigs/kueue/blob/main/.shellcheckrc#L9-L31) in shell check?

Oh, thank you for investigating it!
Yeah, could you open PR to disable ignoring settings?

### 2024-06-13T18:47:23Z · @Vandit1604 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2166544308)

Sure [Done: #2410] @tenzen-y

- 2024-06-13T18:56:31Z · @Vandit1604 referenced in PR [#2410](https://github.com/kubernetes-sigs/kueue/pull/2410)

### 2024-06-13T20:10:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2166681025)

Uhm, I'm suspecting that the shellcheck doesn't work fine in this repository since I can see some lint errors once I manually perform the shellcheck against https://github.com/kubernetes-sigs/kueue/blob/main/hack/multikueue-e2e-test.sh in the https://www.shellcheck.net/.

### 2024-06-13T20:13:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2166685223)

@Vandit1604 could you investigate the reason why shellcheck doesn't work fine?

### 2024-06-15T16:23:33Z · @Vandit1604 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2170140079)

@tenzen-y here, `scripts_to_check`  variable was holding only 1 file https://github.com/kubernetes-sigs/kueue/blob/main/hack/verify-shellcheck.sh#L24 because it was not an array and shell check was running only over it on single file. That's why it was not working.

I have pushed the changes in https://github.com/kubernetes-sigs/kueue/pull/2410 to fix it.

### 2024-06-16T10:47:43Z · @Vandit1604 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2171429197)

I have updated the PR to only solve shellcheck not working. Addressing all shellcheck disabled warnings will be done in another seperate PR.

- 2024-08-05T16:36:14Z · @tenzen-y referenced in PR [#2763](https://github.com/kubernetes-sigs/kueue/pull/2763)

### 2024-08-05T16:36:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2269476406)

Resolved by https://github.com/kubernetes-sigs/kueue/pull/2763
/close

- 2024-08-05T16:36:32Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1795#issuecomment-2269476554)
- 2024-08-05T16:36:32Z · @k8s-ci-robot closed this (completed)
