---
kind: issue
number: 9801
title: "Define Logging Levels"
url: "https://github.com/kubernetes-sigs/kueue/issues/9801"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2026-03-11T10:49:30Z
updated: 2026-11-27T13:18:56Z
closed: 2026-11-27T13:18:56Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo", "JanKaczmarski"]
participants: ["dkaluza", "gabesaba", "JanKaczmarski", "mimowo"]
mentioned: ["dkaluza", "jankaczmarski", "kshalot", "olekzabl", "singularity23x0"]
issue_type: null
parent: null
sub_issues: []
closed_by: [16725]
reactions: 2
comments: 11
---

# Issue #9801: Define Logging Levels

## Description

**What would you like to be added**:
I would like to define what we will log at each of our log levels.

**Why is this needed**:
Right now, we do this based on our best judgement. It would be nice to have some rubric to refer to.

This would accomplish 3 goals:
1) increase signal to noise ratio at lower log levels
2) make it more clear to Kueue users what to expect at each log level
3) make it more clear to developers what level to add a new log line at

**Completion requirements**:
- [ ] rubric for developers
- [ ] documentation for kueue users
- [ ] cleanup existing logs to match this rubric

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-11T10:49:32Z · @gabesaba labels: added `kind/feature`
- 2026-03-11T10:51:59Z · @gabesaba referenced in PR [#9795](https://github.com/kubernetes-sigs/kueue/pull/9795)

### 2026-03-11T10:58:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9801#issuecomment-4038376236)

I think for the basis we could use https://github.com/kubernetes/community/blob/master/contributors/devel/sig-instrumentation/logging.md

### 2026-04-30T14:01:41Z · @dkaluza commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9801#issuecomment-4353098058)

In my opinion it would be also good to standardize which fields/keys will always be present in logs and what is their meaning (It can be a separate effort). This can give us sort of contract that can be used in further integrations, e.g. filtering in the log sink. 

Right now it is hard to tell, for example, how is always log level defined in the logs or if it will stay defined in the same way in the future. Especially that mentioned sig-instrumentation is defining it as "v" key in json format, and I haven't seen it in some of our info logs.

- 2026-05-14T11:04:36Z · @mimowo referenced in issue [#11183](https://github.com/kubernetes-sigs/kueue/issues/11183)
- 2026-05-14T11:06:07Z · @gabesaba referenced in PR [#11165](https://github.com/kubernetes-sigs/kueue/pull/11165)

### 2026-08-06T08:49:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9801#issuecomment-5202458779)

We recently observed that some log levels are performance bottlenecks for hot loops at V4 like logAdmissionAttemptIfVerbose.

I'm not yet sure we need to change this V4 log, but let me see if we can have a more structured approach and recommendations to users. 

/assign
Assigning tentatively to work as pet project, but let me know if someone has cycles to focus on that more. I will also welcome folks to brainstorm.

cc @Singularity23x0 @dkaluza @kshalot @olekzabl

- 2026-08-06T08:49:42Z · @kubernetes-prow assigned @mimowo
- 2026-08-11T08:02:08Z · @venuchitta referenced in issue [#14169](https://github.com/kubernetes-sigs/kueue/issues/14169)
- 2026-08-12T19:34:42Z · @venuchitta referenced in issue [#14346](https://github.com/kubernetes-sigs/kueue/issues/14346)
- 2026-08-12T23:06:19Z · @mimowo referenced in PR [#14365](https://github.com/kubernetes-sigs/kueue/pull/14365)
- 2026-09-28T16:18:02Z · @mimowo referenced in PR [#16290](https://github.com/kubernetes-sigs/kueue/pull/16290)
- 2026-09-28T16:21:44Z · @mimowo referenced in issue [#16302](https://github.com/kubernetes-sigs/kueue/issues/16302)
- 2026-10-05T17:14:51Z · @mimowo referenced in PR [#16725](https://github.com/kubernetes-sigs/kueue/pull/16725)
- 2026-10-08T16:50:01Z · @kubernetes-prow closed this (completed)

### 2026-10-08T16:54:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9801#issuecomment-6064837942)

/reopen
i will continue on migration

- 2026-10-08T16:54:20Z · @kubernetes-prow reopened this
- 2026-10-08T16:54:21Z · @kubernetes-prow (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9801#issuecomment-6064840209)
- 2026-10-12T15:29:21Z · @mimowo referenced in PR [#17093](https://github.com/kubernetes-sigs/kueue/pull/17093)
- 2026-10-15T06:50:39Z · @mimowo referenced in PR [#17227](https://github.com/kubernetes-sigs/kueue/pull/17227)
- 2026-10-16T21:58:33Z · @mimowo referenced in PR [#17294](https://github.com/kubernetes-sigs/kueue/pull/17294)
- 2026-10-26T13:14:32Z · @mimowo referenced in PR [#17746](https://github.com/kubernetes-sigs/kueue/pull/17746)
- 2026-10-26T13:56:52Z · @mimowo referenced in PR [#17747](https://github.com/kubernetes-sigs/kueue/pull/17747)
- 2026-11-17T11:31:06Z · @mimowo referenced in issue [#18101](https://github.com/kubernetes-sigs/kueue/issues/18101)

### 2026-11-17T11:31:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9801#issuecomment-6946816202)

/assign @JanKaczmarski 
Who is going to align the remaining controllers

- 2026-11-17T11:31:35Z · @kubernetes-prow assigned @JanKaczmarski
- 2026-11-18T10:56:02Z · @JanKaczmarski referenced in PR [#19034](https://github.com/kubernetes-sigs/kueue/pull/19034)
- 2026-11-18T12:23:33Z · @JanKaczmarski referenced in PR [#19042](https://github.com/kubernetes-sigs/kueue/pull/19042)
- 2026-11-18T12:25:22Z · @JanKaczmarski referenced in PR [#19043](https://github.com/kubernetes-sigs/kueue/pull/19043)
- 2026-11-18T12:29:22Z · @JanKaczmarski referenced in PR [#19044](https://github.com/kubernetes-sigs/kueue/pull/19044)
- 2026-11-19T12:02:25Z · @JanKaczmarski referenced in PR [#19135](https://github.com/kubernetes-sigs/kueue/pull/19135)
- 2026-11-19T12:02:35Z · @JanKaczmarski referenced in PR [#19136](https://github.com/kubernetes-sigs/kueue/pull/19136)
- 2026-11-19T12:02:44Z · @JanKaczmarski referenced in PR [#19137](https://github.com/kubernetes-sigs/kueue/pull/19137)
- 2026-11-19T12:02:54Z · @JanKaczmarski referenced in PR [#19138](https://github.com/kubernetes-sigs/kueue/pull/19138)

### 2026-11-20T12:54:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9801#issuecomment-7040046971)

@JanKaczmarski I also noticed two things requiring fixes here:
1. the logging policy is not referenced currently from the Contribution Guidelines and https://github.com/kubernetes-sigs/kueue/blob/main/CONTRIBUTING.md
2. the coding guide still references inconsistent logging levels

Could you please handle those issues?

### 2026-11-20T13:11:28Z · @JanKaczmarski commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9801#issuecomment-7040394638)

> [@JanKaczmarski](https://github.com/JanKaczmarski) I also noticed two things requiring fixes here:
> 
> 1. the logging policy is not referenced currently from the Contribution Guidelines and https://github.com/kubernetes-sigs/kueue/blob/main/CONTRIBUTING.md
> 2. the coding guide still references inconsistent logging levels
> 
> Could you please handle those issues?

Yep, its on my TODO list

- 2026-11-20T13:18:36Z · @JanKaczmarski referenced in PR [#19205](https://github.com/kubernetes-sigs/kueue/pull/19205)
- 2026-11-20T13:20:03Z · @JanKaczmarski referenced in PR [#19206](https://github.com/kubernetes-sigs/kueue/pull/19206)
- 2026-11-20T13:20:19Z · @JanKaczmarski referenced in PR [#19207](https://github.com/kubernetes-sigs/kueue/pull/19207)
- 2026-11-20T14:04:39Z · @JanKaczmarski referenced in PR [#19210](https://github.com/kubernetes-sigs/kueue/pull/19210)
- 2026-11-20T14:05:01Z · @JanKaczmarski referenced in PR [#19211](https://github.com/kubernetes-sigs/kueue/pull/19211)
- 2026-11-20T14:05:25Z · @JanKaczmarski referenced in PR [#19212](https://github.com/kubernetes-sigs/kueue/pull/19212)

### 2026-11-20T16:15:29Z · @JanKaczmarski commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9801#issuecomment-7044503642)

I covered 125 files and 2,399 (`+1,427` / `-972`) lines with my PRs for alligning with the logging policy. I also updated agent skills and user facing docs to enforce new policy (#19212).

I think we are on good way to close this issue when https://github.com/kubernetes-sigs/kueue/issues/18101 is merged.

### 2026-11-20T16:54:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9801#issuecomment-7045386112)

sgtm

- 2026-11-25T12:47:44Z · @JanKaczmarski referenced in issue [#19666](https://github.com/kubernetes-sigs/kueue/issues/19666)

### 2026-11-27T13:18:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9801#issuecomment-7219324254)

/close
I believe the premise of the issue is delivered. We have one follow up which can be handled separately: https://github.com/kubernetes-sigs/kueue/issues/19862

- 2026-11-27T13:18:56Z · @mimowo closed this (completed)
