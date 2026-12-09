---
kind: issue
number: 3880
title: "Add configuration parameters to kueue-viz backend (listen-port, logs, verbosity, etc...)"
url: "https://github.com/kubernetes-sigs/kueue/issues/3880"
state: closed
state_reason: completed
author: akram
author_association: MEMBER
created: 2024-12-18T12:26:30Z
updated: 2026-10-23T12:23:52Z
closed: 2026-10-23T12:23:52Z
labels: ["kind/feature", "good first issue", "help wanted", "area/dashboard"]
milestone: null
assignees: ["manidharanupoju24"]
participants: ["akram", "lekaf974", "manidharanupoju24", "mimowo", "schnell3526", "SD-13", "Smuger", "vihaan-that"]
mentioned: ["akram", "lekaf974", "sd-13", "smuger"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4178, 16522]
reactions: 0
comments: 15
---

# Issue #3880: Add configuration parameters to kueue-viz backend (listen-port, logs, verbosity, etc...)

## Description

**What would you like to be added**:
Add configuration parameters to kueue-viz backend (listen-port, logs, verbosity, etc...)

**Why is this needed**:
In the evenutality of grouping frontend and backend containers into the same pod, listen ports should be parametrizable.
Currently they are hardcoded both for frontend and backend to 8080; making it impossible to have frontend and backend in the same pod.

**Completion requirements**:
Have a parameter `--listen=0.0.0.0:8181` to the backend and other startup parameters.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-18T12:26:30Z · @akram labels: added `kind/feature`

### 2024-12-18T12:28:06Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-2551195773)

/help
/good-first-issue

- 2024-12-18T12:28:09Z · @k8s-ci-robot (bot): @akram: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any co… · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-2551195856)
- 2024-12-18T12:28:09Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2024-12-18T16:32:11Z · @SD-13 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-2551778129)

Hey @akram, I am new to this project and want to work on this issue.

I have a few doubts -
what would be the default backend port? 8181?
where else we need to update to use parameter values?
- https://github.com/kubernetes-sigs/kueue/blob/f98a2f99d49e0ffcd8c8c7515e1328ffd398f1c9/cmd/experimental/kueue-viz/backend/main.go#L49
- the backend dockerfile
- docs

### 2024-12-18T17:48:17Z · @vihaan-that commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-2551932493)

Dear @akram I would like to know if the issue is still up, as I want to take my chance at solving it.

Thank you

### 2024-12-18T20:33:41Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-2552218326)

> Hey @akram, I am new to this project and want to work on this issue.
> 
> I have a few doubts - what would be the default backend port? 8181? where else we need to update to use parameter values?
> 
> * https://github.com/kubernetes-sigs/kueue/blob/f98a2f99d49e0ffcd8c8c7515e1328ffd398f1c9/cmd/experimental/kueue-viz/backend/main.go#L49
> * the backend dockerfile
> * docs

hi @SD-13 ,

initially the default port was `8080` . You can keep this value as default or use `8181` . The thing is that, in the future we may have `kueue-viz-frontend` and  `kueue-viz-backend` live in the same pod, so they must use different ports. `frontend` already uses `8080` as a default port. So, use `8181` by default for  `backend` would allow to have no configuration.

- 2025-01-04T18:29:50Z · @SD-13 referenced in PR [#3926](https://github.com/kubernetes-sigs/kueue/pull/3926)

### 2025-01-24T11:34:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-2612309285)

/kind dashboard

- 2025-01-24T11:34:32Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-02-09T04:25:03Z · @lekaf974 referenced in PR [#4178](https://github.com/kubernetes-sigs/kueue/pull/4178)

### 2025-02-09T04:26:55Z · @lekaf974 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-2646062800)

@akram I proposed a configuration based approach with my PR can you take a look and give feedback

- 2025-03-03T12:45:18Z · @k8s-ci-robot closed this (completed)

### 2025-03-03T12:47:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-2694287795)

/reopen
As the issue seems to suggest more things should be configurable that just the port.
I will let @akram to close the issue when it can be considered done.

- 2025-03-03T12:47:16Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-2694288164)
- 2025-03-03T12:47:16Z · @k8s-ci-robot reopened this

### 2025-03-05T23:53:26Z · @lekaf974 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-2702341412)

@akram I can enhance the starting point, what would be the list of variables to handle ?

### 2025-09-06T10:56:29Z · @Smuger commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-3261847401)

@akram @lekaf974 

My PR is removing some hardcoded dashboard configuration. Should I just add your stuff too?

https://github.com/kubernetes-sigs/kueue/pull/6682

### 2025-09-06T13:07:24Z · @lekaf974 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-3262120361)

@Smuger Not sure because the request which impacting more the code itself and your PR is more k8s, hlem related. But I am not deeply involve in this project to give a vlear answer

### 2026-02-04T15:35:09Z · @schnell3526 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-3848157647)

Hi @akram @lekaf974,

Is anyone still actively working on this? I'd like to pick up the remaining work:

- Add CLI flags (e.g., `--listen`, `--log-level`)
- Make logs and verbosity configurable

I'm thinking of using cobra/pflag alongside the existing viper setup to support both CLI flags and environment variables.

Let me know if this approach sounds good, or if there's anything else that should be included.

### 2026-04-06T02:36:59Z · @manidharanupoju24 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-4190056885)

/assign

- 2026-04-06T02:37:02Z · @k8s-ci-robot assigned @manidharanupoju24

### 2026-04-06T02:41:08Z · @manidharanupoju24 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3880#issuecomment-4190069449)

Hi @akram! I'm assigned to this issue. 
The linked PR #4178 seems to have addressed the listen-port requirement.

Are there remaining items still needed that I should work on? Happy to continue if so!

- 2026-10-01T23:49:17Z · @asivanadi0 referenced in PR [#16522](https://github.com/kubernetes-sigs/kueue/pull/16522)
- 2026-10-23T12:23:52Z · @kubernetes-prow closed this (completed)
