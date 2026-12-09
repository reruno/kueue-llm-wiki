---
kind: issue
number: 9457
title: "Unexpected role tracker role in logs"
url: "https://github.com/kubernetes-sigs/kueue/issues/9457"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-02-24T15:01:15Z
updated: 2026-02-24T15:27:39Z
closed: 2026-02-24T15:20:31Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo", "tenzen-y"]
mentioned: ["irvingmg", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9433]
reactions: 0
comments: 9
---

# Issue #9457: Unexpected role tracker role in logs

## Description

**What happened**:
Even though the leader selection is enabled and the number of replicas are more than 1, the kueue-controller-manager logs "replica-role" indicates "leader", "follower", and "standalone.

**What you expected to happen**:
The "standalone" role is not recorded. All kueue-controller-manager logs have `"replica-role": "leader"` or `"replica-role": "follower"`.

**How to reproduce it (as minimally and precisely as possible)**:
In my cluster, I have 3 replicas of kueue-controller-manager and leader election is enabled by the following Kueue Configuration:

```yaml
apiVersion: v1
data:
  controller_manager_config.yaml: |
    apiVersion: config.kueue.x-k8s.io/v1beta2
    kind: Configuration
    ...
    leaderElection:
      leaderElect: true
```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): v1.34.2
- Kueue version (use `git describe --tags --dirty --always`): v0.16.1
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2026-02-24T15:01:17Z · @tenzen-y labels: added `kind/bug`

### 2026-02-24T15:02:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9457#issuecomment-3952679697)

@IrvingMg IIUC, the standalone replica is recorded only when the number of kueue-controller-manager is 1 or leader election is disabled. Is this intended role tracker behavior? Am I missing anything?

### 2026-02-24T15:05:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9457#issuecomment-3952711025)

Can you share @tenzen-y which controller records specifically as "standalone"? Maybe we just have a bug in the controller

### 2026-02-24T15:08:16Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9457#issuecomment-3952743114)

Yeah, it sounds like a controller is missing the roleTracker. A similar issue was fixed here: https://github.com/kubernetes-sigs/kueue/pull/9433 for `NonTasUsageReconciler`.

### 2026-02-24T15:14:35Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9457#issuecomment-3952812964)

> Can you share [@tenzen-y](https://github.com/tenzen-y) which controller records specifically as "standalone"? Maybe we just have a bug in the controller

As my analysis with level 8 log, the only `tas-non-tas-usage-controller` recorded `standalone` replica.

> Yeah, it sounds like a controller is missing the roleTracker. A similar issue was fixed here: https://github.com/kubernetes-sigs/kueue/pull/9433 for NonTasUsageReconciler.

Oh, what a time. I didn't find the PR. I believe that this issue is resolved by https://github.com/kubernetes-sigs/kueue/pull/9433.

### 2026-02-24T15:16:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9457#issuecomment-3952833445)

@IrvingMg Could you tie this issue to your PR `Fixes` section, then close this issue?

```
Which issue(s) this PR fixes:
Fixes #9457
```

- 2026-02-24T15:19:28Z · @IrvingMg referenced in PR [#9433](https://github.com/kubernetes-sigs/kueue/pull/9433)

### 2026-02-24T15:20:24Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9457#issuecomment-3952879252)

> [@IrvingMg](https://github.com/IrvingMg) Could you tie this issue to your PR `Fixes` section, then close this issue?

Done :) 

/close

- 2026-02-24T15:20:31Z · @k8s-ci-robot closed this (completed)
- 2026-02-24T15:20:32Z · @k8s-ci-robot (bot): @IrvingMg: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9457#issuecomment-3952880570)

### 2026-02-24T15:27:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9457#issuecomment-3952926419)

> > [@IrvingMg](https://github.com/IrvingMg) Could you tie this issue to your PR `Fixes` section, then close this issue?
> 
> Done :)
> 
> /close

Awesome, thank you!

### 2026-02-24T15:27:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9457#issuecomment-3952928642)

/assign @IrvingMg

- 2026-02-24T15:27:39Z · @k8s-ci-robot assigned @IrvingMg
