---
kind: issue
number: 4215
title: "workload.codeflare.dev/appwrapper unsupported value"
url: "https://github.com/kubernetes-sigs/kueue/issues/4215"
state: closed
state_reason: completed
author: gbenhaim
author_association: NONE
created: 2025-02-10T20:31:55Z
updated: 2025-02-24T07:21:00Z
closed: 2025-02-24T07:20:58Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["gbenhaim", "kannon92", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #4215: workload.codeflare.dev/appwrapper unsupported value

## Description

**What happened**:

I failed to install kueue using helm.
I followed the instructions on the readme and the controller didn't start with the following error:

`{"level":"error","ts":"2025-02-10T20:20:50.432349454Z","logger":"setup","caller":"kueue/main.go:120","msg":"Unable to load the configuration","error":"integrations.frameworks[9]: Unsupported value: \"workload.codeflare.dev/appwrapper\": supported values: \"batch/job\", \"deployment\", \"jobset.x-k8s.io/jobset\", \"kubeflow.org/mpijob\", \"kubeflow.org/mxjob\", \"kubeflow.org/paddlejob\", \"kubeflow.org/pytorchjob\", \"kubeflow.org/tfjob\", \"kubeflow.org/xgboostjob\", \"pod\", \"ray.io/raycluster\", \"ray.io/rayjob\", \"statefulset\"","errorCauses":[{"error":"integrations.frameworks[9]: Unsupported value: \"workload.codeflare.dev/appwrapper\": supported values: \"batch/job\", \"deployment\", \"jobset.x-k8s.io/jobset\", \"kubeflow.org/mpijob\", \"kubeflow.org/mxjob\", \"kubeflow.org/paddlejob\", \"kubeflow.org/pytorchjob\", \"kubeflow.org/tfjob\", \"kubeflow.org/xgboostjob\", \"pod\", \"ray.io/raycluster\", \"ray.io/rayjob\", \"statefulset\""}],"stacktrace":"main.main\n\t/workspace/cmd/kueue/main.go:120\nruntime.main\n\t/usr/local/go/src/runtime/proc.go:272"}
`

**What you expected to happen**:

Installation to complete successfully.

**How to reproduce it (as minimally and precisely as possible)**:

Install using helm by following the kueue readme.

**Anything else we need to know?**:

After commenting out the "workload.codeflare.dev/appwrapper" line from the values file the installation completed successfully.

**Environment**:
- Kubernetes version (use `kubectl version`):

Server Version: version.Info{Major:"1", Minor:"31", GitVersion:"v1.31.2", GitCommit:"5864a4677267e6adeae276ad85882a8714d69d9d", GitTreeState:"clean", BuildDate:"2024-11-08T19:38:46Z", GoVersion:"go1.22.8", Compiler:"gc", Platform:"linux/amd64"}

- Kueue version (use `git describe --tags --dirty --always`):
v0.11.0-devel-148-g3755065c-dirty

- Cloud provider or hardware configuration:
kind cluster

## Timeline

- 2025-02-10T20:31:55Z · @gbenhaim labels: added `kind/bug`

### 2025-02-11T07:30:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4215#issuecomment-2650015892)

> I followed the instructions on the readme ...

Do you mean the installation instructions? 

Note that appwrapper is not released yet, so 0.10.1 version of Kueue does not have it. It will be released in 0.11.0 for the first time. If you want to test it you need to install a staging version (either by manifest or helm).

### 2025-02-11T08:35:47Z · @gbenhaim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4215#issuecomment-2650125288)

| Do you mean the installation instructions? 

yes - https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/README.md

### 2025-02-11T08:39:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4215#issuecomment-2650135021)

I see, try something like 
`helm install kueue oci://us-central1-docker.pkg.dev/k8s-staging-images/charts/kueue --version="v20250211-v0.11.0-devel-156-g21af73b2" --create-namespace --namespace=kueue-system` (latest main build).

### 2025-02-23T20:08:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4215#issuecomment-2677090193)

And if you are using the main's branch for the values. You will need to remove appwrapper from the supported frameworks.

### 2025-02-24T07:20:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4215#issuecomment-2677603667)

/close
We already have e2e tests on the main branch: https://github.com/kubernetes-sigs/kueue/blob/main/test/e2e/singlecluster/appwrapper_test.go.

- 2025-02-24T07:20:58Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4215#issuecomment-2677603787)
- 2025-02-24T07:20:58Z · @k8s-ci-robot closed this (completed)
