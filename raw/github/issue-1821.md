---
kind: issue
number: 1821
title: "RequeueState isn't always reset"
url: "https://github.com/kubernetes-sigs/kueue/issues/1821"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-03-11T19:33:25Z
updated: 2024-03-14T16:43:56Z
closed: 2024-03-14T16:43:56Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "tenzen-y"]
mentioned: ["alculquicondor", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1838]
reactions: 0
comments: 6
---

# Issue #1821: RequeueState isn't always reset

## Description

**What happened**:

If you introduce `g.Expect(workload.Status.RequeueState).NotTo(gomega.BeNil())` right after this line:

https://github.com/kubernetes-sigs/kueue/blob/0c5740d977f8fa73ac0c04d3007a0bf167784b9e/test/integration/webhook/workload_test.go#L109

You will see that the object already lost the RequeueState.
This is because the workload reconciler sometimes sees the old object and produces an SSA update that still has the original object with no requeueState.

I think the webhook defaulter only applies on Create and not on Update.

We should probably reset the requeueState in the reconciler itself, but I'm not sure at which point. Unless the webhook can be configured to be called during Update?

**What you expected to happen**:

RequeueState to be reset

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

I discovered this in https://github.com/kubernetes-sigs/kueue/pull/1820, when I tried to make the reconciler only do updates when the Admission condition changes.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-03-11T19:33:25Z · @alculquicondor labels: added `kind/bug`

### 2024-03-11T19:33:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1821#issuecomment-1989277784)

/assign @tenzen-y

- 2024-03-11T19:33:35Z · @k8s-ci-robot assigned @tenzen-y

### 2024-03-11T19:38:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1821#issuecomment-1989287615)

> Unless the webhook can be configured to be called during Update?

@alculquicondor We have already configure like this: https://github.com/kubernetes-sigs/kueue/blob/0c5740d977f8fa73ac0c04d3007a0bf167784b9e/config/components/webhook/manifests.yaml#L254-L274

### 2024-03-11T19:39:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1821#issuecomment-1989288398)

So, maybe it seems not to work 🧐

### 2024-03-13T15:54:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1821#issuecomment-1994761605)

It looks like the defaulting does work during Updates. However, webhooks cannot modify status on spec updates, or vice-versa.

So in the test API call that updates the Active field, the status.requeueState doesn't change.

But the next reconcile runs into this Status Update call:

https://github.com/kubernetes-sigs/kueue/blob/74d17e38e76c2d8b47dbea74364aecc5529f3a78/pkg/controller/core/workload_controller.go#L217

And at that point the webhook clears the requeueState.

So I think the correct action is to let the reconciler do the change, but on its dedicated API call.

### 2024-03-13T16:10:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1821#issuecomment-1994820624)

> It looks like the defaulting does work during Updates. However, webhooks cannot modify status on spec updates, or vice-versa.

I agree with this. Adding a test would be better.
Maybe, we can have a webhook test without launching controllers, but I'm not sure if that test is worth it.

### 2024-03-13T16:12:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1821#issuecomment-1994829345)

> So I think the correct action is to let the reconciler do the change, but on its dedicated API call.

That sounds reasonable. Let me try it.
Thanks for sharing the results of the investigations.

- 2024-03-13T23:20:07Z · @tenzen-y referenced in PR [#1838](https://github.com/kubernetes-sigs/kueue/pull/1838)
- 2024-03-14T16:43:56Z · @k8s-ci-robot closed this (completed)
