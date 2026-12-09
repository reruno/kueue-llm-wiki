---
kind: issue
number: 5216
title: "Expose a fast makefiile goal for only code generation from api"
url: "https://github.com/kubernetes-sigs/kueue/issues/5216"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-09T10:35:15Z
updated: 2025-05-29T15:16:19Z
closed: 2025-05-29T15:16:19Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo"]
mentioned: ["mbobrovskyi", "mszadkow", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5412]
reactions: 0
comments: 2
---

# Issue #5216: Expose a fast makefiile goal for only code generation from api

## Description

**What would you like to be added**:

To quickly generate code from api changes.

I would suggest to either introduce `make generate-code` or move apiref generation to another goal, like make generate-all.

**Why is this needed**:

For fast development, the bare minimum to be able to run unit and integration tests. 

Currently we have `make generate`, but:
- it is slow, because it does also refererence generation and kueuectl
- it fails even if the api is correct, just because the code does not compile

The apiref is regenerated less often typically, only before push to CI.

## Timeline

- 2025-05-09T10:35:17Z · @mimowo labels: added `kind/feature`

### 2025-05-09T10:36:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5216#issuecomment-2866049761)

cc @PBundyra @mbobrovskyi @mszadkow 
wdyt? I workaround this locally but removing the api-ref generation and docs generation from make generate.

- 2025-05-09T10:36:28Z · @mimowo changed the title from "Expose a fast makefiile goal for code generation from api"

### 2025-05-09T12:27:22Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5216#issuecomment-2866361722)

Yes please!

- 2025-05-29T14:53:03Z · @mbobrovskyi referenced in PR [#5412](https://github.com/kubernetes-sigs/kueue/pull/5412)
- 2025-05-29T15:16:19Z · @k8s-ci-robot closed this (completed)
