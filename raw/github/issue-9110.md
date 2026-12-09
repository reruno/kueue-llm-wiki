---
kind: issue
number: 9110
title: "Provide example config map for RayJob autoscaling"
url: "https://github.com/kubernetes-sigs/kueue/issues/9110"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-11T09:30:18Z
updated: 2026-02-23T09:15:49Z
closed: 2026-02-23T09:15:49Z
labels: ["kind/documentation"]
milestone: null
assignees: ["nerdeveloper"]
participants: ["mimowo", "nerdeveloper"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9410]
reactions: 0
comments: 1
---

# Issue #9110: Provide example config map for RayJob autoscaling

## Description

**What would you like to be documented or improved**:

I would like to provide an example configMap. Maybe as the one use for e2e tests:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: ray-job-autoscaling-code-sample
data:
  sample_code.py: |
    import ray
    import os

    ray.init()

    @ray.remote
    def my_task(x, s):
        import time
        time.sleep(s)
        return x * x

    # run tasks in sequence to avoid triggering autoscaling in the beginning
    print([ray.get(my_task.remote(i, 1)) for i in range(4)])

    # run tasks in parallel to trigger autoscaling (scaling up)
    print(ray.get([my_task.remote(i, 4) for i in range(16)]))

    # run tasks in sequence to trigger scaling down
    print([ray.get(my_task.remote(i, 1)) for i in range(32)])

```
https://kueue.sigs.k8s.io/docs/tasks/run/rayjobs/#example-rayjob-with-autoscaling
**Location** (URL, file path, or section if applicable):

## Timeline

- 2026-02-11T09:30:20Z · @mimowo labels: added `kind/documentation`

### 2026-02-16T03:36:14Z · @nerdeveloper commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9110#issuecomment-3906265141)

/assign

- 2026-02-16T03:36:16Z · @k8s-ci-robot assigned @nerdeveloper
- 2026-02-22T21:18:45Z · @nerdeveloper referenced in PR [#9410](https://github.com/kubernetes-sigs/kueue/pull/9410)
- 2026-02-23T09:15:49Z · @k8s-ci-robot closed this (completed)
