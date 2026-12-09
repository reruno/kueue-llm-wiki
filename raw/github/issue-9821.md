---
kind: issue
number: 9821
title: "integration tests fail to start due to \"failed to start the controlplane. retried 5 times: exec: \"etcd\": executable file not found in $PATH\""
url: "https://github.com/kubernetes-sigs/kueue/issues/9821"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-12T08:20:08Z
updated: 2026-05-11T07:29:10Z
closed: 2026-05-11T07:29:09Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["PannagaRao"]
participants: ["mimowo", "PannagaRao", "sohankunkerkar"]
mentioned: ["mbobrovskyi", "mszadkow", "pannagarao", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #9821: integration tests fail to start due to "failed to start the controlplane. retried 5 times: exec: "etcd": executable file not found in $PATH"

## Description

**Which test is flaking?**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-15/2031910147336441856
**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-15/2031910147336441856
**Failure message or logs**:
```
  github.com/onsi/ginkgo/v2/internal.(*Suite).runNode.func3
  	/home/prow/go/src/kubernetes-sigs/kueue/vendor/github.com/onsi/ginkgo/v2/internal/suite.go:942
  [FAILED] in [BeforeSuite] - /home/prow/go/src/kubernetes-sigs/kueue/vendor/github.com/onsi/ginkgo/v2/internal/suite.go:338 @ 03/12/26 01:55:37.419
  << Timeline
  [FAILED] Unexpected error:
      <*fmt.wrapError | 0xc0002c06c0>: 
      unable to start control plane itself: failed to start the controlplane. retried 5 times: exec: "etcd": executable file not found in $PATH
      {
          msg: "unable to start control plane itself: failed to start the controlplane. retried 5 times: exec: \"etcd\": executable file not found in $PATH",
          err: <*fmt.wrapError | 0xc0002c06a0>{
              msg: "failed to start the controlplane. retried 5 times: exec: \"etcd\": executable file not found in $PATH",
              err: <*exec.Error | 0xc0002c0640>{
                  Name: "etcd",
                  Err: <*errors.errorString | 0x4d76dc0>{
                      s: "executable file not found in $PATH",
                  },
              },
          },
      }
  occurred
```

**Anything else we need to know?**:

would it help if we increased the number of retries to 10? Maybe we could experiment lowering the number of retries to see if then the error is more common.

## Timeline

- 2026-03-12T08:20:09Z · @mimowo labels: added `kind/bug`, `kind/flake`

### 2026-03-12T08:20:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9821#issuecomment-4044847855)

Some thought: would it help if we increased the number of retries to 10? Maybe we could experiment lowering the number of retries to see if then the error is more common.

cc @mszadkow who I think was already looking into something similar

cc @mbobrovskyi @sohankunkerkar who may also have some ideas

### 2026-03-16T17:22:18Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9821#issuecomment-4069320747)

This looks like this was a transient GitHub issue. `setup-envtest` failed to download `envtest-v1.34.1-linux-amd64.tar.gz`, which left `KUBEBUILDER_ASSETS=""`, so etcd wasn't in PATH. The "retried 5 times" in the error is envtest retrying to start the control plane, not retrying the download. The 4 runs after this one all passed fine.                                                               
              
We could add a guard in the Makefile to fail fast when KUBEBUILDER_ASSETS is empty instead of running all suites just to blow up in BeforeSuite. That'd at least save CI time when this happens again.

### 2026-03-16T17:35:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9821#issuecomment-4069441702)

> We could add a guard in the Makefile to fail fast when KUBEBUILDER_ASSETS is empty instead of running all suites just to blow up in BeforeSuite. That'd at least save CI time when this happens again.

Good idea, I like fail fast.

On the related topic I think we could do better also retrying connections to external servers which are temporarily unavailable. For example, to repeat fetching from GH with backoff, but this is a separate improvement.

### 2026-03-20T20:48:37Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9821#issuecomment-4100875429)

/assign @PannagaRao

- 2026-03-20T20:48:40Z · @k8s-ci-robot assigned @PannagaRao
- 2026-03-20T21:13:15Z · @PannagaRao referenced in PR [#10059](https://github.com/kubernetes-sigs/kueue/pull/10059)
- 2026-03-26T04:16:19Z · @PannagaRao referenced in PR [#10114](https://github.com/kubernetes-sigs/kueue/pull/10114)
- 2026-03-26T04:22:17Z · @PannagaRao referenced in PR [#10115](https://github.com/kubernetes-sigs/kueue/pull/10115)

### 2026-05-11T07:29:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9821#issuecomment-4418434301)

/close
Closing stale tickets which haven't re-occur in 2 months, because maybe some of them are already fixed along the way. We will re-open when they re-occur again.

- 2026-05-11T07:29:09Z · @k8s-ci-robot closed this (completed)
- 2026-05-11T07:29:10Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9821#issuecomment-4418434977)
