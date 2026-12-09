---
kind: issue
number: 9109
title: "Releasing the promote_pull.sh fails"
url: "https://github.com/kubernetes-sigs/kueue/issues/9109"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-11T09:10:23Z
updated: 2026-03-02T09:28:14Z
closed: 2026-03-02T09:28:14Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: ["gabesaba", "mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9617]
reactions: 0
comments: 2
---

# Issue #9109: Releasing the promote_pull.sh fails

## Description

**What happened**:
Doing 0.16.1 patch release

```
GITHUB_USER=mimowo KUBERNETES_K8S_IO_PATH=../../k8s.io/k8s.io KUBERNETES_REPOS_PATH=../../k8s.io ./hack/releasing/promote_pull.sh v0.16.1
```

```
+++ I'm about to do the following to push to GitHub (and I'm assuming origin is your personal fork):

  git push origin kueue-promote-0.16-1770800919:kueue-promote-0.16

+++ Proceed (anything other than 'y' aborts it)? [y/N] y
Enumerating objects: 11, done.
Counting objects: 100% (11/11), done.
Delta compression using up to 64 threads
Compressing objects: 100% (6/6), done.
Writing objects: 100% (6/6), 921 bytes | 921.00 KiB/s, done.
Total 6 (delta 3), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (3/3), completed with 3 local objects.
To https://github.com/mimowo/k8s.io.git
 + da59e3a0b...99c7cfe67 kueue-promote-0.16-1770800919 -> kueue-promote-0.16 (forced update)

+++ Creating a pull request on GitHub repo kubernetes/k8s at mimowo:kueue-promote-0.16 for main
GraphQL: Could not resolve to a Repository with the name 'kubernetes/k8s'. (repository)

+++ Returning to the main branch.
!!! Deleting branch kueue-promote-0.16-1770800919.
```

**What you expected to happen**:
no failure

## Timeline

- 2026-02-11T09:10:24Z · @mimowo labels: added `kind/bug`

### 2026-02-11T09:11:10Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9109#issuecomment-3883176285)

I thik this part looks wrong, probably some regex is wrong: `'kubernetes/k8s'. (repository)`, it should be `kubernetes/k8s.io`.

cc @mbobrovskyi @gabesaba @tenzen-y

### 2026-03-02T08:11:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9109#issuecomment-3982814436)

/assign

- 2026-03-02T08:11:43Z · @k8s-ci-robot assigned @mimowo
- 2026-03-02T08:14:13Z · @mimowo referenced in PR [#9617](https://github.com/kubernetes-sigs/kueue/pull/9617)
- 2026-03-02T09:28:14Z · @k8s-ci-robot closed this (completed)
