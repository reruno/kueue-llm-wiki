---
kind: issue
number: 1007
title: "Organize tasks under personas"
url: "https://github.com/kubernetes-sigs/kueue/issues/1007"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-07-21T14:34:15Z
updated: 2023-08-29T18:11:23Z
closed: 2023-08-29T18:11:23Z
labels: ["kind/feature", "kind/documentation"]
milestone: null
assignees: []
participants: ["alculquicondor"]
mentioned: ["alizaidis", "moficodes"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1076]
reactions: 0
comments: 1
---

# Issue #1007: Organize tasks under personas

## Description

**What would you like to be added**:

/kind documentation

Organize the tasks documentation under 3 personas. Maybe this can be implemented using [hugo taxonomies](https://gohugo.io/content-management/taxonomies/)

- Application Developer (previously known as Batch User)
- Batch Ops (previously known as Batch Admin)
- Platform Developer (new)

Caveats:
- In smaller organisations, Batch Ops and Platform developer could be the same person/team.
- Some tasks might apply to more than one persona. For example, an application developer might want to run their jobs through python. Whereas the platform developer might want to develop some tools for Kueue using python as well. Here is where tags could help to list one tutorial under multiple personas.

**Why is this needed**:

As the number of tasks grows, it's useful to have some separation.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-21T14:34:15Z · @alculquicondor labels: added `kind/feature`
- 2023-07-21T14:34:17Z · @k8s-ci-robot labels: added `kind/documentation`

### 2023-07-21T14:34:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1007#issuecomment-1645692544)

cc @moficodes @alizaidis

- 2023-07-21T14:36:11Z · @alculquicondor referenced in PR [#1003](https://github.com/kubernetes-sigs/kueue/pull/1003)
- 2023-07-28T12:24:42Z · @alculquicondor referenced in PR [#1022](https://github.com/kubernetes-sigs/kueue/pull/1022)
- 2023-07-28T12:27:38Z · @alculquicondor referenced in PR [#1016](https://github.com/kubernetes-sigs/kueue/pull/1016)
- 2023-08-22T00:02:32Z · @BinL233 referenced in PR [#1076](https://github.com/kubernetes-sigs/kueue/pull/1076)
- 2023-08-29T18:11:23Z · @k8s-ci-robot closed this (completed)
