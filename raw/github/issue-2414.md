---
kind: issue
number: 2414
title: "Add a watch for Ray and Training Operator CRDs"
url: "https://github.com/kubernetes-sigs/kueue/issues/2414"
state: closed
state_reason: completed
author: "ChristianZaccaria"
author_association: CONTRIBUTOR
created: 2024-06-14T15:04:26Z
updated: 2024-09-12T16:07:55Z
closed: 2024-09-12T16:07:53Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor", "ChristianZaccaria", "mimowo", "trasc"]
mentioned: ["alculquicondor", "mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2574]
reactions: 0
comments: 16
---

# Issue #2414: Add a watch for Ray and Training Operator CRDs

## Description

**What happened**:
When the Kueue component is installed before the Ray OR Training Operator, Kueue doesn't monitor RayCluster or PyTorchJob resources + any other [CRDs from the Training Operator.](https://github.com/kubeflow/training-operator/tree/master/manifests/base/crds)

When the user creates a RayCluster or PyTorchJob resources, Kueue doesn't control admission of those resources.

Logs:
>{"level":"info","ts":"2024-05-30T11:07:08.761740832Z","logger":"setup","caller":"jobframework/setup.go:69","msg":"No matching API in the server for job framework, skipped setup of controller and webhook","jobFrameworkName":"kubeflow.org/pytorchjob"}

**What you expected to happen**:
JobFramework Controller and Webhook should start/restart once required CRDs from Ray OR Training-Operator are available.

**How to reproduce it (as minimally and precisely as possible)**:
1. Deploy Kueue without the Ray or Training-Operator CRDs.
2. Check Kueue logs.

**Anything else we need to know?**:
Proposed Solution:
Add a watcher to controller and webhook, to start/restart in the event of availability of Ray OR Training-Operator CRDs.

I have a draft PR ready - still needs some work.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-06-14T15:04:26Z · @ChristianZaccaria labels: added `kind/bug`

### 2024-06-17T10:56:30Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2173077584)

Adding a watch just for this looks too much for me since having the CRDs installed before enabling an integration in the Kueue's config it's a reasonable expectation and even if it's not the case `rollout restart`-ing the Kueue's controller manager can easily solve the issue.

@alculquicondor WDYT?

### 2024-06-17T17:27:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2173952144)

I also think that it's a reasonable expectation that the administrator needs to restart Kueue.

But I'm willing to accept a PR if it doesn't add significant complexity. It's probably going to be similar to the watch we have for k8s version.

### 2024-06-19T09:39:41Z · @ChristianZaccaria commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2178226545)

@alculquicondor here is a draft PR we have on our fork: https://github.com/opendatahub-io/kueue/pull/33/files

Planning on changing it a bit to account for Training Operator OR Ray CRDs, then restart the JobFramework controller and webhook once CRDs are available. The approach in the PR separates concerns, providing a more readable and robust code. Please let me know if it looks good, and if should continue and make a PR. Thanks a lot for your help!

### 2024-06-19T17:36:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2179223612)

so overall you are adding a watch... Maybe it isn't too bad.

wdyt @trasc?

### 2024-06-20T07:19:50Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2179988090)

I guess it could work, but it should work for any CRD (maybe some kind of wrapper like https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/leader_aware_reconciler.go).

Given the limited use-case and available alternatives, the work might outweigh the added benefits, however we can try it.

(controller-runtime might a better place to implement this kind of feature)

### 2024-07-09T11:47:44Z · @ChristianZaccaria commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2217436213)

Hi folks, before making a PR to resolve this issue, we would like to get some feedback on which option would suit best. We have 3-4 proposals in place.

Here are the 3 proposals:
- https://github.com/ChristianZaccaria/kueue/pull/3 (Watcher using Dynamic Client - Restarting Kueue pod)
- https://github.com/ChristianZaccaria/kueue/pull/4 (RESTMapper - Restarting Kueue pod)
- https://github.com/ChristianZaccaria/kueue/pull/5 (RESTMapper - Starting controller/webhook of the respective framework on availability of the CRD - No restarts on Kueue pod)
- A 4th idea is to use the apiextension clientset which queries for CRDs directly. 

Preference may be on the RESTMapper as it's the [current way Kueue is verifying](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobframework/setup.go#L70) if the APIs exist. - Minimal changes.

Thank you! @alculquicondor @trasc

### 2024-07-10T06:28:20Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2219663278)

If it works as expected, for me I think the 3rd option is the cleanest. 

The problem with the first one is that in my opinion we cannot assume that the plural of a kind is the lexical plural of that kind in lowercase,

### 2024-07-10T08:20:53Z · @ChristianZaccaria commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2219860129)

@trasc the 3rd option is definitely the cleanest. I'll wait a few for @alculquicondor's opinion on this and will make a PR for further reviewing.

### 2024-07-10T14:14:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2220632130)

sgtm

- 2024-07-11T08:33:49Z · @ChristianZaccaria referenced in PR [#2574](https://github.com/kubernetes-sigs/kueue/pull/2574)
- 2024-07-24T09:16:05Z · @mimowo referenced in PR [#2685](https://github.com/kubernetes-sigs/kueue/pull/2685)

### 2024-07-24T13:15:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2247904181)

As part of fixing this issue please update the documentation to amend or revert: https://github.com/kubernetes-sigs/kueue/pull/2685.

- 2024-08-23T19:44:21Z · @k8s-ci-robot closed this (completed)

### 2024-09-04T16:37:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2329529782)

/reopen
To update the documentation accordingly, or cherry-pick https://github.com/kubernetes-sigs/kueue/pull/2574

- 2024-09-04T16:37:49Z · @k8s-ci-robot reopened this
- 2024-09-04T16:37:50Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2329529928)

### 2024-09-04T17:19:07Z · @ChristianZaccaria commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2329601760)

Hi @mimowo it looks like we'll be updating the documentation if this is considered as feature rather as a bug fix. Would like to have confirmation on this. Let me know if the consensus is to update the docs and I'll create a PR promptly. Thanks a lot!

https://github.com/kubernetes-sigs/kueue/pull/2685#issuecomment-2326102778

### 2024-09-04T17:26:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2329615941)

I would suggest to reconsider this decision, as the fix does not introduce any API changes, and from the end user perspective this is a bug - at least this is the impression I was getting when investigating some of the users' issues. 

I posted also under the PR https://github.com/kubernetes-sigs/kueue/pull/2574.

- 2024-09-05T13:00:48Z · @ChristianZaccaria referenced in PR [#2994](https://github.com/kubernetes-sigs/kueue/pull/2994)

### 2024-09-12T16:07:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2346702671)

/close
As the documentation update is already queued to merge. The remaining work is already ticketed.

- 2024-09-12T16:07:53Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2414#issuecomment-2346702871)
- 2024-09-12T16:07:53Z · @k8s-ci-robot closed this (completed)
