---
kind: issue
number: 728
title: "Prevent merge commits"
url: "https://github.com/kubernetes-sigs/kueue/issues/728"
state: closed
state_reason: not_planned
author: alculquicondor
author_association: MEMBER
created: 2023-04-26T19:58:29Z
updated: 2024-03-19T08:47:05Z
closed: 2024-03-19T08:47:03Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "trasc"]
mentioned: ["arangogutierrez"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #728: Prevent merge commits

## Description

**What would you like to be cleaned**:

#689 originally had a merge commit, but nothing was holding it from merging. Let's prevent that. Not sure where this is configured.

**Why is this needed**:

To match the git management of kubernetes/kubernetes

## Timeline

- 2023-04-26T19:58:29Z · @alculquicondor labels: added `kind/cleanup`

### 2023-04-27T08:50:47Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/728#issuecomment-1525163976)

Strictly on github there should be in "Setting->General->Pull Requests->Allow merge commits "  but I have no idea how `tide` is making use of its labels.

### 2023-04-27T16:04:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/728#issuecomment-1525959300)

Thanks.
I changed the setting. Let's see if that's it in future PRs.

/close
for now

- 2023-04-27T16:04:47Z · @k8s-ci-robot closed this (completed)
- 2023-04-27T16:04:48Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/728#issuecomment-1525959505)

### 2023-04-27T17:04:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/728#issuecomment-1526042944)

/reopen

That didn't work 
![image](https://user-images.githubusercontent.com/1299064/234936795-e5762f19-124a-4a99-92d9-1536969e826e.png)

#714

- 2023-04-27T17:04:26Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/728#issuecomment-1526043027)
- 2023-04-27T17:04:26Z · @k8s-ci-robot reopened this

### 2023-04-27T17:06:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/728#issuecomment-1526045762)

maybe @ArangoGutierrez knows the trick

- 2024-01-19T07:00:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/728#issuecomment-1899870360)
- 2024-01-19T07:00:05Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-02-18T07:59:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/728#issuecomment-1950995492)
- 2024-02-18T07:59:14Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-03-19T08:46:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/728#issuecomment-2006346077)
- 2024-03-19T08:47:03Z · @k8s-ci-robot closed this (not_planned)
- 2024-03-19T08:47:04Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/728#issuecomment-2006346424)
- 2026-01-12T08:12:32Z · @mimowo referenced in PR [#8516](https://github.com/kubernetes-sigs/kueue/pull/8516)
