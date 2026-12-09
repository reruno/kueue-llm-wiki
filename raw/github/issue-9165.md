---
kind: issue
number: 9165
title: "v1 API: Restructure resources field in Configuration API"
url: "https://github.com/kubernetes-sigs/kueue/issues/9165"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-02-12T13:14:45Z
updated: 2026-02-27T02:04:23Z
closed: 2026-02-27T02:04:23Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kannon92", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #9165: v1 API: Restructure resources field in Configuration API

## Description

**What would you like to be added**:

We would like to investigate the new `resources` field structure for v1 API in the following

(a. 

```yaml
resources:
  excludeByPrefixes: []
  includeByPrefixes: []
```

(b. 

```yaml
resources:
  prefixes:
    // These are mutually exclusive
    excludes: []
    includes: []
```

https://github.com/kubernetes-sigs/kueue/blob/a16f48cbee72f7c629796706d689f183acd84180/apis/config/v1beta2/configuration_types.go#L458-L470

**Why is this needed**:

Making the Configuration API more understandable for limitations.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-02-12T13:14:46Z · @tenzen-y labels: added `kind/feature`
- 2026-02-12T13:16:46Z · @tenzen-y referenced in PR [#8396](https://github.com/kubernetes-sigs/kueue/pull/8396)

### 2026-02-13T19:11:52Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9165#issuecomment-3898912615)

Based on the discussion in https://github.com/kubernetes-sigs/kueue/pull/8396,

I'm not sure we need to restructure this.

The main option may be to deprecate `excludeResourcePrefixes` in place for the KEP in #8396.

### 2026-02-27T02:04:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9165#issuecomment-3970292831)

> Based on the discussion in [#8396](https://github.com/kubernetes-sigs/kueue/pull/8396),
> 
> I'm not sure we need to restructure this.
> 
> The main option may be to deprecate `excludeResourcePrefixes` in place for the KEP in [#8396](https://github.com/kubernetes-sigs/kueue/pull/8396).

Yeah, that's right. We changed the API design.
So, this is no longer a valid request. Let me close this one.
/close

- 2026-02-27T02:04:23Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9165#issuecomment-3970293051)
- 2026-02-27T02:04:23Z · @k8s-ci-robot closed this (completed)
