---
kind: issue
number: 7904
title: "Unauthorized error when running renovate"
url: "https://github.com/kubernetes-sigs/kueue/issues/7904"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-11-26T10:48:01Z
updated: 2025-12-19T09:53:23Z
closed: 2025-12-19T09:53:22Z
labels: ["kind/bug"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["mbobrovskyi", "mimowo", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7926]
reactions: 0
comments: 17
---

# Issue #7904: Unauthorized error when running renovate

## Description

**What happened**:
When running the `update-versions-with-renovate` action, we’re getting an “unauthorized” error:

```
INFO: Repository started (repository=kubernetes-sigs/kueue)
       "renovateVersion": "42.22.0"
 WARN: Cannot access vulnerability alerts. Please ensure permissions have been granted. (repository=kubernetes-sigs/kueue)
       "url": "https://docs.renovatebot.com/configuration-options/#vulnerabilityalerts"
 INFO: Dependency extraction complete (repository=kubernetes-sigs/kueue, baseBranch=main)
       "stats": {
         "managers": {"npm": {"fileCount": 1, "depCount": 13}},
         "total": {"fileCount": 1, "depCount": 13}
       }
 INFO: Branch created (repository=kubernetes-sigs/kueue, branch=renovate/frontend-minor-and-patch)
       "commitSha": "52fbb7fc1847bfcc47cd6ad12bd1d8a2ddb8d4c2"
 WARN: Could not ensure issue (repository=kubernetes-sigs/kueue)
       "err": {
         "message": "integration-unauthorized",
         "stack": "Error: integration-unauthorized\n    at handleGotError (/usr/local/renovate/lib/util/http/github.ts:129:12)\n    at GithubHttp.handleError (/usr/local/renovate/lib/util/http/github.ts:344:11)\n    at GithubHttp.request (/usr/local/renovate/lib/util/http/http.ts:258:12)\n    at processTicksAndRejections (node:internal/process/task_queues:103:5)\n    at GithubHttp.requestJsonUnsafe (/usr/local/renovate/lib/util/http/github.ts:358:20)\n    at GithubHttp.requestJson (/usr/local/renovate/lib/util/http/http.ts:359:17)\n    at Proxy.ensureIssue (/usr/local/renovate/lib/modules/platform/github/index.ts:1452:36)\n    at ensureDependencyDashboard (/usr/local/renovate/lib/workers/repository/dependency-dashboard.ts:621:5)\n    at Object.renovateRepository (/usr/local/renovate/lib/workers/repository/index.ts:146:9)\n    at attributes.repository (/usr/local/renovate/lib/workers/global/index.ts:188:11)\n    at start (/usr/local/renovate/lib/workers/global/index.ts:173:7)\n    at /usr/local/renovate/lib/renovate.ts:19:22"
       }
 INFO: Repository finished (repository=kubernetes-sigs/kueue)
       "cloned": true,
       "durationMs": 52236,
       "result": "done",
       "status": "onboarded",
       "enabled": true,
       "onboarded": true
 INFO: Renovate was run at log level "info". Set LOG_LEVEL=debug in environment variables to see extended debug logs.
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:
Trigger an action https://github.com/kubernetes-sigs/kueue/actions/workflows/update-versions-with-renovate.yaml.

**Anything else we need to know?**:

https://github.com/kubernetes-sigs/kueue/actions/runs/19700975198

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-11-26T10:48:02Z · @mbobrovskyi labels: added `kind/bug`

### 2025-11-26T10:48:17Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3580739758)

/cc @mimowo @tenzen-y @vladikkuzn

### 2025-11-26T10:49:52Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3580746117)

Also I didn't got what does it mean `dry-run on PRs` (https://github.com/kubernetes-sigs/kueue/blob/f5e53f9afff62c75ddd08bcee731c020c2c2739b/.github/workflows/update-versions-with-renovate.yaml#L19C29-L19C43).

### 2025-11-26T11:00:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3580779687)

>  WARN: Could not ensure issue (repository=kubernetes-sigs/kueue)
>        "err": {
>          "message": "integration-unauthorized",
>          "stack": "Error: integration-unauthorized\n    at handleGotError (/usr/local/renovate/lib/util/http/github.ts:129:12)\n    at GithubHttp.handleError (/usr/local/renovate/lib/util/http/github.ts:344:11)\n    at GithubHttp.request (/usr/local/renovate/lib/util/http/http.ts:258:12)\n    at processTicksAndRejections (node:internal/process/task_queues:103:5)\n    at GithubHttp.requestJsonUnsafe (/usr/local/renovate/lib/util/http/github.ts:358:20)\n    at GithubHttp.requestJson (/usr/local/renovate/lib/util/http/http.ts:359:17)\n    at Proxy.ensureIssue (/usr/local/renovate/lib/modules/platform/github/index.ts:1452:36)\n    at ensureDependencyDashboard (/usr/local/renovate/lib/workers/repository/dependency-dashboard.ts:621:5)\n    at Object.renovateRepository (/usr/local/renovate/lib/workers/repository/index.ts:146:9)\n    at attributes.repository (/usr/local/renovate/lib/workers/global/index.ts:188:11)\n    at start (/usr/local/renovate/lib/workers/global/index.ts:173:7)\n    at /usr/local/renovate/lib/renovate.ts:19:22"
>        }

What about adding `issues: write` permission to https://github.com/kubernetes-sigs/kueue/blob/f5e53f9afff62c75ddd08bcee731c020c2c2739b/.github/workflows/update-versions-with-renovate.yaml#L13-L15?

### 2025-11-26T11:27:01Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3580870286)

Not sure I got why we should create issue.

### 2025-11-26T11:44:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3580934254)

> Not sure I got why we should create issue.

IIUC, renovate creates issue to manage dependencies: https://github.com/cilium/cilium/issues/33550

### 2025-11-26T18:56:00Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3582784698)

/assign

- 2025-11-26T18:56:04Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-11-26T19:02:53Z · @vladikkuzn referenced in PR [#7926](https://github.com/kubernetes-sigs/kueue/pull/7926)
- 2025-11-26T19:20:23Z · @k8s-ci-robot closed this (completed)

### 2025-11-27T00:45:04Z · @vladikkuzn commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3583663781)

/reopen
@mbobrovskyi @tenzen-y @mimowo can somebody from approvers pls run the action manually, so I can see if the fix actually works?

- 2025-11-27T00:45:09Z · @k8s-ci-robot reopened this
- 2025-11-27T00:45:10Z · @k8s-ci-robot (bot): @vladikkuzn: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3583663906)

### 2025-11-27T02:38:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3583986128)

I manually triggered that.

### 2025-11-27T04:27:20Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3584148735)

The same error:

```
DEBUG: Error retrieving vulnerability alerts (repository=kubernetes-sigs/kueue)
       "err": {
         "message": "integration-unauthorized",
         "stack": "Error: integration-unauthorized\n    at handleGotError (/usr/local/renovate/lib/util/http/github.ts:129:12)\n    at GithubHttp.handleError (/usr/local/renovate/lib/util/http/github.ts:344:11)\n    at GithubHttp.request (/usr/local/renovate/lib/util/http/http.ts:258:12)\n    at processTicksAndRejections (node:internal/process/task_queues:103:5)\n    at GithubHttp.requestJsonUnsafe (/usr/local/renovate/lib/util/http/github.ts:358:20)\n    at GithubHttp.requestJson (/usr/local/renovate/lib/util/http/http.ts:359:17)\n    at Proxy.getVulnerabilityAlerts (/usr/local/renovate/lib/modules/platform/github/index.ts:2077:7)\n    at detectVulnerabilityAlerts (/usr/local/renovate/lib/workers/repository/init/vulnerability.ts:65:18)\n    at initRepo (/usr/local/renovate/lib/workers/repository/init/index.ts:73:12)\n    at /usr/local/renovate/lib/workers/repository/index.ts:80:18\n    at Object.renovateRepository (/usr/local/renovate/lib/workers/repository/index.ts:54:42)\n    at attributes.repository (/usr/local/renovate/lib/workers/global/index.ts:188:11)\n    at start (/usr/local/renovate/lib/workers/global/index.ts:173:7)\n    at /usr/local/renovate/lib/renovate.ts:19:22"
       }
 WARN: Cannot access vulnerability alerts. Please ensure permissions have been granted. (repository=kubernetes-sigs/kueue)
       "url": "https://docs.renovatebot.com/configuration-options/#vulnerabilityalerts"
```

### 2025-11-27T04:27:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3584151206)

Did we install renovate APP https://docs.renovatebot.com/getting-started/installing-onboarding/?

### 2025-11-27T11:44:21Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3585419384)

It should have opened onboarding PR:

<img width="1728" height="894" alt="Image" src="https://github.com/user-attachments/assets/a38dfbe1-8ae3-42d6-956d-be90d6218ff3" />

But probably due to some permissions it didn't
Dashboard is created though: https://github.com/kubernetes-sigs/kueue/issues/7928#issuecomment-3583987230

### 2025-11-27T11:46:35Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3585427826)

> Did we install renovate APP https://docs.renovatebot.com/getting-started/installing-onboarding/?

In my fork I didn't need to install it
Maybe it's still in review, I'm not sure how to check https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3553666366

### 2025-12-02T09:30:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3601073548)

I have just experimentally triggered the installation for Kueue. I haven't got any permission error. How to check if this works now?

### 2025-12-02T09:39:09Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3601111252)

Сan you pls attach the link to the run? I don't see it here: http://github.com/kubernetes-sigs/kueue/actions/workflows/update-versions-with-renovate.yaml?query=branch%3Amain

### 2025-12-19T09:53:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3674353331)

/close
as we for now suspend working on Renovate

- 2025-12-19T09:53:22Z · @k8s-ci-robot closed this (completed)
- 2025-12-19T09:53:23Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7904#issuecomment-3674353716)
