---
kind: issue
number: 4514
title: "Make WaitForActivePodsAndTerminate not racy"
url: "https://github.com/kubernetes-sigs/kueue/issues/4514"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-06T12:07:04Z
updated: 2025-03-12T11:53:47Z
closed: 2025-03-12T11:53:47Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4515]
reactions: 0
comments: 6
---

# Issue #4514: Make WaitForActivePodsAndTerminate not racy

## Description

**What would you like to be cleaned**:

Make the function WaitForActivePodsAndTerminate not racy. It is currently racy because:
1. it may be sending the /exit request to a Pending pods - and this would clearly fail as a Pending pod is not listening on the port
2. the pod might be Running, but still not listening on the port - then the /exit request most likely fails too (but we could check it)

I think, it might be hard to make sure the pod is already listening on the port, maybe we can verify by the failure message, or check pod readiness. If this is non-trivial we could just repeat the request and wait until the pod is terminated. Currently we just send the request and forget.

**Why is this needed**:

The fact that the WaitForActivePodsAndTerminate may send the request to a pod which is not listening and forgets makes it hard to reason about the test code.

## Timeline

- 2025-03-06T12:07:04Z · @mimowo labels: added `kind/cleanup`

### 2025-03-06T12:07:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4514#issuecomment-2703662777)

/assign @mszadkow

- 2025-03-06T12:07:16Z · @k8s-ci-robot assigned @mszadkow
- 2025-03-06T12:07:31Z · @mimowo referenced in PR [#4513](https://github.com/kubernetes-sigs/kueue/pull/4513)

### 2025-03-06T12:11:56Z · @mszadkow commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4514#issuecomment-2703673747)

We can send "/healthz" request to the pod, if service is ready it should return with 200 
https://pkg.go.dev/k8s.io/kubernetes@v1.32.2/test/images/agnhost/netexec

### 2025-03-06T12:21:53Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4514#issuecomment-2703696152)

probably ` "/readyz": Returns "200 OK" if the server is ready to receive traffic, `

but in any case it would be good to have it reproducible. Maybe you can try to re-complile agnhost locally with injected sleep 2s before this line: https://github.com/kubernetes/kubernetes/blob/master/test/images/agnhost/liveness/server.go#L66. Then, you will be able to reliably capture the situation when the pod is "Running", and "healthy", but not listening yet.

### 2025-03-06T12:23:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4514#issuecomment-2703700601)

I would suggest to start tackling the issue by removing `|| Pending`, which will already narrow down the scope of sending the request into void.

### 2025-03-06T12:29:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4514#issuecomment-2703712243)

Actually, maybe this is the reason for the recent flakes, where we expect the pod to end Succeeded, but it doesn't because the /exit 0 goes into void.

### 2025-03-10T12:16:40Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4514#issuecomment-2710390569)

I believe this failure https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4519/pull-kueue-test-e2e-main-1-30/1899056929494274048 was actually caused by the issue with WaitForActivePodsAndTerminate as the pods continue to be Running, so it seems as the /exit 1 request went into void, and the pods continue happily.

- 2025-03-10T12:17:27Z · @mimowo referenced in PR [#4519](https://github.com/kubernetes-sigs/kueue/pull/4519)
- 2025-03-10T15:18:17Z · @mszadkow referenced in PR [#4515](https://github.com/kubernetes-sigs/kueue/pull/4515)
- 2025-03-12T11:53:48Z · @k8s-ci-robot closed this (completed)
