---
kind: issue
number: 7786
title: "[release-0.13] Flaky Integration Test: unable to start control plane itself"
url: "https://github.com/kubernetes-sigs/kueue/issues/7786"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-11-20T19:44:36Z
updated: 2025-12-01T09:02:10Z
closed: 2025-12-01T09:02:09Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #7786: [release-0.13] Flaky Integration Test: unable to start control plane itself

## Description

**What happened**:
Failure on periodic CI Job:

```shell
  [FAILED] Unexpected error:
      <*fmt.wrapError | 0xc000374280>: 
      unable to start control plane itself: failed to start the controlplane. retried 5 times: exec: "etcd": executable file not found in $PATH
      {
          msg: "unable to start control plane itself: failed to start the controlplane. retried 5 times: exec: \"etcd\": executable file not found in $PATH",
          err: <*fmt.wrapError | 0xc000374260>{
              msg: "failed to start the controlplane. retried 5 times: exec: \"etcd\": executable file not found in $PATH",
              err: <*exec.Error | 0xc0003741c0>{
                  Name: "etcd",
                  Err: <*errors.errorString | 0x4952ee0>{
                      s: "executable file not found in $PATH",
                  },
              },
          },
      }
  occurred
```

**What you expected to happen**:
No errors.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-multikueue-release-0-13/1991558206182133760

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

- 2025-11-20T19:44:37Z · @tenzen-y labels: added `kind/bug`
- 2025-11-20T19:44:49Z · @tenzen-y changed the title from "[release-0.13] Flaky Test: unable to start control plane itself"

### 2025-11-20T19:44:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7786#issuecomment-3559756973)

/kind flake

- 2025-11-20T19:44:58Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-11-21T07:55:41Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7786#issuecomment-3561856677)

/assign

- 2025-11-21T07:55:44Z · @k8s-ci-robot assigned @mszadkow

### 2025-11-21T08:37:15Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7786#issuecomment-3561982226)

I think it was infrastructure/network problem

```
unable to download requested version: unable fetch envtest-v1.33.0-linux-amd64.tar.gz (https://github.com/kubernetes-sigs/controller-tools/releases/download/envtest-v1.33.0/envtest-v1.33.0-linux-amd64.tar.gz) -- got status "503 Service Unavailable"
```

### 2025-11-21T08:42:47Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7786#issuecomment-3561997819)

Yeah, we have occasionally network issues on fetching dependencies. I'm wondering if there is a way to configure some kind of retry on network issues. Some tools like `curl` have parameters to retry a limited number of times, so this could help to mitigate the problems.

Please check, but if there is nothing available, then we can close the ticket. I wouldn't go into implementing the retry ourselves.

### 2025-11-21T09:24:59Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7786#issuecomment-3562136371)

It's being installed by `go install` no option for retry, only custom made retries.

### 2025-11-21T09:33:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7786#issuecomment-3562166906)

I see, makes sense. Since this problem keeps returning maybe you can ask on k8s-infra slack? Maybe there is a way to configure some proxy that would cache artifacts (but not sure)

### 2025-11-21T09:51:32Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7786#issuecomment-3562234373)

https://kubernetes.slack.com/archives/CCK68P2Q2/p1763718686382369

### 2025-12-01T08:47:02Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7786#issuecomment-3595315958)

According to the slack channel response there was GitHub incident and it was resolved, no cache for artefacts is present.
I think we can close this one

### 2025-12-01T09:02:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7786#issuecomment-3595375991)

/close

- 2025-12-01T09:02:09Z · @k8s-ci-robot closed this (completed)
- 2025-12-01T09:02:10Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7786#issuecomment-3595376833)
- 2026-02-11T11:57:02Z · @kimwnasptd referenced in kubeflow/dashboard PR [#185](https://github.com/kubeflow/dashboard/pull/185)
