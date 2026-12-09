---
kind: issue
number: 5045
title: "[Documentation] Extra Whitespace when Including YAML"
url: "https://github.com/kubernetes-sigs/kueue/issues/5045"
state: closed
state_reason: not_planned
author: gabesaba
author_association: MEMBER
created: 2025-04-18T09:30:04Z
updated: 2025-09-15T14:46:45Z
closed: 2025-09-15T14:46:44Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gabesaba", "mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #5045: [Documentation] Extra Whitespace when Including YAML

## Description

**What would you like to be cleaned**:
When referencing a yaml `{{< include "examples/SOME_FILE.yaml" "yaml" >}}`, it results in more whitespace than when inlining it. Compare the following:

**Include:**
![Image](https://github.com/user-attachments/assets/66c3475d-8b8f-41d6-9490-a68ad7715bc6)
**Inline:**
![Image](https://github.com/user-attachments/assets/cc0a98a5-871a-4164-aeac-e1dfb19aef0b)

## Timeline

- 2025-04-18T09:30:04Z · @gabesaba labels: added `kind/cleanup`
- 2025-04-18T09:31:47Z · @gabesaba referenced in PR [#5033](https://github.com/kubernetes-sigs/kueue/pull/5033)

### 2025-04-18T13:18:03Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5045#issuecomment-2815435996)

Looks like the screenshot got cut off. We have a button in the `Include` section at the top-right corner, but both elements have `margin-top: 32px`.

<img width="617" alt="Image" src="https://github.com/user-attachments/assets/d565823b-2740-47d3-a08d-159c39537898" />

<img width="613" alt="Image" src="https://github.com/user-attachments/assets/9b05a1a8-a232-4cbd-a028-7567154d94d7" />

- 2025-07-17T13:58:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5045#issuecomment-3084189488)
- 2025-07-17T13:58:45Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-08-16T14:39:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5045#issuecomment-3193712390)
- 2025-08-16T14:39:53Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-09-15T14:46:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5045#issuecomment-3292570265)
- 2025-09-15T14:46:44Z · @k8s-ci-robot closed this (not_planned)
- 2025-09-15T14:46:45Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5045#issuecomment-3292571088)
