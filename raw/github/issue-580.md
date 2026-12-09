---
kind: issue
number: 580
title: "Leader election is not supported"
url: "https://github.com/kubernetes-sigs/kueue/issues/580"
state: closed
state_reason: completed
author: fjding
author_association: CONTRIBUTOR
created: 2023-02-17T06:18:16Z
updated: 2023-03-03T13:40:59Z
closed: 2023-03-03T13:40:59Z
labels: ["kind/bug"]
milestone: null
assignees: ["fjding"]
participants: ["alculquicondor", "fjding"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [596]
reactions: 0
comments: 12
---

# Issue #580: Leader election is not supported

## Description

**What happened**:
![image](https://user-images.githubusercontent.com/21192363/219564224-8c1f9672-fcea-4fb9-9263-24ae8b502855.png)
I find the workload-scheduler start before leader election operation, it means only support deploy one instance?

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:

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

- 2023-02-17T06:18:16Z · @fjding labels: added `kind/bug`

### 2023-02-17T13:37:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1434661847)

That's a good point, we should only start the scheduler once the leader was chosen.

I think the best way to implement  this is to make the scheduler controller an instance of `ctrl.Runnable` and add it to the manager through `mgr.Add()`, instead of starting a go routine explicitly.

And we should probably add an E2E test with leader election.

Do you mind taking any of these tasks?

### 2023-02-17T13:51:43Z · @fjding commented · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1434680256)

OK, I am very happy to participate in this project and do some tasks, please assign it to me.

### 2023-02-17T14:14:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1434708666)

Just type `/assign` in a comment

### 2023-02-17T14:17:20Z · @fjding commented · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1434711846)

/assign

- 2023-02-17T14:17:21Z · @k8s-ci-robot assigned @fjding

### 2023-02-21T12:30:10Z · @fjding commented · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1438400500)

Hi，I have tried changing the scheduler to support 2 instance(the master and slave).  but it caused a lot of problems，such as when a job is created,  the workload will be created by two instances at the same time in  job-controller，and the  secondary  webhook server cannot be started, etc.
so I think if we want to make kueue support 2 instance, systematic design is required, but this may not be the most important at this stage。

### 2023-02-21T16:37:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1438782559)

Did you enable leader election through the component config? https://kueue.sigs.k8s.io/docs/installation/#install-a-custom-configured-released-version
IIUC, this should prevent two controllers that run through the manager to process objects.

Please make sure to use inclusive language when communicating in a CNCF project https://inclusivenaming.org/word-lists/tier-1/_master-slave/

### 2023-02-22T03:06:05Z · @fjding commented · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1439374597)

> Did you enable leader election through the component config? https://kueue.sigs.k8s.io/docs/installation/#install-a-custom-configured-released-version IIUC, this should prevent two controllers that run through the manager to process objects.
> 
> Please make sure to use inclusive language when communicating in a CNCF project https://inclusivenaming.org/word-lists/tier-1/_master-slave/
I'm very sorry for my poor wording, I'll refer to the installation docs to support the Primary and Secondary instance

### 2023-02-22T07:56:53Z · @fjding commented · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1439575194)

Hi, There is a difficult problem for which I don't have a good solution. When starting two instances, the webhook service thinks that both pods are ready and will distribute request traffic. but the secondary instance webhook server will not start in kueue-controller-manager, when  creating a clusterqueue, if the request traffic is forwarded to the secondary instance, the creation will fail

### 2023-02-22T13:40:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1440035264)

That's interesting. The service wouldn't direct traffic to a Pod unless the readiness check passes. This is defined here: https://github.com/kubernetes-sigs/kueue/blob/5bc814176b292e3f1a98175062a224e6a54ff0a4/config/components/manager/manager.yaml#L45

Are you saying that the manager doesn't start the webhooks when not leader, but reports as ready? I think the correct solution should be to start the webhooks regardless of leader status, as they are stateless.

- 2023-02-22T13:41:24Z · @alculquicondor changed the title from "Does kueue only support deploying one instance?"
- 2023-02-27T05:32:27Z · @fjding referenced in PR [#596](https://github.com/kubernetes-sigs/kueue/pull/596)

### 2023-02-27T07:48:08Z · @fjding commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1445852870)

> That's interesting. The service wouldn't direct traffic to a Pod unless the readiness check passes. This is defined here:
> 
> https://github.com/kubernetes-sigs/kueue/blob/5bc814176b292e3f1a98175062a224e6a54ff0a4/config/components/manager/manager.yaml#L45
> 
> Are you saying that the manager doesn't start the webhooks when not leader, but reports as ready? I think the correct solution should be to start the webhooks regardless of leader status, as they are stateless.

I have this problem in the release-0.2 branch test, but I found that the latest main branch, cert-controller has been upgraded from 0.3 to 0.6, and the webhook server can be started in two instance

### 2023-02-27T13:34:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1446334677)

In that case, we should just make sure only one kueue scheduler runs, right?

### 2023-02-28T02:28:53Z · @fjding commented · [link](https://github.com/kubernetes-sigs/kueue/issues/580#issuecomment-1447473134)

> In that case, we should just make sure only one kueue scheduler runs, right?

Yes

- 2023-03-03T13:41:00Z · @k8s-ci-robot closed this (completed)
