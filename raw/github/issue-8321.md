---
kind: issue
number: 8321
title: "Removing priority class is disallowed even for suspended workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/8321"
state: closed
state_reason: not_planned
author: olekzabl
author_association: MEMBER
created: 2025-12-18T10:58:33Z
updated: 2025-12-18T16:23:25Z
closed: 2025-12-18T15:14:49Z
labels: ["kind/bug"]
milestone: null
assignees: ["olekzabl"]
participants: ["mimowo", "olekzabl"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #8321: Removing priority class is disallowed even for suspended workloads

## Description

Kueue version: 0.15.0

Currently, priority class labels for workloads can be:

* _changed_ (from non-empty to another non-empty) - for any workloads
* _added_ (from empty to non-empty) - for suspended workloads
  (TBH I don't know why such restriction - but for now I'd assume it's intended)
* _removed_ (from non-empty to empty) - **never**
  (which I guess is not intended, and should work analogous as adding).

This is due to this validation logic:

https://github.com/kubernetes-sigs/kueue/blob/b29f1b3a14194b70681524d9cc0a6ca2b3dfc86e/pkg/controller/jobframework/validation.go#L168-L170

`&&` and `||` have equal precedence, left binding, so the key expression parses as

```
(!isSuspended && IsWorkloadPriorityClassNameEmpty(oldObj)) || IsWorkloadPriorityClassNameEmpty(newObj)
```

while I guess the intended (and symmetric) behavior would be

```
!isSuspended && (IsWorkloadPriorityClassNameEmpty(oldObj) || IsWorkloadPriorityClassNameEmpty(newObj))
```

which would require explicit parentheses.

Real repro: see [this script](https://github.com/olekzabl/kueue/blob/repro-8321/hack/bug-repro/remove-wpc.sh) (and its [output](https://github.com/olekzabl/kueue/blob/repro-8321/hack/bug-repro/remove-wpc.out.txt)).

## Timeline

- 2025-12-18T10:58:34Z · @olekzabl labels: added `kind/bug`
- 2025-12-18T11:01:55Z · @olekzabl referenced in issue [#8320](https://github.com/kubernetes-sigs/kueue/issues/8320)

### 2025-12-18T13:33:24Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8321#issuecomment-3670319393)

/assign

- 2025-12-18T13:33:26Z · @k8s-ci-robot assigned @olekzabl
- 2025-12-18T13:45:24Z · @olekzabl referenced in PR [#8330](https://github.com/kubernetes-sigs/kueue/pull/8330)
- 2025-12-18T13:51:15Z · @olekzabl referenced in PR [#8332](https://github.com/kubernetes-sigs/kueue/pull/8332)

### 2025-12-18T15:12:26Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8321#issuecomment-3670787474)

Ohh, I realized this is intended behavior, introduced in #5241.

Then, the only action here is to make code a bit less confusing. I'll make the current parenthesing explicit.

### 2025-12-18T15:14:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8321#issuecomment-3670794754)

And it would be good to include unit test or integration, so that we don't need to wait until e2e testing level to realize that.

- 2025-12-18T15:14:50Z · @olekzabl closed this (not_planned)

### 2025-12-18T15:16:14Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8321#issuecomment-3670803100)

> And it would be good to include unit test or integration, so that we don't need to wait until e2e testing level to realize that.

Unit tests for this already existed.
TBH I just assumed they were "current-implementation-driven", my bad.
Only seeing an e2e test specifically for this raised an alert for me that it may be intended.

- 2025-12-18T15:52:23Z · @olekzabl referenced in PR [#8334](https://github.com/kubernetes-sigs/kueue/pull/8334)

### 2025-12-18T15:53:24Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8321#issuecomment-3670953207)

Another thing I'd like to improve is the error message. Currently it says `field is immutable` which is false, and confusing.

See #8334 for the fix.
