---
kind: issue
number: 2682
title: "manager unclosed action"
url: "https://github.com/kubernetes-sigs/kueue/issues/2682"
state: closed
state_reason: completed
author: "serhii-kuzniechykov"
author_association: NONE
created: 2024-07-23T20:32:49Z
updated: 2024-07-24T13:58:28Z
closed: 2024-07-24T13:55:02Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "serhii-kuzniechykov"]
mentioned: ["serhii-kuzniechykov"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2683]
reactions: 1
comments: 2
---

# Issue #2682: manager unclosed action

## Description

Hello 
Sorry for reporting this small thing.

**What happened**: 
```
helm install kueue kueue/ --create-namespace --namespace kueue-system --set enableCertManager=true
Error: parse error at (kueue/templates/manager/manager.yaml:59): unclosed action
```

**What you expected to happen**:
```helm install kueue kueue/ --create-namespace --namespace kueue-system --set enableCertManager=true
NAME: kueue
LAST DEPLOYED: Tue Jul 23 23:20:02 2024
NAMESPACE: kueue-system
STATUS: deployed
REVISION: 1
TEST SUITE: None
```

**Anything else we need to know?**:
```
    resources: {{- toYaml .Values.controllerManager.manager.resources | nindent 10
          }}
```
```
resources: {{- toYaml .Values.controllerManager.manager.resources | nindent 10 }}
```
**Environment**:
- Kubernetes version (use `kubectl version`): Client Version: v1.28.2
- Kueue version (use `git describe --tags --dirty --always`): v0.8.0-1-g78783a26-dirty
- Cloud provider or hardware configuration: Azure
- OS (e.g: `cat /etc/os-release`): Windows
- Kernel (e.g. `uname -a`):
- Install tools: Helm
- Others:

## Timeline

- 2024-07-23T20:32:49Z · @serhii-kuzniechykov labels: added `kind/bug`
- 2024-07-24T05:53:43Z · @mbobrovskyi referenced in PR [#2683](https://github.com/kubernetes-sigs/kueue/pull/2683)

### 2024-07-24T05:54:16Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2682#issuecomment-2246961149)

/assign

- 2024-07-24T05:54:18Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-24T13:55:02Z · @k8s-ci-robot closed this (completed)

### 2024-07-24T13:58:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2682#issuecomment-2248038313)

@serhii-kuzniechykov Could you check with last changes? If you still have an issue, please reopen it.
