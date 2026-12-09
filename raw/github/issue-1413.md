---
kind: issue
number: 1413
title: "Installation failed in kind cluster"
url: "https://github.com/kubernetes-sigs/kueue/issues/1413"
state: closed
state_reason: completed
author: kamalkraj
author_association: CONTRIBUTOR
created: 2023-12-06T10:23:05Z
updated: 2023-12-06T10:28:00Z
closed: 2023-12-06T10:26:05Z
labels: ["kind/support"]
milestone: null
assignees: []
participants: ["kamalkraj", "tenzen-y"]
mentioned: ["kamalkraj"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #1413: Installation failed in kind cluster

## Description

**What happened**:
Installation `0.5.1` failed. `0.4.2` is installed propertly
cmd
```bash
kubectl apply -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.5.0/manifests.yaml
```
```bash
namespace/kueue-system unchanged
customresourcedefinition.apiextensions.k8s.io/admissionchecks.kueue.x-k8s.io unchanged
customresourcedefinition.apiextensions.k8s.io/clusterqueues.kueue.x-k8s.io configured
customresourcedefinition.apiextensions.k8s.io/localqueues.kueue.x-k8s.io configured
customresourcedefinition.apiextensions.k8s.io/provisioningrequestconfigs.kueue.x-k8s.io unchanged
customresourcedefinition.apiextensions.k8s.io/resourceflavors.kueue.x-k8s.io configured
customresourcedefinition.apiextensions.k8s.io/workloadpriorityclasses.kueue.x-k8s.io unchanged
serviceaccount/kueue-controller-manager unchanged
role.rbac.authorization.k8s.io/kueue-leader-election-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-batch-admin-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-batch-user-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-clusterqueue-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-clusterqueue-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-job-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-job-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-jobset-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-jobset-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-localqueue-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-localqueue-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-manager-role configured
clusterrole.rbac.authorization.k8s.io/kueue-metrics-reader unchanged
clusterrole.rbac.authorization.k8s.io/kueue-mpijob-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-mpijob-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-mxjob-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-mxjob-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-paddlejob-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-paddlejob-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-proxy-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-pytorchjob-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-pytorchjob-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-rayjob-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-rayjob-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-resourceflavor-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-resourceflavor-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-tfjob-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-tfjob-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-workload-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-workload-viewer-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-xgboostjob-editor-role unchanged
clusterrole.rbac.authorization.k8s.io/kueue-xgboostjob-viewer-role unchanged
rolebinding.rbac.authorization.k8s.io/kueue-leader-election-rolebinding unchanged
clusterrolebinding.rbac.authorization.k8s.io/kueue-manager-rolebinding unchanged
clusterrolebinding.rbac.authorization.k8s.io/kueue-proxy-rolebinding unchanged
configmap/kueue-manager-config configured
secret/kueue-webhook-server-cert unchanged
service/kueue-controller-manager-metrics-service unchanged
service/kueue-webhook-service unchanged
deployment.apps/kueue-controller-manager configured
mutatingwebhookconfiguration.admissionregistration.k8s.io/kueue-mutating-webhook-configuration configured
validatingwebhookconfiguration.admissionregistration.k8s.io/kueue-validating-webhook-configuration configured
The CustomResourceDefinition "workloads.kueue.x-k8s.io" is invalid: metadata.annotations: Too long: must have at most 262144 bytes
``` 
**What you expected to happen**:
install without any error
**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): Client Version: v1.28.4 Kustomize Version: v5.0.4-0.20230601165947-6ce0bf390ce3 Server Version: v1.27.3
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration: kind local cluster,kind version 0.20.0
- OS (e.g: `cat /etc/os-release`): mac
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-12-06T10:23:05Z · @kamalkraj labels: added `kind/bug`

### 2023-12-06T10:25:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1413#issuecomment-1842595305)

@kamalkraj You can avoid the error in the following command:

```bash
kubectl apply --server-side -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.5.1/manifests.yaml
```

https://kueue.sigs.k8s.io/docs/installation/#install-a-released-version

### 2023-12-06T10:26:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1413#issuecomment-1842596178)

/close

- 2023-12-06T10:26:05Z · @k8s-ci-robot closed this (completed)
- 2023-12-06T10:26:06Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1413#issuecomment-1842596314)

### 2023-12-06T10:27:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1413#issuecomment-1842599276)

/remove-kind bug
/kind support

- 2023-12-06T10:27:59Z · @k8s-ci-robot labels: added `kind/support`
- 2023-12-06T10:28:00Z · @k8s-ci-robot labels: removed `kind/bug`
- 2023-12-06T10:59:48Z · @kamalkraj referenced in PR [#1414](https://github.com/kubernetes-sigs/kueue/pull/1414)
