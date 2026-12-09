---
kind: issue
number: 5842
title: "Localization: support Chinese for Kueue website"
url: "https://github.com/kubernetes-sigs/kueue/issues/5842"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-02T10:23:30Z
updated: 2025-10-06T16:14:44Z
closed: 2025-10-06T16:14:43Z
labels: ["kind/documentation", "area/localization", "language/zh"]
milestone: null
assignees: []
participants: ["mimowo", "samzong", "tenzen-y", "windsonsea"]
mentioned: ["ls-2018", "mimowo", "my-git9", "samzong", "tenzen-y", "windsonsea"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 22
---

# Issue #5842: Localization: support Chinese for Kueue website

## Description

An issue to track the recent effort to translate the Kueue documentation into Chinese.

Most relevant PRs so far:
- https://github.com/kubernetes-sigs/kueue/pull/5784

Cherry-pick of the PRs so far:
- https://github.com/kubernetes-sigs/kueue/pull/5825

## Timeline

- 2025-07-02T10:23:38Z · @mimowo changed the title from "Documentation: support Mandarin for Kueue website"

### 2025-07-02T10:25:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027313941)

/kind localization
cc @samzong @my-git9 @windsonsea 
I open the issue to track the progress, feel free to reference PRs as "Part of" in the description so that we can track them easier.
cc @tenzen-y

- 2025-07-02T10:25:18Z · @k8s-ci-robot (bot): @mimowo: The label(s) `kind/localization` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027314102)

### 2025-07-02T10:26:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027317466)

/label localization

- 2025-07-02T10:26:30Z · @k8s-ci-robot (bot): @mimowo: The label(s) `/label localization` cannot be applied. These labels are supported: `api-review, tide/merge-method-merge, tide/merge-method-rebase, tide/merge-method-squash, team/katacoda, refactor, ci-short, ci-extended, ci-full`.… · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027317655)

### 2025-07-02T10:29:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027325954)

/kind localization

- 2025-07-02T10:29:28Z · @k8s-ci-robot labels: added `kind/localization`

### 2025-07-02T10:30:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027327673)

@tenzen-y I'm proposing to add the localization kind to track the PRs, wdyt?

- 2025-07-02T10:31:42Z · @mimowo referenced in PR [#5829](https://github.com/kubernetes-sigs/kueue/pull/5829)
- 2025-07-02T10:31:46Z · @mimowo referenced in PR [#5835](https://github.com/kubernetes-sigs/kueue/pull/5835)
- 2025-07-02T10:31:51Z · @mimowo referenced in PR [#5799](https://github.com/kubernetes-sigs/kueue/pull/5799)
- 2025-07-02T10:31:55Z · @mimowo referenced in PR [#5797](https://github.com/kubernetes-sigs/kueue/pull/5797)

### 2025-07-02T10:37:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027348909)

@mimowo I would like to use the same labels with k/website.

- [area/localization](https://github.com/kubernetes/website/labels/area%2Flocalization)
- [language/zh](https://github.com/kubernetes/website/labels/language%2Fzh)

### 2025-07-02T10:44:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027370817)

The localizations issue / PR must have `kind/documentation`, `area/localization`, and `language/xxx`.

### 2025-07-02T10:45:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027371390)

> [@mimowo](https://github.com/mimowo) I would like to use the same labels with k/website.

+1, sg

### 2025-07-02T10:45:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027372517)

/kind documentation
/area localization
/language zh

- 2025-07-02T10:45:34Z · @k8s-ci-robot labels: added `kind/documentation`
- 2025-07-02T10:45:35Z · @k8s-ci-robot (bot): @mimowo: The label(s) `area/localization, language/zh` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027372712)
- 2025-07-02T10:50:16Z · @mimowo changed the title from "Localization: support Mandarin for Kueue website"

### 2025-07-02T10:50:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027388828)

/area localization
/language zh

- 2025-07-02T10:50:26Z · @k8s-ci-robot labels: added `area/localization`, `language/zh`

### 2025-07-02T10:51:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3027393815)

/remove-kind localization

- 2025-07-02T10:51:55Z · @k8s-ci-robot labels: removed `kind/localization`
- 2025-07-02T11:07:04Z · @mimowo referenced in PR [#5839](https://github.com/kubernetes-sigs/kueue/pull/5839)

### 2025-07-02T16:29:44Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3028504306)

I agree that following k/website is a very good practice, which also helps to set a good example for other SIGs.

And most contributors start with k/website, so it is a natural transition for them rather than a new learning cost.

And show we add a worflow Automatically add language labels? like PR Title start with lang-code ?

### 2025-07-03T00:29:14Z · @windsonsea commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3029840861)

Cool, adding labels (`area/localization`, `language/zh`) is a normal way to track.

- 2025-07-28T13:12:49Z · @andreyvelich referenced in kubeflow/website PR [#4094](https://github.com/kubeflow/website/pull/4094)
- 2025-10-01T10:01:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3355597670)
- 2025-10-01T10:02:00Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-01T10:07:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3355615344)

/remove-lifecycle

### 2025-10-01T10:07:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3355616887)

/remove-lifecycle stale

- 2025-10-01T10:07:24Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-10-01T11:04:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3355814296)

@samzong @my-git9 @windsonsea @ls-2018 
Thank you for the effort!

It looks like most of the pages are translated by now, so I'm wondering if it is time to close the issue and move to "maintenance" mode for the translation, wdyt?

### 2025-10-06T16:10:50Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3372542036)

@mimowo Agree👍, maintenance mode sounds perfect.

### 2025-10-06T16:14:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3372566041)

Thank you @samzong , sgtm, I'm closing the issue then as most of the work looks done.

Still, whenever you folks find some pages missing translation or out-of-sync, then feel free to contribute. 
/close

- 2025-10-06T16:14:43Z · @k8s-ci-robot closed this (completed)
- 2025-10-06T16:14:44Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5842#issuecomment-3372566768)
