---
kind: issue
number: 704
title: "[Flaky] ResourceFlavor controller when one clusterQueue references resourceFlavors Should delete the resourceFlavor when the corresponding clusterQueue no longer uses the resourceFlavor"
url: "https://github.com/kubernetes-sigs/kueue/issues/704"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-04-18T07:49:56Z
updated: 2023-06-13T19:18:01Z
closed: 2023-06-13T19:18:01Z
labels: ["kind/bug"]
milestone: null
assignees: ["mcariatm", "trasc"]
participants: ["alculquicondor", "mcariatm", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "mcariatm"]
issue_type: null
parent: null
sub_issues: []
closed_by: [748, 848]
reactions: 0
comments: 15
---

# Issue #704: [Flaky] ResourceFlavor controller when one clusterQueue references resourceFlavors Should delete the resourceFlavor when the corresponding clusterQueue no longer uses the resourceFlavor

## Description

**What happened**:

Flaky test:

```
ResourceFlavor controller when one clusterQueue references resourceFlavors Should delete the resourceFlavor when the corresponding clusterQueue no longer uses the resourceFlavor
```

```
{Timed out after 30.001s.
Expected success, but got an error:
    <*errors.StatusError | 0xc00062ca00>: 
    resourceflavors.kueue.x-k8s.io "flavor" not found
    {
        ErrStatus: {
            TypeMeta: {Kind: "", APIVersion: ""},
            ListMeta: {
                SelfLink: "",
                ResourceVersion: "",
                Continue: "",
                RemainingItemCount: nil,
            },
            Status: "Failure",
            Message: "resourceflavors.kueue.x-k8s.io \"flavor\" not found",
            Reason: "NotFound",
            Details: {
                Name: "flavor",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    } failed [FAILED] Timed out after 30.001s.
Expected success, but got an error:
    <*errors.StatusError | 0xc00062ca00>: 
    resourceflavors.kueue.x-k8s.io "flavor" not found
    {
        ErrStatus: {
            TypeMeta: {Kind: "", APIVersion: ""},
            ListMeta: {
                SelfLink: "",
                ResourceVersion: "",
                Continue: "",
                RemainingItemCount: nil,
            },
            Status: "Failure",
            Message: "resourceflavors.kueue.x-k8s.io \"flavor\" not found",
            Reason: "NotFound",
            Details: {
                Name: "flavor",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/core/resourceflavor_controller_test.go:85 @ 04/17/23 19:11:13.438
}
```

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/703/pull-kueue-test-integration-main/1648040056281108480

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

- 2023-04-18T07:49:56Z · @alculquicondor labels: added `kind/bug`
- 2023-04-18T07:50:21Z · @alculquicondor referenced in PR [#703](https://github.com/kubernetes-sigs/kueue/pull/703)

### 2023-04-18T07:58:20Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1512629382)

/assign

- 2023-04-18T07:58:21Z · @k8s-ci-robot assigned @mcariatm
- 2023-04-25T14:10:11Z · @alculquicondor referenced in issue [#697](https://github.com/kubernetes-sigs/kueue/issues/697)

### 2023-05-03T15:17:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1533230126)

We discussed this offline.
We only saw this fail once and we can't reproduce. It also doesn't show in the periodic testgrid https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-integration-main&width=20

/close

- 2023-05-03T15:17:07Z · @k8s-ci-robot closed this (completed)
- 2023-05-03T15:17:08Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1533230311)

### 2023-05-04T07:57:53Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1534251969)

/reopen
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/742/pull-kueue-test-integration-main/1654022279161450496

- 2023-05-04T07:57:56Z · @k8s-ci-robot (bot): @mcariatm: You can't reopen an issue/PR unless you authored it or you are a collaborator. · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1534252035)

### 2023-05-04T07:58:40Z · @mcariatm commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1534252928)

@alculquicondor please reopen this issue

### 2023-05-04T07:58:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1534253299)

/reopen

- 2023-05-04T07:59:02Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1534253388)
- 2023-05-04T07:59:02Z · @k8s-ci-robot reopened this

### 2023-05-04T12:22:15Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1534677783)

(Just for reference)
Seen in #742, which doesn't change any code

- 2023-05-08T09:09:45Z · @mcariatm referenced in PR [#748](https://github.com/kubernetes-sigs/kueue/pull/748)

### 2023-05-08T09:12:32Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1538032039)

Is not the same issue. I think the old one's gone. Now we received:
Message: "Operation cannot be fulfilled on clusterqueues.kueue.x-k8s.io \"foo\": the object has been modified; please apply your changes to the latest version and try again",
Code: 409

### 2023-05-08T09:20:55Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1538043594)

> Is not the same issue. I think the old one's gone. Now we received: Message: "Operation cannot be fulfilled on clusterqueues.kueue.x-k8s.io "foo": the object has been modified; please apply your changes to the latest version and try again", Code: 409

@mcariatm Can you share the full error log, like the description of this issue?

### 2023-05-08T09:28:51Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1538052975)

> > Is not the same issue. I think the old one's gone. Now we received: Message: "Operation cannot be fulfilled on clusterqueues.kueue.x-k8s.io "foo": the object has been modified; please apply your changes to the latest version and try again", Code: 409
> 
> @mcariatm Can you share the full error log, like the description of this issue?

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/742/pull-kueue-test-integration-main/1654022279161450496

I fixed it here :
https://github.com/kubernetes-sigs/kueue/pull/748

- 2023-05-08T14:41:43Z · @k8s-ci-robot closed this (completed)

### 2023-06-13T11:24:32Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1589107632)

/reopen

- 2023-06-13T11:24:36Z · @k8s-ci-robot (bot): @trasc: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1589107722)
- 2023-06-13T11:24:36Z · @k8s-ci-robot reopened this

### 2023-06-13T11:24:41Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/704#issuecomment-1589107823)

/assign

- 2023-06-13T11:24:43Z · @k8s-ci-robot assigned @trasc
- 2023-06-13T11:25:02Z · @trasc referenced in PR [#848](https://github.com/kubernetes-sigs/kueue/pull/848)
- 2023-06-13T19:18:01Z · @k8s-ci-robot closed this (completed)
