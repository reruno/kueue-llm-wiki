---
kind: issue
number: 8638
title: "Kueue: e2e tests hang on macOS due to incompatible Bash parameter"
url: "https://github.com/kubernetes-sigs/kueue/issues/8638"
state: closed
state_reason: completed
author: "anahas-redhat"
author_association: MEMBER
created: 2026-01-16T15:17:19Z
updated: 2026-01-16T16:13:19Z
closed: 2026-01-16T16:13:19Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["anahas-redhat", "mbobrovskyi", "sohankunkerkar"]
mentioned: ["anahas-redhat", "mykysha", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8639]
reactions: 0
comments: 5
---

# Issue #8638: Kueue: e2e tests hang on macOS due to incompatible Bash parameter

## Description

**What happened**:
When trying to run e2e tests on MacOS, execution gets stuck.

**What you expected to happen**:
Execution should end successfully.

**How to reproduce it (as minimally and precisely as possible)**:
I'm following the steps provided [here](https://kueue.sigs.k8s.io/docs/contribution_guidelines/testing/#running-e2e-tests-using-custom-build).
1. Run `make kind-image-build`
2. Run `make test-e2e`

**Actual behavior:**
After running step 2, execution gets stuck on step "_namespace/kueue-system serverside-applied_". It keeps in this state for hours, until user manually stops it. 

**Anything else we need to know?**:
After debugging, it was discovered that execution stops at this code point: https://github.com/kubernetes-sigs/kueue/blob/main/hack/e2e-common.sh#L360

On local tests, if we change this line from:
`build_output=${build_output//kueue-system/$KUEUE_NAMESPACE}`
to:
`build_output=$(echo "$build_output" | sed "s/kueue-system/$KUEUE_NAMESPACE/g")`
an execute the steps again, execution finishes successfully.

Looking at a PR from last year, it was checked that in the past the command used to be `build_output=$(echo "$build_output" | sed "s/kueue-system/$KUEUE_NAMESPACE/g")`. I'm not sure why it changed but, it would be good if we could add it back so execution on MacOS passes again.

[log.txt](https://github.com/user-attachments/files/24674760/log.txt)

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`): 
ProductName:            macOS (m1)
ProductVersion:         26.2
BuildVersion:           25C56
- Kernel (e.g. `uname -a`): 
Darwin Kernel Version 25.2.0
- Install tools:
- Others:

## Timeline

- 2026-01-16T15:17:20Z · @anahas-redhat labels: added `kind/bug`

### 2026-01-16T15:28:05Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8638#issuecomment-3760592247)

Hmm, we already fixed this with @mykysha in #5838.

### 2026-01-16T15:29:23Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8638#issuecomment-3760598085)

I see. It was reverted by this PR #7772. Actually, I don't know why.

cc: @sohankunkerkar

- 2026-01-16T15:39:26Z · @mbobrovskyi referenced in PR [#8639](https://github.com/kubernetes-sigs/kueue/pull/8639)

### 2026-01-16T15:40:09Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8638#issuecomment-3760653872)

/assign

- 2026-01-16T15:40:11Z · @k8s-ci-robot assigned @mbobrovskyi

### 2026-01-16T15:40:31Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8638#issuecomment-3760655638)

@anahas-redhat Thanks for catching that!

### 2026-01-16T15:47:39Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8638#issuecomment-3760688340)

>I see. It was reverted by this PR https://github.com/kubernetes-sigs/kueue/pull/7772. Actually, I don't know why.

Actually, I didn’t realize that since my local machine uses Linux, but yeah, that should be reverted.

- 2026-01-16T16:13:19Z · @k8s-ci-robot closed this (completed)
- 2026-10-30T12:55:45Z · @anahas-redhat referenced in kubernetes/org issue [#6773](https://github.com/kubernetes/org/issues/6773)
