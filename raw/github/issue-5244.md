---
kind: issue
number: 5244
title: "A down kueue deployment will block all jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/5244"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-05-14T00:14:07Z
updated: 2025-05-15T15:46:32Z
closed: 2025-05-15T15:46:30Z
labels: ["kind/support"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #5244: A down kueue deployment will block all jobs

## Description

**What happened**:

If kueue deployment is unavailable or down for some reason, Kueue will block all jobs.

Even if Job does not have a queue label, a down kueue deployment will block the submission of batch jobs.

```bash
k create -f sample-no-label.yaml 
Error from server (InternalError): error when creating "jobs/sample-no-label.yaml": Internal error occurred: failed calling webhook "mjob.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-batch-v1-job?timeout=10s": dial tcp 10.96.58.56:443: connect: connection refused

```

**What you expected to happen**:

Jobs without queueName specified should still be submitted if Kueue is down.

**How to reproduce it (as minimally and precisely as possible)**:

a. deploy kueue normally.
b. create localqueue/cq/rf.
c. scale kueue deployment to 0 (kubectl scale --current-replicas 1 --replicas 0 -n kueue-system kueue-controller-manager
d. create the file below.
```sample-no-label.yaml
apiVersion: batch/v1
kind: Job
metadata:
  generateName: no-label-job-
  namespace: default
spec:
  parallelism: 3
  completions: 3
  template:
    spec:
      containers:
      - name: dummy-job
        image: registry.k8s.io/e2e-test-images/agnhost:2.53
        args: ["entrypoint-tester", "hello", "world"]
        resources:
          requests:
            cpu: 1
            memory: "200Mi"
      restartPolicy: Never

```
**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-05-14T00:14:09Z · @kannon92 labels: added `kind/bug`

### 2025-05-14T05:17:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5244#issuecomment-2878704405)

This is not a bug. The behavior comes from the admission controller specifications. The only mitigation way is leveraging leader election mechanism by `replica: 2`. 

To mitigate this problem as much as possible, we minimize the lease switching duration by `LeaderElectionReleaseOnCancel`.

https://github.com/kubernetes-sigs/kueue/blob/4cafd5fbad492983c9e3b8fde2dea2823712d44f/pkg/config/config.go#L131-L135

/remove-kind bug
/kind support

- 2025-05-14T05:17:03Z · @k8s-ci-robot labels: added `kind/support`; removed `kind/bug`

### 2025-05-14T15:08:13Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5244#issuecomment-2880603033)

The main concern is that if a job is not managed by Kueue (no queue-label and no ManagedJobWithoutQueueName) a down kueue deployment will still block the submission of non kueue jobs.

That does seem like a bug to me.

### 2025-05-14T15:13:26Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5244#issuecomment-2880620499)

In that case, you can specify the objectSelector (or namespaceSelector) in webhook configurations. However, it will relax the quata management since it provides the way to skip suspending / quota checking restriction.

### 2025-05-14T15:16:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5244#issuecomment-2880631644)

or you could configure in the webhook failurePolicy: Ingore. However, the downside is that jobs using kueue would bypass kueue and start to run.

### 2025-05-14T15:21:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5244#issuecomment-2880646397)

> or you could configure in the webhook failurePolicy: Ingore. However, the downside is that jobs using kueue would bypass kueue and start to run.

Yeah, failurePolicy could be potential solution. However it is very aggressive and dangerous, IMO. When webhook call request will fail based on non deployment down reason, they can bypass our every system checkings.

### 2025-05-14T15:33:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5244#issuecomment-2880687077)

yes, this is why our recommendation to users is to use HA mode as mentioned before. I don't know what else we could do. I would welcome a contribution to add a subpage to [Productization page](https://kueue.sigs.k8s.io/docs/tasks/manage/productization/), such as "Best practices" and mention this aspect of configuring Kueue.

### 2025-05-14T17:34:55Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5244#issuecomment-2881023193)

> yes, this is why our recommendation to users is to use HA mode as mentioned before.

Should that be our default deployment for kustomize/helm?

- 2025-05-14T17:35:59Z · @kannon92 referenced in issue [#5250](https://github.com/kubernetes-sigs/kueue/issues/5250)

### 2025-05-15T15:46:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5244#issuecomment-2884302769)

Let's consider the discussion in a new issue: #5250 
/close

- 2025-05-15T15:46:30Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5244#issuecomment-2884303036)
- 2025-05-15T15:46:30Z · @k8s-ci-robot closed this (completed)
- 2025-05-15T16:25:38Z · @kannon92 referenced in issue [#5260](https://github.com/kubernetes-sigs/kueue/issues/5260)
- 2026-11-27T21:12:24Z · @Anvil-Late referenced in PR [#19898](https://github.com/kubernetes-sigs/kueue/pull/19898)
- 2026-12-18T16:32:37Z · @Anvil-Late referenced in PR [#21432](https://github.com/kubernetes-sigs/kueue/pull/21432)
