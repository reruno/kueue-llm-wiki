---
kind: issue
number: 5637
title: "Generate the Helm chart documentation using the helm-docs tool"
url: "https://github.com/kubernetes-sigs/kueue/issues/5637"
state: closed
state_reason: completed
author: kaisoz
author_association: MEMBER
created: 2025-06-12T19:50:01Z
updated: 2025-06-13T17:04:57Z
closed: 2025-06-13T17:04:57Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["kaisoz", "mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5641]
reactions: 2
comments: 1
---

# Issue #5637: Generate the Helm chart documentation using the helm-docs tool

## Description

**What would you like to be added**:
Use the [helm-docs](https://github.com/norwoodj/helm-docs/) tool to generate the helm chart documentation

**Why is this needed**:
Currently, the Helm chart `README` file needs to be updated manually on each chart change. The [helm-docs](https://github.com/norwoodj/helm-docs/) tool would automate this by generating the`README.md` file out of a combination of a gotemplate and a comments in the `values.yaml` file.

## Timeline

- 2025-06-12T19:50:02Z · @kaisoz labels: added `kind/feature`

### 2025-06-13T11:16:07Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5637#issuecomment-2970021109)

/assign

- 2025-06-13T11:16:14Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-06-13T12:57:03Z · @mbobrovskyi referenced in PR [#5641](https://github.com/kubernetes-sigs/kueue/pull/5641)
- 2025-06-13T17:04:57Z · @k8s-ci-robot closed this (completed)
