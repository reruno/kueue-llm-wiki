---
kind: issue
number: 4755
title: "Document KueueViz installation in a production suitable documentation"
url: "https://github.com/kubernetes-sigs/kueue/issues/4755"
state: closed
state_reason: completed
author: akram
author_association: MEMBER
created: 2025-03-22T19:32:23Z
updated: 2025-07-21T08:38:34Z
closed: 2025-07-21T08:38:34Z
labels: ["good first issue", "help wanted", "kind/documentation", "area/dashboard"]
milestone: null
assignees: ["samzong"]
participants: ["akram", "kafonek", "mimowo", "samzong", "tenzen-y"]
mentioned: ["akram", "kafonek", "kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5988]
reactions: 0
comments: 11
---

# Issue #4755: Document KueueViz installation in a production suitable documentation

## Description

**What would you like to be cleaned**:

Document KueueViz installation in a production suitable documentation

**Why is this needed**:

KueueViz is getting promoted form experimental to non-experimental and aims to reach production release.
For this to happen, users need a properly documentation installation process available on kueue website.

## Timeline

- 2025-03-22T19:32:24Z · @akram labels: added `kind/cleanup`
- 2025-03-22T19:32:51Z · @akram referenced in PR [#4752](https://github.com/kubernetes-sigs/kueue/pull/4752)

### 2025-03-22T19:33:01Z · @akram commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4755#issuecomment-2745421850)

/kind dashboard

- 2025-03-22T19:33:04Z · @k8s-ci-robot labels: added `area/dashboard`, `kind/documentation`

### 2025-03-22T19:33:32Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4755#issuecomment-2745422312)

/kind documentation

### 2025-03-24T16:04:25Z · @kafonek commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4755#issuecomment-2748646079)

@akram if it helps, here's my experience deploying KueueViz:

Local (docker-desktop) deployment: 
  - `kubectl port-forward svc/kueue-kueue-viz-frontend -n kueue-system 8080`
  - `kubectl port-forward svc/kueue-kueue-viz-backend  -n kueue-system 8081:8080`
  - Edit the `kueue-viz-frontend` Deployment to set env `REACT_APP_WEBSOCKET_URL=ws://localhost:8081`

For a multi-user cluster that controls ingress through Twingate-style software defined perimeter, the setup was roughly the same just switch out `kubectl port-forward` with defined uris. One small quality of life change would be defining the backend uri in the helm chart.

### 2025-03-31T16:47:32Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4755#issuecomment-2766808032)

@kafonek thank you for the feedback. This is also what I use for local testing. And I want to document the different cases like:
- vanilla kubernetes with ingress controller installed
- kubernetes without ingress controller
- optionally OpenShift

all these 3 scenarios works but requires a bit of guidance

### 2025-04-14T21:20:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4755#issuecomment-2803053785)

/remove-kind cleanup

- 2025-04-14T21:20:34Z · @k8s-ci-robot labels: removed `kind/cleanup`

### 2025-06-13T15:40:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4755#issuecomment-2970783217)

/help wanted
I think this could be a subpage under https://kueue.sigs.k8s.io/docs/tasks/manage/, say "Enable KueueViz". 

cc @kannon92 @akram do you know some folks with cycles to prepare such a doc?

### 2025-06-13T15:41:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4755#issuecomment-2970785372)

/help-wanted

### 2025-06-13T15:42:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4755#issuecomment-2970787507)

/good-first-issue

- 2025-06-13T15:42:35Z · @k8s-ci-robot (bot): @mimowo: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any c… · [link](https://github.com/kubernetes-sigs/kueue/issues/4755#issuecomment-2970787612)
- 2025-06-13T15:42:36Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2025-07-15T00:34:38Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4755#issuecomment-3071490513)

/assign samzong

This may take some time. I need to set up the local environment for kueue, and I also hope to make more types of contributions.

- 2025-07-15T00:34:40Z · @k8s-ci-robot assigned @samzong
- 2025-07-16T04:32:05Z · @samzong referenced in PR [#5988](https://github.com/kubernetes-sigs/kueue/pull/5988)

### 2025-07-16T04:34:04Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4755#issuecomment-3076701049)

- #5988

I have completed the initial the doc. help review it pls.

thanks.
- 2025-07-21T08:38:34Z · @k8s-ci-robot closed this (completed)
