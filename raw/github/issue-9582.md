---
kind: issue
number: 9582
title: "Cluster deletion for kueue populator fails occasionally"
url: "https://github.com/kubernetes-sigs/kueue/issues/9582"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-27T15:13:37Z
updated: 2026-04-17T16:54:17Z
closed: 2026-04-17T16:54:16Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "Sebastianhayashi"]
mentioned: ["j-skiba", "sebastianhayashi"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #9582: Cluster deletion for kueue populator fails occasionally

## Description

**Which test is flaking?**:

ERROR: failed to delete cluster "kueue-populator-e2e": failed to delete nodes: command "docker rm -f -v kueue-populator-e2e-control-plane" failed with error: exit status 1

**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9580/pull-kueue-populator-test-e2e-main/2027397028140552192
**Failure message or logs**:
```
Deleting cluster "kueue-populator-e2e" ...
ERROR: failed to delete cluster "kueue-populator-e2e": failed to delete nodes: command "docker rm -f -v kueue-populator-e2e-control-plane" failed with error: exit status 1
Command Output: Error response from daemon: cannot remove container "kueue-populator-e2e-control-plane": could not kill container: tried to kill container, but did not receive an exit event
make[1]: *** [Makefile:116: test-e2e] Error 1
make[1]: Leaving directory '/home/prow/go/src/sigs.k8s.io/kueue/cmd/experimental/kueue-populator'
make: *** [Makefile-kueue-populator.mk:27: kueue-populator-test-e2e] Error 2
```

**Anything else we need to know?**:
Kueue populator does no support cluster deletion with retry in https://github.com/kubernetes-sigs/kueue/blob/main/cmd/experimental/kueue-populator/run-e2e.sh

We should reuse the cluster deletion retry mechanism, see related PR: https://github.com/kubernetes-sigs/kueue/pull/9577/changes

## Timeline

- 2026-02-27T15:13:37Z · @mimowo labels: added `kind/bug`, `kind/flake`
- 2026-02-27T15:14:25Z · @mimowo referenced in PR [#9580](https://github.com/kubernetes-sigs/kueue/pull/9580)

### 2026-02-27T15:15:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9582#issuecomment-3973482746)

cc @Sebastianhayashi would you like to follow up here too? 

cc @j-skiba

### 2026-02-27T15:24:11Z · @Sebastianhayashi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9582#issuecomment-3973531783)

Thanks for the cc — I can follow up on this.

My current idea is to update [run-e2e.sh](app://-/index.html?hostId=local#) to use the same cluster-deletion retry behavior as [e2e-common.sh](app://-/index.html?hostId=local#):

- retry kind delete cluster with backoff (up to 5 attempts),
- treat unknown cluster as success,
- fail only after max retries.

### 2026-02-27T15:25:51Z · @Sebastianhayashi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9582#issuecomment-3973539599)

> cc [@Sebastianhayashi](https://github.com/Sebastianhayashi) would you like to follow up here too?
> 
> cc [@j-skiba](https://github.com/j-skiba)

This should address the Docker exit-event race seen in the failing log.

Does this scope look good, or would you prefer we factor this through a shared helper instead of implementing it locally in [run-e2e.sh](app://-/index.html?hostId=local#)?

### 2026-02-27T15:37:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9582#issuecomment-3973602092)

we ceratinly need to commonize the code

- 2026-02-27T17:10:46Z · @mimowo referenced in issue [#9352](https://github.com/kubernetes-sigs/kueue/issues/9352)
- 2026-02-28T07:31:01Z · @Sebastianhayashi referenced in PR [#9597](https://github.com/kubernetes-sigs/kueue/pull/9597)
- 2026-04-04T07:22:11Z · @ShaanveerS referenced in PR [#10288](https://github.com/kubernetes-sigs/kueue/pull/10288)

### 2026-04-17T09:32:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9582#issuecomment-4266867816)

Another occurrence: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/10556/pull-kueue-populator-test-e2e-release-0-17/2045069220688957440

- 2026-04-17T09:33:27Z · @mimowo referenced in PR [#10556](https://github.com/kubernetes-sigs/kueue/pull/10556)

### 2026-04-17T16:54:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9582#issuecomment-4269814884)

/close
This is likely fixed by https://github.com/kubernetes-sigs/kueue/pull/9597

- 2026-04-17T16:54:16Z · @k8s-ci-robot closed this (completed)
- 2026-04-17T16:54:17Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9582#issuecomment-4269815839)
