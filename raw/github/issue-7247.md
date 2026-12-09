---
kind: issue
number: 7247
title: "v1beta2: Drop APIs deprecated for long"
url: "https://github.com/kubernetes-sigs/kueue/issues/7247"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-13T13:03:04Z
updated: 2025-11-04T09:38:40Z
closed: 2025-11-04T09:38:39Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["nerdeveloper"]
participants: ["mimowo", "nerdeveloper"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #7247: v1beta2: Drop APIs deprecated for long

## Description

**What would you like to be cleaned**:

- [x] [Queue-name annotation](https://github.com/kubernetes-sigs/kueue/blob/baf4c2392c60c13780b554d375c8fdb87c1d2f59/pkg/controller/constants/constants.go#L29-L32) [DEPRECATED SINCE 0.3 at least, we use label now]
- [x] [QueueVisibility](https://github.com/kubernetes-sigs/kueue/blob/baf4c2392c60c13780b554d375c8fdb87c1d2f59/apis/config/v1beta1/configuration_types.go#L85-L90) API [DEPRECATED FOR LONG, implementation already dropped]
- [x] [retryDelayMinutes](https://github.com/kubernetes-sigs/kueue/blob/baf4c2392c60c13780b554d375c8fdb87c1d2f59/apis/kueue/v1beta1/admissioncheck_types.go#L55-L61) from the AdmissionCheck API [DEPRECATED FOR LONG, no impl]
- [x] [PodIntegrationOptions](https://github.com/kubernetes-sigs/kueue/blob/baf4c2392c60c13780b554d375c8fdb87c1d2f59/apis/config/v1beta1/configuration_types.go#L415-L419) [DEPRECATED SINCE 0.11]

**Why is this needed**:

To cleanup the API before reaching v1beta2.

## Timeline

- 2025-10-13T13:03:05Z · @mimowo labels: added `kind/cleanup`
- 2025-10-13T13:04:36Z · @mimowo changed the title from "Drop APIs deprecated for long before v1beta2"

### 2025-10-14T20:21:15Z · @nerdeveloper commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7247#issuecomment-3403483210)

/assign

- 2025-10-14T20:21:17Z · @k8s-ci-robot assigned @nerdeveloper

### 2025-10-14T20:21:42Z · @nerdeveloper commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7247#issuecomment-3403485005)

I would like to work on this if that’s okay

### 2025-10-15T07:34:01Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7247#issuecomment-3404980593)

Yes, that is great. Let's review the work TODO:
- for "Queue-name annotation" I think you could just submit a PR
- for QueueVisibility  and retryDelayMinutes they are part of the schema so require v1beta2 to be put
- PodIntegrationOptions you could already submit a PR to drop the logic, but not API. In the follow up PR we would drop the API once we have v1beta2. Here I would also like to update the documentation to clearly mention that the feature is no longer supported, and recommend users moving to the "managedJobsNamespaceSelector"

You can also consider related issue https://github.com/kubernetes-sigs/kueue/issues/6777. In the first PR we will just deprecate the field.

- 2025-10-20T07:57:52Z · @bobsongplus referenced in PR [#7319](https://github.com/kubernetes-sigs/kueue/pull/7319)

### 2025-10-24T14:53:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7247#issuecomment-3443586794)

The first one is done with https://github.com/kubernetes-sigs/kueue/pull/7271

- 2025-10-27T02:48:19Z · @nerdeveloper referenced in PR [#7391](https://github.com/kubernetes-sigs/kueue/pull/7391)
- 2025-10-27T11:16:29Z · @nerdeveloper referenced in PR [#7404](https://github.com/kubernetes-sigs/kueue/pull/7404)
- 2025-10-27T11:45:35Z · @nerdeveloper referenced in PR [#7406](https://github.com/kubernetes-sigs/kueue/pull/7406)
- 2025-10-27T11:49:27Z · @nerdeveloper referenced in PR [#7407](https://github.com/kubernetes-sigs/kueue/pull/7407)
- 2025-10-28T10:01:27Z · @bobsongplus referenced in PR [#7417](https://github.com/kubernetes-sigs/kueue/pull/7417)
- 2025-10-30T13:12:02Z · @mbobrovskyi referenced in PR [#7449](https://github.com/kubernetes-sigs/kueue/pull/7449)

### 2025-10-31T14:37:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7247#issuecomment-3473376210)

I just marked QueueVisibility and retryDelayMinutes completed based on the PRs: 
- https://github.com/kubernetes-sigs/kueue/pull/7319 and https://github.com/kubernetes-sigs/kueue/pull/7447
- https://github.com/kubernetes-sigs/kueue/pull/7407

### 2025-11-04T09:38:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7247#issuecomment-3484909357)

/close
The last one is done in https://github.com/kubernetes-sigs/kueue/pull/7406

- 2025-11-04T09:38:39Z · @k8s-ci-robot closed this (completed)
- 2025-11-04T09:38:40Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7247#issuecomment-3484909667)
