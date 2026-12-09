---
kind: issue
number: 7730
title: "pull-kueue-verify-main and pull-kueue-test-e2e-kueueviz-main are failing due to cypress download"
url: "https://github.com/kubernetes-sigs/kueue/issues/7730"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-18T16:22:09Z
updated: 2025-11-18T19:11:41Z
closed: 2025-11-18T19:11:41Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7738]
reactions: 0
comments: 5
---

# Issue #7730: pull-kueue-verify-main and pull-kueue-test-e2e-kueueviz-main are failing due to cypress download

## Description

**What happened**:

failures: https://github.com/kubernetes-sigs/kueue/pull/7707#issuecomment-3548206256

**What you expected to happen**:
no such failures
**How to reproduce it (as minimally and precisely as possible)**:
build on ci
**Anything else we need to know?**:
```
#8 9.922 npm error [FAILED] Failed downloading the Cypress binary.
#8 9.922 npm error [FAILED] Response code: 500
#8 9.922 npm error [FAILED] Response message: Internal Server Error
#8 9.925 npm error A complete log of this run can be found in: /root/.npm/_logs/2025-11-18T15_32_27_911Z-debug-0.log
#8 ERROR: process "/bin/sh -c npm install" did not complete successfully: exit code: 1
------
 > [4/5] RUN npm install:
9.922 npm error Installing Cypress (version: 15.6.0)
9.922 npm error
9.922 npm error [STARTED] Task without title.
9.922 npm error Failed downloading the Cypress binary.
9.922 npm error Response code: 500
9.922 npm error Response message: Internal Server Error
9.922 npm error [FAILED] Failed downloading the Cypress binary.
9.922 npm error [FAILED] Response code: 500
9.922 npm error [FAILED] Response message: Internal Server Error
9.925 npm error A complete log of this run can be found in: /root/.npm/_logs/2025-11-18T15_32_27_911Z-debug-0.log
------
Dockerfile:10
--------------------
   8 |     
   9 |     # Install ALL dependencies (including dev dependencies needed for build)
  10 | >>> RUN npm install
  11 |     
  12 |     # Copy source files
--------------------
ERROR: failed to build: failed to solve: process "/bin/sh -c npm install" did not complete successfully: exit code: 1
make: *** [Makefile:270: npm-depcheck] Error 1
+ EXIT_VALUE=2
+ set +o xtrace
```

## Timeline

- 2025-11-18T16:22:11Z · @mimowo labels: added `kind/bug`

### 2025-11-18T16:22:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7730#issuecomment-3548467651)

/assign

- 2025-11-18T16:22:47Z · @k8s-ci-robot assigned @mimowo
- 2025-11-18T16:28:51Z · @mimowo referenced in PR [#7731](https://github.com/kubernetes-sigs/kueue/pull/7731)

### 2025-11-18T16:30:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7730#issuecomment-3548498833)

Many of the failed jobs are due to this 

<img width="998" height="514" alt="Image" src="https://github.com/user-attachments/assets/0c7ec982-fe1e-4812-afcb-f02ff26746a4" />

### 2025-11-18T16:30:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7730#issuecomment-3548501235)

Opened https://github.com/kubernetes-sigs/kueue/pull/7731 to temporarily mitigate the problem

### 2025-11-18T16:44:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7730#issuecomment-3548556951)

<img width="1076" height="447" alt="Image" src="https://github.com/user-attachments/assets/1e9e5ae1-b426-4656-b391-9d12719a68b6" />

from https://www.cypressstatus.com/

### 2025-11-18T17:59:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7730#issuecomment-3548897955)

<img width="1049" height="179" alt="Image" src="https://github.com/user-attachments/assets/44b09588-7997-4c60-9d2b-9b1437865eb0" />
looks healthy now

- 2025-11-18T18:03:11Z · @IrvingMg referenced in PR [#7727](https://github.com/kubernetes-sigs/kueue/pull/7727)
- 2025-11-18T18:15:06Z · @mimowo referenced in PR [#7738](https://github.com/kubernetes-sigs/kueue/pull/7738)
- 2025-11-18T19:11:42Z · @k8s-ci-robot closed this (completed)
