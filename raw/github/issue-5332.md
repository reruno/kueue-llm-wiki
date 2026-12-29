---
kind: issue
number: 5332
title: "[Dashboard] Typescript usage in frontend"
url: "https://github.com/kubernetes-sigs/kueue/issues/5332"
state: open
author: "kannon92"
author_association: MEMBER
created: 2025-05-23T16:35:26Z
updated: 2026-12-11T14:13:57Z
closed: null
labels: ["kind/feature", "area/dashboard"]
milestone: null
assignees: ["unaimeds"]
participants: ["danylott", "kannon92", "mbobrovskyi", "unaimeds"]
mentioned: ["danylott", "kannon92", "mbobrovskyi", "mimowo", "mykysha"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #5332: [Dashboard] Typescript usage in frontend

## Description

**What would you like to be added**:

It would be nice to see us use typescript in the frontend to help with maintainability.

**Why is this needed**:

Typescript provides typechecking and helps maintain Javascript.

## Timeline

- 2025-05-23T16:35:27Z · @kannon92 labels: added `kind/feature`

### 2025-05-23T16:35:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-2905055422)

/kind dashboard

- 2025-05-23T16:35:35Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-08-21T17:26:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-3211495984)
- 2025-08-21T17:26:59Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-09-20T17:38:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-3315132213)
- 2025-09-20T17:38:50Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-10-20T17:58:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-3423168514)
- 2025-10-20T17:58:58Z · @k8s-ci-robot closed this (not_planned)
- 2025-10-20T17:58:59Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-3423168839)

### 2026-12-10T13:46:11Z · @unaimeds commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-7588062613)

Hi, I would like to work on this. Using TypeScript in the frontend is the right move and would prevent any future or already existing issues with incorrect type usage. Example of such issue is #16276, which was caused by JavaScript code trying to access non-existent `preemption` field on workload type. TypeScript would reject that during type check, thus preventing the bug.

/reopen

- 2026-12-10T13:46:19Z · @kubernetes-prow reopened this
- 2026-12-10T13:46:20Z · @kubernetes-prow (bot): @unaimeds: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-7588066960)

### 2026-12-10T13:52:41Z · @unaimeds commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-7588239476)

However, I would first do a cleanup of the frontend: Move files into their respective directories (root and child components in a separate or single `components` directory - to be decided, contexts in `context/`, hooks in `hook/`, and so on). Only then start replacing JavaScript code with TypeScript when the file layout is settled.

I'm happy to work on both cleanups and typescript in kueueviz.

What do you think?
@kannon92 @mimowo @mykysha @danylott @mbobrovskyi

### 2026-12-10T13:52:50Z · @unaimeds commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-7588243797)

/assign

- 2026-12-10T13:52:54Z · @kubernetes-prow assigned @unaimeds

### 2026-12-10T14:00:31Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-7588452822)

Sounds great!

Thanks for taking this on.

### 2026-12-10T14:09:01Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-7588691825)

/remove-lifecycle rotten

- 2026-12-10T14:09:04Z · @kubernetes-prow labels: removed `lifecycle/rotten`

### 2026-12-10T14:11:44Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-7588766380)

Thanks for picking this up! +1 to doing the restructure first.

### 2026-12-11T14:13:57Z · @danylott commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5332#issuecomment-7623210742)

+1 from me too, thanks for taking this on!

A few small suggestions to keep the reviews easy:
- Keep the directory restructure in its own PR with no logic changes, and keep the layout simple (there are only around 25 source files).
- Add a `tsc --noEmit` check to the frontend CI script when you set up TypeScript, since `vite build` does not check types.
- Migrate files from JS to TS in small PRs (for example `types/` + `utils/` + hooks first, then pages/components) using `allowJs` during the transition.
- Keep WebSocket payload types explicit per endpoint so TypeScript actually catches field mismatches like #16276.

- 2026-12-16T15:31:16Z · @unaimeds referenced in PR [#21284](https://github.com/kubernetes-sigs/kueue/pull/21284)
- 2026-12-18T23:14:33Z · @unaimeds referenced in PR [#21446](https://github.com/kubernetes-sigs/kueue/pull/21446)
- 2026-12-28T16:17:31Z · @unaimeds referenced in PR [#21704](https://github.com/kubernetes-sigs/kueue/pull/21704)
