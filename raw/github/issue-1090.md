---
kind: issue
number: 1090
title: "[Flaky] Creating a Job In a Twostepadmission Queue [It] Should unsuspend a job only after all checks are cleared"
url: "https://github.com/kubernetes-sigs/kueue/issues/1090"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-08-30T19:17:33Z
updated: 2023-09-26T14:41:25Z
closed: 2023-09-26T14:41:25Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["achernevskii", "alculquicondor", "tenzen-y", "trasc"]
mentioned: ["achernevskii", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1127]
reactions: 0
comments: 11
---

# Issue #1090: [Flaky] Creating a Job In a Twostepadmission Queue [It] Should unsuspend a job only after all checks are cleared

## Description

**What happened**:

```
Kueue when Creating a Job In a Twostepadmission Queue [It] Should unsuspend a job only after all checks are cleared
/home/prow/go/src/sigs.k8s.io/kueue/test/e2e/e2e_test.go:215
  [FAILED] Timed out after 30.001s.
  Expected
      <[]interface {} | len:2, cap:2>: [
          <bool>true,
          <map[string]string | len:0>nil,
      ]
  to equal
      <[]interface {} | len:2, cap:2>: [
          <bool>false,
          <map[string]string | len:1>{
              "instance-type": "on-demand",
          },
      ]
  In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/e2e_test.go:270 @ 08/30/23 19:13:45.757
```

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1031/pull-kueue-test-e2e-main-1-24/1696962388068143104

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

- 2023-08-30T19:17:33Z · @alculquicondor labels: added `kind/bug`

### 2023-09-04T17:12:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1090#issuecomment-1705550166)

Same here: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1094/pull-kueue-test-e2e-main-1-24/1698634053189636096

- 2023-09-04T17:12:47Z · @tenzen-y referenced in PR [#1094](https://github.com/kubernetes-sigs/kueue/pull/1094)
- 2023-09-04T17:15:03Z · @tenzen-y referenced in PR [#1096](https://github.com/kubernetes-sigs/kueue/pull/1096)

### 2023-09-04T17:15:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1090#issuecomment-1705553980)

Same: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1096/pull-kueue-test-e2e-main-1-24/1698634117425401856

### 2023-09-05T13:12:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1090#issuecomment-1706595328)

@achernevskii could you take a look?

### 2023-09-06T18:45:31Z · @achernevskii commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1090#issuecomment-1708909792)

/assign

- 2023-09-06T18:45:32Z · @k8s-ci-robot assigned @achernevskii
- 2023-09-08T14:25:47Z · @alculquicondor referenced in PR [#810](https://github.com/kubernetes-sigs/kueue/pull/810)
- 2023-09-08T17:08:51Z · @alculquicondor referenced in PR [#1072](https://github.com/kubernetes-sigs/kueue/pull/1072)
- 2023-09-13T10:46:31Z · @tenzen-y referenced in PR [#1114](https://github.com/kubernetes-sigs/kueue/pull/1114)

### 2023-09-13T15:45:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1090#issuecomment-1717886523)

/unassign @achernevskii 
/assign @trasc 

This is flakying a lot, can you PTAL Traian?

- 2023-09-13T15:45:09Z · @k8s-ci-robot unassigned @achernevskii
- 2023-09-13T15:45:10Z · @k8s-ci-robot assigned @trasc

### 2023-09-13T16:50:10Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1090#issuecomment-1717983161)

Sure

- 2023-09-18T05:37:23Z · @trasc referenced in PR [#1127](https://github.com/kubernetes-sigs/kueue/pull/1127)

### 2023-09-18T05:42:10Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1090#issuecomment-1722785120)

#1127 should fix this particular case , however the main problem looks to be the fact the the eviction is not longer working as expected.

### 2023-09-18T12:29:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1090#issuecomment-1723310423)

Can you elaborate?

### 2023-09-26T10:05:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1090#issuecomment-1735230153)

> however the main problem looks to be the fact the the eviction is not longer working as expected.

@trasc Could you clarify the non-expected behavior in the eviction?

### 2023-09-26T10:41:25Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1090#issuecomment-1735281406)

Even with the "false" admission, the flow wold have been , 

1. Admit(before first reconcile)
2. Evict (during the first reconcile when the ACs are added)
3. Readmit

However, at least in the configured timeout, the eviction is not ending and the readmission will not take place.   

If remember correctly, "Kueue when Creating a Job With Queueing Should readmit preempted job with workloadPriorityClass into a separate flavor" was flaky as well , but since we no longer test 1.24 and we no longer have access to the tests grid I'n not sure.

### 2023-09-26T14:19:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1090#issuecomment-1735642108)

> Even with the "false" admission, the flow wold have been ,
> 
> 1. Admit(before first reconcile)
> 2. Evict (during the first reconcile when the ACs are added)
> 3. Readmit
> 
> However, at least in the configured timeout, the eviction is not ending and the readmission will not take place.
> 
> If remember correctly, "Kueue when Creating a Job With Queueing Should readmit preempted job with workloadPriorityClass into a separate flavor" was flaky as well , but since we no longer test 1.24 and we no longer have access to the tests grid I'n not sure.

I see. Thanks for clarifying.

- 2023-09-26T14:41:25Z · @k8s-ci-robot closed this (completed)
- 2023-09-26T15:50:55Z · @trasc referenced in PR [#1165](https://github.com/kubernetes-sigs/kueue/pull/1165)
