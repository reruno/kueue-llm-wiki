---
kind: issue
number: 7597
title: "Kueue doesn't propagate Pod template batch.kubernetes.io/job-name label to ProvReq's PodTemplate"
url: "https://github.com/kubernetes-sigs/kueue/issues/7597"
state: closed
state_reason: completed
author: "yaroslava-serdiuk"
author_association: MEMBER
created: 2025-11-10T14:10:44Z
updated: 2025-11-17T12:31:40Z
closed: 2025-11-17T12:31:40Z
labels: ["kind/bug"]
milestone: null
assignees: ["yaroslava-serdiuk"]
participants: ["yaroslava-serdiuk"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7613]
reactions: 0
comments: 1
---

# Issue #7597: Kueue doesn't propagate Pod template batch.kubernetes.io/job-name label to ProvReq's PodTemplate

## Description

**What happened**:
PodTemplate has a pod affinity rule to match batch.kubernetes.io/job-name label. The label wasn't present on (fake) pods which were created through ProvisioningRequests that leads to failed scale up simulation, however the label was present on Job PodTemplate object.

It happens because Kueue explicitly removes job-name label from PodTemplate: [link](https://www.google.com/url?q=https://github.com/kubernetes-sigs/kueue/pull/1358/files%23diff-f278bdcf60c86f048f29eeef3fa2ee16447d577a7d3d6d0a3dce33626ffed260R214&sa=D&source=buganizer&usg=AOvVaw0ap7PP_530moXxNqJKCwJ4)

## Timeline

- 2025-11-10T14:10:46Z · @yaroslava-serdiuk labels: added `kind/bug`

### 2025-11-10T14:10:55Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7597#issuecomment-3511908145)

/assign

- 2025-11-10T14:10:58Z · @k8s-ci-robot assigned @yaroslava-serdiuk
- 2025-11-12T12:16:23Z · @yaroslava-serdiuk referenced in PR [#7613](https://github.com/kubernetes-sigs/kueue/pull/7613)
- 2025-11-17T12:31:40Z · @k8s-ci-robot closed this (completed)
- 2025-11-17T13:23:54Z · @yaroslava-serdiuk referenced in PR [#7706](https://github.com/kubernetes-sigs/kueue/pull/7706)
- 2025-11-17T13:34:18Z · @yaroslava-serdiuk referenced in PR [#7707](https://github.com/kubernetes-sigs/kueue/pull/7707)
- 2025-11-17T16:24:10Z · @yaroslava-serdiuk referenced in PR [#7713](https://github.com/kubernetes-sigs/kueue/pull/7713)
