---
kind: issue
number: 3875
title: "Python example of how to delete/stop kueue jobs that are queues or in progress"
url: "https://github.com/kubernetes-sigs/kueue/issues/3875"
state: closed
state_reason: not_planned
author: joshwhieb
author_association: NONE
created: 2024-12-17T22:52:06Z
updated: 2025-08-02T23:44:38Z
closed: 2025-08-02T23:44:37Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: []
participants: ["joshwhieb"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #3875: Python example of how to delete/stop kueue jobs that are queues or in progress

## Description

In the kubernetes python examples there is submission of jobs but nothing on stopping/deleting jobs that are queued or in progress.  I can use the batchV1API instance in python and it works for jobs in progress but can't quite figure out how I stop jobs that are queued in kueue.  I believe the jobs are submitted to kueue as workloads but is there an API to delete workloads?

https://kueue.sigs.k8s.io/docs/tasks/run/python_jobs/

```
    namespace = 'default'
    group_id = 'f4336081-0079-4403-b9f4-55b4f4cda948'
    config = create_kubernetes_config(server, token, cert, key)
    batch_api_inst = kubernetes.client.BatchV1Api(kubernetes.client.ApiClient(configuration=config))
    ret = batch_api_inst.list_namespaced_job(
            namespace,
            label_selector=f"group_id={group_id}"
    )
    for j in ret.items:
         batch_api_inst.delete_namespaced_job(j.metadata.name, namespace)
```

EDIT:
Looking in the kueue workloads definitions I have to change the "active" field in the workloads so looks like I have to use a different API call to modify the workload fields.

https://kueue.sigs.k8s.io/docs/concepts/workload/

![image](https://github.com/user-attachments/assets/16ce1d9f-64db-4fa5-8a08-a8f4a519c389)

## Timeline

### 2025-03-05T22:50:06Z · @joshwhieb commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3875#issuecomment-2702256023)

Found that including propagation_policy='Foreground' in the job delete also deletes the workload so that seems to work as a decent solution for the time being.

```
batch_api_inst.delete_namespaced_job(j.metadata.name, namespace, propagation_policy='Foreground', grace_period_seconds=0)
```

- 2025-06-03T23:00:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3875#issuecomment-2937633892)
- 2025-06-03T23:00:05Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-07-03T23:33:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3875#issuecomment-3033942306)
- 2025-07-03T23:33:43Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-08-02T23:44:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3875#issuecomment-3146856796)
- 2025-08-02T23:44:37Z · @k8s-ci-robot closed this (not_planned)
- 2025-08-02T23:44:38Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3875#issuecomment-3146856829)
