---
kind: issue
number: 1593
title: "Flaky E2E test for Pod replacement"
url: "https://github.com/kubernetes-sigs/kueue/issues/1593"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-01-16T21:32:35Z
updated: 2024-01-23T17:29:05Z
closed: 2024-01-23T17:29:05Z
labels: ["kind/bug"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor", "B1F030", "tenzen-y"]
mentioned: ["b1f030", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1609, 1623]
reactions: 0
comments: 9
---

# Issue #1593: Flaky E2E test for Pod replacement

## Description

**What happened**:

Sometimes the Workload is never declared as Finished.

```
End To End Suite: kindest/node:v1.29.0: [It] Pod groups when Single CQ Failed Pod can be replaced in group expand_less	50s
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:300 with:
it's finished failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:300 with:
it's finished
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:224 @ 01/16/24 20:19:48.709
}
```

Looking at the kube-scheduler logs, the Pod called `excess` got scheduled, which shouldn't have happened. This either means that some other Pod failed or was identified as an excess by Kueue.

**What you expected to happen**:

The workload to finish successfully

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1592/pull-kueue-test-e2e-main-1-29/1747351345448357888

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

- 2024-01-16T21:32:35Z · @alculquicondor labels: added `kind/bug`
- 2024-01-16T21:32:53Z · @alculquicondor referenced in PR [#1592](https://github.com/kubernetes-sigs/kueue/pull/1592)

### 2024-01-16T21:33:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1593#issuecomment-1894549518)

/assign

- 2024-01-16T21:33:02Z · @k8s-ci-robot assigned @alculquicondor
- 2024-01-16T21:34:13Z · @alculquicondor referenced in PR [#1594](https://github.com/kubernetes-sigs/kueue/pull/1594)

### 2024-01-17T05:53:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1593#issuecomment-1894985758)

This occurred here, again: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1542/pull-kueue-test-e2e-main-1-28/1747378071394062336

- 2024-01-17T05:53:55Z · @tenzen-y referenced in PR [#1542](https://github.com/kubernetes-sigs/kueue/pull/1542)

### 2024-01-17T11:00:00Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1593#issuecomment-1895575380)

There are some similar flaky tests: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1385/pull-kueue-test-e2e-main-1-29/1747566443098017792

### 2024-01-17T18:44:42Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1593#issuecomment-1896431945)

That last one doesn't seem related. It looks like there was a failure to delete a ResourceFlavor during cleanup.

Please file a separate bug if you can confirm that this is not related to your PR.

As for @tenzen-y's report, it didn't include log level 3 yet :(

I'll keep trying to repro.

- 2024-01-17T18:45:40Z · @alculquicondor referenced in PR [#1604](https://github.com/kubernetes-sigs/kueue/pull/1604)

### 2024-01-17T19:25:17Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1593#issuecomment-1896497356)

> That last one doesn't seem related. It looks like there was a failure to delete a ResourceFlavor during cleanup.
> 
> Please file a separate bug if you can confirm that this is not related to your PR.
> 
> As for @tenzen-y's report, it didn't include log level 3 yet :(
> 
> I'll keep trying to repro.

@B1F030

- 2024-01-18T19:24:18Z · @alculquicondor referenced in PR [#1609](https://github.com/kubernetes-sigs/kueue/pull/1609)
- 2024-01-18T22:53:23Z · @k8s-ci-robot closed this (completed)

### 2024-01-18T22:54:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1593#issuecomment-1899347762)

/reopen

- 2024-01-18T22:54:17Z · @k8s-ci-robot reopened this
- 2024-01-18T22:54:18Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1593#issuecomment-1899347835)

### 2024-01-19T03:36:21Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1593#issuecomment-1899640159)

> > That last one doesn't seem related. It looks like there was a failure to delete a ResourceFlavor during cleanup.
> > Please file a separate bug if you can confirm that this is not related to your PR.
> > As for @tenzen-y's report, it didn't include log level 3 yet :(
> > I'll keep trying to repro.
> 
> @B1F030

Sorry, I'm not sure if this is related to my PR.
But that didn't happen again ever since the e2e test fixed, so I think [that](https://github.com/kubernetes-sigs/kueue/issues/1593#issuecomment-1895575380) is fixed too.
If I meet a flaky test again, I will open another issue.

### 2024-01-19T06:39:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1593#issuecomment-1899850698)

> > > That last one doesn't seem related. It looks like there was a failure to delete a ResourceFlavor during cleanup.
> > > Please file a separate bug if you can confirm that this is not related to your PR.
> > > As for @tenzen-y's report, it didn't include log level 3 yet :(
> > > I'll keep trying to repro.
> > 
> > 
> > @B1F030
> 
> But that didn't happen again ever since the e2e test fixed

This E2E issue isn't resolved, yet.

- 2024-01-19T19:15:05Z · @alculquicondor referenced in PR [#1623](https://github.com/kubernetes-sigs/kueue/pull/1623)
- 2024-01-23T17:29:05Z · @k8s-ci-robot closed this (completed)
- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
