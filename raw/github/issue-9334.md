---
kind: issue
number: 9334
title: "`readOnlyRootFilesystem:true` or `runAsUser!=0` causes silent misconfiguration in kueueviz frontend"
url: "https://github.com/kubernetes-sigs/kueue/issues/9334"
state: closed
state_reason: completed
author: ziadmoubayed
author_association: CONTRIBUTOR
created: 2026-02-18T09:06:34Z
updated: 2026-03-19T18:06:35Z
closed: 2026-03-19T18:06:35Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "ziadmoubayed"]
mentioned: ["ziadmoubayed"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9397]
reactions: 0
comments: 6
---

# Issue #9334: `readOnlyRootFilesystem:true` or `runAsUser!=0` causes silent misconfiguration in kueueviz frontend

## Description

**What happened**:

When deploying kueueviz with `containerSecurityContext.readOnlyRootFilesystem: true` (which is the default in values.yaml) or setting `runAsUser!=0`, the frontend container fails to generate build/env.js at startup. 
1. The build directory is owned by root incompatible with `runAsUser!=0`
2. `readOnlyRootFilesystem` is not compatible with start.sh logic.

The failure is silent and npx serve starts, but the frontend loads the baked-in default env.js from the image (ws://localhost:8080), causing the dashboard to be unable to connect to the backend regardless of what REACT_APP_WEBSOCKET_URL is set to.

**What you expected to happen**:
Frontend would respect `REACT_APP_WEBSOCKET_URL` configuration

**How to reproduce it (as minimally and precisely as possible)**:

Set `readOnlyRootFilesystem: true` or `runAsUser: 1000` when deploying kueueviz frontend

**Anything else we need to know?**:
kueue values.yaml chart defaults to `readOnlyRootFilesystem: true` so i am afraid this might hurt users when released.

**Environment**:
- Kubernetes version (use `kubectl version`): `v1.32.11`
- Kueue version (use `git describe --tags --dirty --always`): `v1.16.0`

## Timeline

- 2026-02-18T09:06:35Z · @ziadmoubayed labels: added `kind/bug`

### 2026-02-18T09:08:58Z · @ziadmoubayed commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9334#issuecomment-3919571090)

Happy to pick this up. I feel a clean solution would be to mount env.js via config map. Unfortunately this would introduce a small _breaking change_ (currently frontend backend config is defined with env).
Curious what you think

### 2026-02-18T10:46:44Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9334#issuecomment-3920081527)

Thank you for the reporting!

@ziadmoubayed so you are saying this PR https://github.com/kubernetes-sigs/kueue/pull/9311 is a regression? Should we change the defaults then in this PR?

### 2026-02-18T10:52:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9334#issuecomment-3920106911)

I see, so we could move forward "mounting env.js via configMap", I think I'm ok with that, but we should mention in the release notes the upgrade steps.

### 2026-02-18T11:52:04Z · @ziadmoubayed commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9334#issuecomment-3920390420)

> Thank you for the reporting!
> 
> [@ziadmoubayed](https://github.com/ziadmoubayed) so you are saying this PR [#9311](https://github.com/kubernetes-sigs/kueue/pull/9311) is a regression? Should we change the defaults then in this PR?

Unfortunately my previous PR introduces a regression. Updating the default values here: https://github.com/kubernetes-sigs/kueue/pull/9339

### 2026-02-18T11:52:25Z · @ziadmoubayed commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9334#issuecomment-3920391913)

> I see, so we could move forward "mounting env.js via configMap", I think I'm ok with that, but we should mention in the release notes the upgrade steps.

Thanks, will pick this up

### 2026-02-18T12:04:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9334#issuecomment-3920445595)

ok and then we will change the default values and fix it properly in 0.17+

- 2026-02-20T13:54:23Z · @ziadmoubayed referenced in PR [#9397](https://github.com/kubernetes-sigs/kueue/pull/9397)
- 2026-03-19T18:06:35Z · @k8s-ci-robot closed this (completed)
