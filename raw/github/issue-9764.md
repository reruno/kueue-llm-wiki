---
kind: issue
number: 9764
title: "Systematic approaches for faster debugging and categorization of flakes"
url: "https://github.com/kubernetes-sigs/kueue/issues/9764"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-09T16:06:04Z
updated: 2026-06-22T05:53:37Z
closed: 2026-06-22T05:53:37Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["gabesaba", "mbobrovskyi", "pbundyra", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 3
---

# Issue #9764: Systematic approaches for faster debugging and categorization of flakes

## Description

**What would you like to be added**:

Some approaches worth exploging:
- record historical cases and analyze them, see https://github.com/Sebastianhayashi/kueue-ci-reliability-retro mentioned in https://github.com/kubernetes-sigs/kueue/pull/9570#issuecomment-4018766624
- agent skill for fetching and analyzing failure logs I was recently playing with: https://github.com/mimowo/kueue/blob/agent-skill/agents/stills/flake-debugger/SKILL.md

**Why is this needed**:

Flakes take us signifficant amount of time to debug / diagonoze and fix. Some automation or even collection of data points will be useful to share the knowledge.

## Timeline

- 2026-03-09T16:06:05Z · @mimowo labels: added `kind/feature`

### 2026-03-09T16:06:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9764#issuecomment-4024885443)

cc @mbobrovskyi @sohankunkerkar @PBundyra @tenzen-y @gabesaba

- 2026-03-09T16:06:56Z · @mimowo referenced in PR [#9570](https://github.com/kubernetes-sigs/kueue/pull/9570)
- 2026-06-07T16:06:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9764#issuecomment-4643200920)
- 2026-06-07T16:06:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-06-22T05:53:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9764#issuecomment-4765313013)

/close
As we already have the debugger skill: https://github.com/kubernetes-sigs/kueue/tree/main/cmd/experimental/skills/kueue-flake-debugger

- 2026-06-22T05:53:37Z · @mimowo closed this (completed)
