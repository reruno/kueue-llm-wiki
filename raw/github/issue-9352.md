---
kind: issue
number: 9352
title: "[Flaky E2E] Error pulling image configuration"
url: "https://github.com/kubernetes-sigs/kueue/issues/9352"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-19T01:40:37Z
updated: 2026-02-27T17:10:51Z
closed: 2026-02-27T17:10:50Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #9352: [Flaky E2E] Error pulling image configuration

## Description

**Which test is flaking?**:
Error pulling image configuration: download failed after attempts=6: received unexpected HTTP status: 500 Internal Server Error

**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-main-1-34/2024217633649332224

**Failure message or logs**:
```
error pulling image configuration: download failed after attempts=6: received unexpected HTTP status: 500 Internal Server Error
error: no context exists with the name: "kind-kind"
ERROR: unknown cluster "kind"
E0218 20:28:55.348847   30895 memcache.go:265] "Unhandled Error" err="couldn't get current server API group list: Get \"http://localhost:8080/api?timeout=32s\": dial tcp [::1]:8080: connect: connection refused"
E0218 20:28:55.349864   30895 memcache.go:265] "Unhandled Error" err="couldn't get current server API group list: Get \"http://localhost:8080/api?timeout=32s\": dial tcp [::1]:8080: connect: connection refused"
E0218 20:28:55.351839   30895 memcache.go:265] "Unhandled Error" err="couldn't get current server API group list: Get \"http://localhost:8080/api?timeout=32s\": dial tcp [::1]:8080: connect: connection refused"
E0218 20:28:55.352659   30895 memcache.go:265] "Unhandled Error" err="couldn't get current server API group list: Get \"http://localhost:8080/api?timeout=32s\": dial tcp [::1]:8080: connect: connection refused"
E0218 20:28:55.354598   30895 memcache.go:265] "Unhandled Error" err="couldn't get current server API group list: Get \"http://localhost:8080/api?timeout=32s\": dial tcp [::1]:8080: connect: connection refused"
The connection to the server localhost:8080 was refused - did you specify the right host or port?
E0218 20:28:55.432085   30904 memcache.go:265] "Unhandled Error" err="couldn't get current server API group list: Get \"http://localhost:8080/api?timeout=32s\": dial tcp [::1]:8080: connect: connection refused"
E0218 20:28:55.433021   30904 memcache.go:265] "Unhandled Error" err="couldn't get current server API group list: Get \"http://localhost:8080/api?timeout=32s\": dial tcp [::1]:8080: connect: connection refused"
E0218 20:28:55.435178   30904 memcache.go:265] "Unhandled Error" err="couldn't get current server API group list: Get \"http://localhost:8080/api?timeout=32s\": dial tcp [::1]:8080: connect: connection refused"
E0218 20:28:55.436063   30904 memcache.go:265] "Unhandled Error" err="couldn't get current server API group list: Get \"http://localhost:8080/api?timeout=32s\": dial tcp [::1]:8080: connect: connection refused"
E0218 20:28:55.438115   30904 memcache.go:265] "Unhandled Error" err="couldn't get current server API group list: Get \"http://localhost:8080/api?timeout=32s\": dial tcp [::1]:8080: connect: connection refused"
The connection to the server localhost:8080 was refused - did you specify the right host or port?
Deleting cluster "kind" ...
make: *** [Makefile-test.mk:180: run-test-e2e-singlecluster-1.34.3] Error 1
```

**Anything else we need to know?**:

## Timeline

- 2026-02-19T01:40:38Z · @mbobrovskyi labels: added `kind/bug`, `kind/flake`

### 2026-02-19T07:39:57Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9352#issuecomment-3925184387)

`ERROR: unknown cluster "kind"` nice, in that case it means the cluster is deleted (just with some delay) so we were retrying.

In that case we should stop retrying to delete the cluster, just detect the situation (either by exit code, if dedicated), or message matching

- 2026-02-27T14:21:55Z · @Sebastianhayashi referenced in PR [#9577](https://github.com/kubernetes-sigs/kueue/pull/9577)

### 2026-02-27T17:10:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9352#issuecomment-3974067038)

/close
adderessed by https://github.com/kubernetes-sigs/kueue/pull/9577
We have a sibling issue for the populator: https://github.com/kubernetes-sigs/kueue/issues/9582

- 2026-02-27T17:10:50Z · @k8s-ci-robot closed this (completed)
- 2026-02-27T17:10:51Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9352#issuecomment-3974067445)
- 2026-09-08T11:20:47Z · @ivnovakov referenced in PR [#15285](https://github.com/kubernetes-sigs/kueue/pull/15285)
