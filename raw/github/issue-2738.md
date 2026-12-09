---
kind: issue
number: 2738
title: "[Flaky test] e2e tests occasionally fail when deleting kind cluster"
url: "https://github.com/kubernetes-sigs/kueue/issues/2738"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2024-08-01T09:23:11Z
updated: 2025-04-17T17:01:44Z
closed: 2025-04-17T17:01:43Z
labels: ["kind/bug", "kind/flake", "lifecycle/rotten"]
milestone: null
assignees: ["trasc"]
participants: ["aojea", "BenTheElder", "mbobrovskyi", "mimowo", "trasc"]
mentioned: ["aojea", "mbobrovskyi", "mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 19
---

# Issue #2738: [Flaky test] e2e tests occasionally fail when deleting kind cluster

## Description

**What happened**:

The period e2e test failed on deleting kind cluster: https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-multikueue-e2e-main/1818706058688860160.

This may happen when the entire test suite is green.

It looks like a rare flake (https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-multikueue-e2e-main): 
![image](https://github.com/user-attachments/assets/ac6390d4-4b2e-4b79-803e-1bf6e2c4cfe9)

**What you expected to happen**:

No random failures.

**How to reproduce it (as minimally and precisely as possible)**:

Repeat the build, it happened on periodic build.

**Anything else we need to know?**:

The logs from the failure:
```
Ginkgo ran 1 suite in 3m16.816345076s
Test Suite Passed
Switched to context "kind-kind-manager".
Exporting logs for cluster "kind-manager" to:
/logs/artifacts/run-test-multikueue-e2e-1.30.0
No resources found in default namespace.
Deleting cluster "kind-manager" ...
ERROR: failed to delete cluster "kind-manager": failed to delete nodes: command "docker rm -f -v kind-manager-control-plane" failed with error: exit status 1

Command Output: Error response from daemon: cannot remove container "/kind-manager-control-plane": could not kill: tried to kill container, but did not receive an exit event
make: *** [Makefile-test.mk:100: run-test-multikueue-e2e-1.30.0] Error 1
+ EXIT_VALUE=2
+ set +o xtrace
Cleaning up after docker in docker.
================================================================================
Waiting 30 seconds for pods stopped with terminationGracePeriod:30
Cleaning up after docker
ed68da3fb667
6beb571d417e
bf442dfcffc1
Waiting for docker to stop for 30 seconds
Stopping Docker: dockerProgram process in pidfile '/var/run/docker-ssd.pid', 1 process(es), refused to die.
```
It looks like we give 30s to teardown a kind cluster. I'm wondering if increasing the timeout to 45s could help.

## Timeline

- 2024-08-01T09:23:11Z · @mimowo labels: added `kind/bug`

### 2024-08-01T09:23:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2262571563)

/cc @mbobrovskyi @trasc

### 2024-08-01T09:23:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2262571822)

/kind flake

- 2024-08-01T09:23:40Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-08-01T09:29:40Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2262583754)

/assign

- 2024-08-01T09:29:42Z · @k8s-ci-robot assigned @trasc
- 2024-08-01T12:34:36Z · @trasc referenced in PR [#2745](https://github.com/kubernetes-sigs/kueue/pull/2745)

### 2024-08-01T12:40:21Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2262940984)

> It looks like we give 30s to teardown a kind cluster. I'm wondering if increasing the timeout to 45s could help.

That timeout is part of the test image and the failure at that point is already ignored.

The issue is indeed related to `kind delete` however since is very little we ca do about it and it has nothing to do with the e2e suites we should just ignore it as we do wit other cleanup steps.

### 2024-08-02T17:20:04Z · @BenTheElder commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2265830627)

This shouldn't be happening and as far as I know isn't in Kubernetes's e2e tests.

In the future when you see issues like this please go ahead and reach out to the kind project.

cc @aojea 

I'm fairly occupied today but can probably dig into this by sometime Monday.

### 2024-08-02T17:23:57Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2265835996)

> This shouldn't be happening and as far as I know isn't in Kubernetes's e2e tests.

Right, I've never seen this in the code k8s, but this is the first time I see it in Kueue too, so maybe this is some very rare one-off.

### 2024-08-02T17:43:16Z · @aojea commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2265862570)

> refused to die.

😮‍💨 

https://storage.googleapis.com/kubernetes-jenkins/logs/periodic-kueue-test-multikueue-e2e-main/1818706058688860160/build-log.txt

> ERROR: failed to delete cluster "kind-manager": failed to delete nodes: command "docker rm -f -v kind-manager-control-plane" failed with error: exit status 1
> Command Output: Error response from daemon: cannot remove container "/kind-manager-control-plane": could not kill: tried to kill container, but did not receive an exit event

what are these e2e doing with the network @mimowo ?

```
[38;5;243m/home/prow/go/src/kubernetes-sigs/kueue/test/e2e/multikueue/e2e_test.go:463[0m
  [1mSTEP:[0m wait for check active [38;5;243m@ 07/31/24 18:01:33.731[0m
  [1mSTEP:[0m Disconnecting worker1 container from the kind network [38;5;243m@ 07/31/24 18:01:34.06[0m
  [1mSTEP:[0m Waiting for the cluster to become inactive [38;5;243m@ 07/31/24 18:01:34.54[0m
  [1mSTEP:[0m Reconnecting worker1 container to the kind network [38;5;243m@ 07/31/24 18:02:19.212[0m
  [1mSTEP:[0m Waiting for the cluster do become active [38;5;243m@ 07/31/24 18:02:49.147[0m
[38;5;10m• [77.390 seconds][0m
```

### 2024-08-05T07:19:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2268351072)

> > refused to die.
> 
> 😮‍💨

This is something that we observe on every built - also successful, but I see it also on JobSet e2e tests and core k8s e2e tests, example [link](https://storage.googleapis.com/kubernetes-jenkins/pr-logs/pull/126534/pull-kubernetes-e2e-kind/1820084932546924544/build-log.txt).

> what are these e2e doing with the network @mimowo ?

These are tests for MultiKueue. We run 3 Kind clusters (one manager and 2 workers). We disconnect the network between the manager and a worker using that command: `docker network disconnect kind kind-worker1-control-plane`. Later we re-connect the clusters.

It is done to simulate transient connectivity issues between the clusters.

### 2024-08-05T12:11:51Z · @aojea commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2268925221)

seems the other bug reported https://github.com/kubernetes/kubernetes/issues/123313 with the same symptom was fixed by https://github.com/kubernetes/test-infra/pull/32245

- 2024-08-05T20:11:39Z · @BenTheElder referenced in kubernetes/test-infra issue [#33227](https://github.com/kubernetes/test-infra/issues/33227)

### 2024-08-05T20:13:35Z · @BenTheElder commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2269836994)

> This is something that we observe on every built - also successful, but I see it also on JobSet e2e tests and core k8s e2e tests, example [link](https://storage.googleapis.com/kubernetes-jenkins/pr-logs/pull/126534/pull-kubernetes-e2e-kind/1820084932546924544/build-log.txt).

Yeah, that's different, the process cleanup of the docker daemon is less concerning when we're succesfully deleting the node containers (which we did in that link, prior to the issue turning down the docker daemon), I don't think that's related but should also be tracked (https://github.com/kubernetes/test-infra/issues/33227).

In that link we can see `kind delete cluster` successfully deleting the nodes without timeout issues.

> so maybe this is some very rare one-off.

I think they may also run on different clusters (k8s-infra-prow-build vs the k8s infra EKS cluster) with different OS, machine type, etc. There may be some different quirk with the environment between them.

- 2024-11-03T20:31:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2453567943)
- 2024-11-03T20:31:58Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-12-03T21:25:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2515581735)
- 2024-12-03T21:25:20Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2024-12-12T09:58:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2538418306)

/close
I haven't seen a single failure like that in the last couple of months. Let's close for now and re-consider options when this happens again.

- 2024-12-12T09:58:42Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2538418478)
- 2024-12-12T09:58:42Z · @k8s-ci-robot closed this (completed)
- 2025-03-18T16:48:15Z · @mbobrovskyi referenced in PR [#4606](https://github.com/kubernetes-sigs/kueue/pull/4606)

### 2025-03-18T16:48:34Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2733995782)

This issue happens again https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4606/pull-kueue-test-e2e-customconfigs-main/1902033866957262848.

### 2025-03-18T16:49:09Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2733998011)

/reopen

- 2025-03-18T16:49:13Z · @k8s-ci-robot (bot): @mbobrovskyi: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2733998220)
- 2025-03-18T16:49:13Z · @k8s-ci-robot reopened this
- 2025-04-17T17:01:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2813564575)
- 2025-04-17T17:01:43Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2738#issuecomment-2813564763)
- 2025-04-17T17:01:43Z · @k8s-ci-robot closed this (not_planned)
