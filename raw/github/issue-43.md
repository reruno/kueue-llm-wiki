---
kind: issue
number: 43
title: "Consider a diff image for testing/samples"
url: "https://github.com/kubernetes-sigs/kueue/issues/43"
state: closed
state_reason: completed
author: "ArangoGutierrez"
author_association: MEMBER
created: 2022-02-21T22:15:50Z
updated: 2022-02-22T17:15:17Z
closed: 2022-02-22T17:15:17Z
labels: ["kind/test"]
milestone: null
assignees: []
participants: ["alculquicondor", "ArangoGutierrez"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [50]
reactions: 0
comments: 6
---

# Issue #43: Consider a diff image for testing/samples

## Description

I am running into 
```bash
  Warning  Failed     11s   kubelet            Failed to pull image "perl": rpc error: code = Unknown desc = reading manifest latest in docker.io/library/perl: toomanyrequests: You have reached your pull rate limit. You may increase the limit by authenticating and upgrading: https://www.docker.com/increase-rate-limit
```
we might want to consider an image out of a diff registry to avoid this unfortunate error 

/kind test

## Timeline

- 2022-02-21T22:15:51Z · @k8s-ci-robot (bot): @ArangoGutierrez: The label(s) `kind/testing` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/43#issuecomment-1047263942)

### 2022-02-21T22:16:34Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/43#issuecomment-1047264362)

/kind test

- 2022-02-21T22:16:35Z · @k8s-ci-robot labels: added `kind/test`

### 2022-02-21T22:23:06Z · @ArangoGutierrez commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/43#issuecomment-1047267733)

I have this one :

- `quay.io/eduardoarango/pi:ubi8`

This is the repo -> https://github.com/ArangoGutierrez/Pi

```bash
[eduardo@fedora kueue]$ kubectl logs sample-job--1-24kpr

 1000 trials, pi is 3.120000 
```
The *sample-job.yaml* looks like

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  generateName: sample-job-
  annotations:
    kueue.x-k8s.io/queue-name: main
spec:
  parallelism: 3
  completions: 30
  suspend: true
  template:
    spec:
      containers:
      - name: pi
        image: quay.io/eduardoarango/pi:ubi8
        command: ["pi",  "1000"]
        resources:
          requests:
            cpu: 1
            memory: "200Mi"
          limits:
            cpu: 1
            memory: "200Mi"
      restartPolicy: Never
```

### 2022-02-22T15:12:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/43#issuecomment-1047896845)

Use `gcr.io/k8s-staging-perf-tests/sleep:latest`

### 2022-02-22T15:39:51Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/43#issuecomment-1047924779)

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  generateName: sample-job-
  annotations:
    kueue.x-k8s.io/queue-name: main
spec:
  parallelism: 3
  completions: 3
  suspend: true
  template:
    spec:
      containers:
      - name: dummy-job
        image: gcr.io/k8s-staging-perf-tests/sleep:latest
        command: ["sleep",  "30"]
        resources:
          requests:
            cpu: 1
            memory: "200Mi"
          limits:
            cpu: 1
            memory: "200Mi"
      restartPolicy: Never
```

### 2022-02-22T16:32:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/43#issuecomment-1047984158)

lgtm

- 2022-02-22T16:51:45Z · @ArangoGutierrez referenced in PR [#50](https://github.com/kubernetes-sigs/kueue/pull/50)
- 2022-02-22T17:15:17Z · @k8s-ci-robot closed this (completed)
