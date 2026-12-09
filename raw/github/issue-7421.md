---
kind: issue
number: 7421
title: "Add an agents file to Kueue to better enable AI assistants"
url: "https://github.com/kubernetes-sigs/kueue/issues/7421"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-10-28T18:07:00Z
updated: 2026-07-13T20:57:02Z
closed: 2026-07-13T20:57:02Z
labels: ["priority/important-longterm", "area/agents"]
milestone: null
assignees: ["amy"]
participants: ["amy", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["kannon92", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 17
---

# Issue #7421: Add an agents file to Kueue to better enable AI assistants

## Description

Following https://github.com/kubernetes/kubernetes/pull/133386,

It would be nice to have an Agents file that can aide in common Kueue development practices.

## Timeline

- 2025-10-28T19:21:38Z · @kannon92 referenced in PR [#7422](https://github.com/kubernetes-sigs/kueue/pull/7422)

### 2025-10-28T19:21:58Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-3458125914)

I added https://github.com/kubernetes-sigs/kueue/pull/7422

### 2025-10-29T06:29:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-3460037786)

I have no objections, but I would like to wait for https://github.com/kubernetes/kubernetes/pull/133386 completion.

### 2025-10-29T18:01:22Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-3462904960)

> I have no objections, but I would like to wait for [kubernetes/kubernetes#133386](https://github.com/kubernetes/kubernetes/pull/133386) completion.

Why should we wait for kubernetes PR to merge?

It sounds like the author has left it to go stale.

- https://github.com/kubernetes-sigs/cluster-api-provider-azure/pull/5899

I also am adding an agents file to JobSet.

https://github.com/kubernetes-sigs/cluster-api-provider-azure/pull/5899#issuecomment-3405930946

They at least highlight a few other repos in kubernetes that merged the agents directory. I don't think we need to wait for k/k PR to merge if we want this change.

### 2025-12-19T10:42:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-3674560364)

/priority important-longterm

- 2025-12-19T10:42:22Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T11:47:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4089571311)
- 2026-03-19T11:47:24Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T12:16:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4273622105)
- 2026-04-18T12:16:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-04-23T16:49:43Z · @amy referenced in issue [#10736](https://github.com/kubernetes-sigs/kueue/issues/10736)

### 2026-04-23T16:50:59Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4306218700)

/assign 

I'd like to pick this up. Its currently annoying getting my agent to relearn simple things its already learned. High level... I think we need a top level AGENT.md file under like 200 lines. And then have it point out to children AGENT.md files for specific knowledge in other areas of the codebase.

- 2026-04-23T16:51:02Z · @k8s-ci-robot assigned @amy

### 2026-04-23T17:03:46Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4306291278)

I created https://github.com/kubernetes-sigs/kueue/pull/7422 but I mostly just used Claude to generate it.

### 2026-04-23T17:07:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4306312966)

> I'd like to pick this up. Its currently annoying getting my agent to relearn simple things its already learned. High level... I think we need a top level AGENT.md file under like 200 lines. And then have it point out to children AGENT.md files for specific knowledge in other areas of the codebase.

Yes, I want an agant to be skillful in flake debugging, started something effort on this here: https://github.com/mimowo/kueue/blob/agent-skill/agents/stills/flake-debugger/SKILL.md wdyt?

### 2026-04-23T17:50:45Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4306579126)

@mimowo btw is this path on purpose: `agents/stills/flake-debugger/SKILL.md`? 
Should it be stills -> skills

### 2026-04-23T17:54:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4306608433)

nah, you are right, it was me just putting something quickly together and making typos on the way.

### 2026-04-24T12:00:54Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4312964447)

/remove-lifecycle rotten
We have the PR here: https://github.com/kubernetes-sigs/kueue/pull/10744 with a slightly different approach -using skills rather than just generic AGENTS.md

- 2026-04-24T12:00:56Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-04-24T12:19:44Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4313082681)

> We have the PR here: https://github.com/kubernetes-sigs/kueue/pull/10744 with a slightly different approach -using skills rather than just generic AGENTS.md

Yeah I think... we need both. Also we should think about using file hierarchy/table of contents a lot so that context sizes don't explode. Ex: let's say the list of skills becomes large, we can group different skills for agents to walk through different hierarchies of table of contents eventually. (No need to optimize now) We can also string skills together to dedupe prompting. So like to do Skill Z, look at skills A, B, C.

Agents.md I view as a landing page for agents. So we can have it point to ops, Kueue contribution productivity (ex how do you run different types of tests), code walkthroughs (point to deep wiki), etc.

Lots to think about. But yeah as these things grow... testing of these files for PRs is a concern to me.

### 2026-05-11T14:01:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4421419978)

I think we can close this as we have implemented already a slightly different approach: minimal agents.md, and the more involving logic is moved into skills: https://github.com/kubernetes-sigs/kueue/pull/10744

### 2026-05-11T14:04:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4421438159)

/area agents

- 2026-05-11T14:04:05Z · @k8s-ci-robot labels: added `area/agents`

### 2026-07-13T20:55:10Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4962598267)

@kannon92 we can probably close this in favor of more specific github issues in the future now that we have some stuff in the skills section. What do you think? I think also its solved bc we have an agents file.

### 2026-07-13T20:57:02Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7421#issuecomment-4962613349)

agree.

- 2026-07-13T20:57:02Z · @kannon92 closed this (completed)
