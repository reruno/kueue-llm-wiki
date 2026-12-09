---
kind: issue
number: 9986
title: "Deleted/restarted pod for autoscaling RayJob stuck in scheduling gated status"
url: "https://github.com/kubernetes-sigs/kueue/issues/9986"
state: closed
state_reason: completed
author: hiboyang
author_association: MEMBER
created: 2026-03-18T16:37:45Z
updated: 2026-04-10T11:32:53Z
closed: 2026-04-10T11:32:52Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["hiboyang", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #9986: Deleted/restarted pod for autoscaling RayJob stuck in scheduling gated status

## Description

**What happened**:

During a RayJob with [autoscaling enabled](https://docs.ray.io/en/latest/cluster/kubernetes/user-guides/configuring-autoscaling.html) running time, if kill a worker pod, a new pod will be started but stuck in scheduling gate status. The new pod does not change to running state.

**What you expected to happen**:

After the new pod starts, Kueue should ungate it and switch it to running state.

**How to reproduce it (as minimally and precisely as possible)**:

1. Start a RayJob with autoscaling
2. Trigger autoscaling (e.g. scaling-up)
3. Delete a worker pod using kubectl delete
4. Watch the new worker pod created with scheduling gated
5. Keep watching the new worker pod, will see it stuck in scheduling gated, not change to running

**Anything else we need to know?**:

RayService seems have similar issue

**Environment**:
- Kubernetes version (use `kubectl version`): any
- Kueue version (use `git describe --tags --dirty --always`): 0.15, probably also in 0.16 and latest
- Cloud provider or hardware configuration: any
- OS (e.g: `cat /etc/os-release`): any
- Kernel (e.g. `uname -a`): any
- Install tools: KubeRay
- Others:

## Timeline

- 2026-03-18T16:37:46Z · @hiboyang labels: added `kind/bug`

### 2026-03-18T16:48:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9986#issuecomment-4084029126)

Looks like the same root cause as https://github.com/kubernetes-sigs/kueue/issues/9879, I think the proper fix is to refactor the ungating mechanism

- 2026-03-19T22:34:20Z · @hiboyang referenced in PR [#10035](https://github.com/kubernetes-sigs/kueue/pull/10035)

### 2026-04-10T11:32:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9986#issuecomment-4223456618)

I think this should be already addressed by https://github.com/kubernetes-sigs/kueue/issues/10258
/close
let's re-open if not

- 2026-04-10T11:32:52Z · @k8s-ci-robot closed this (completed)
- 2026-04-10T11:32:53Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9986#issuecomment-4223457112)
