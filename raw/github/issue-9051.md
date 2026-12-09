---
kind: issue
number: 9051
title: "ArgoCD fails to sync clusters with Kueue due to broken OpenAPI schema reference in visibility API"
url: "https://github.com/kubernetes-sigs/kueue/issues/9051"
state: closed
state_reason: completed
author: mpsanj
author_association: NONE
created: 2026-02-09T06:39:01Z
updated: 2026-05-10T15:06:23Z
closed: 2026-05-10T15:06:14Z
labels: ["kind/bug", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["mimowo", "mpsanj", "tenzen-y", "vladikkuzn"]
mentioned: ["mbobrovskyi", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #9051: ArgoCD fails to sync clusters with Kueue due to broken OpenAPI schema reference in visibility API

## Description

Hi Team,

Problem

  ArgoCD fails to load cluster state when Kueue is installed due to a broken OpenAPI schema reference in the visibility API
  (v1beta1.PendingWorkloadsSummary).

  Error Message

  Failed to load target state: failed to get cluster version for cluster "https://x.x.x.x":
  failed to get cluster info for "https://x.x.x.x": error synchronizing cache state:
  failed to load open api schema while syncing cluster cache: error getting openapi resources:
  SchemaError(sigs.k8s.io/kueue/apis/visibility/v1beta1.PendingWorkloadsSummary.items):
  unknown model in reference: "sigs.k8s.io~1kueue~1apis~1visibility~1v1beta1.PendingWorkload"

  Root Cause

  The PendingWorkloadsSummary CRD has an items field that references PendingWorkload, but the schema reference is malformed or missing from the
  OpenAPI spec. ArgoCD's schema parser fails to resolve this reference during cluster cache synchronization.

  Impact

  - ArgoCD cannot sync any applications to clusters with Kueue installed
  - Users must disable OpenAPI schema loading entirely (ARGOCD_CLUSTER_CACHE_LOAD_OPEN_API_SCHEMA=false) as a workaround
  - This workaround affects all CRDs, not just Kueue

  Environment

  - Kueue version: v0.16.0
  - Kubernetes version: 1.33.5

  Current Workaround

  Disable OpenAPI schema loading in ArgoCD:

  kubectl set env deployment/argocd-application-controller \
    -n argocd \
    ARGOCD_CLUSTER_CACHE_LOAD_OPEN_API_SCHEMA=false

  Expected Behavior

  Kueue's CRDs should have valid OpenAPI schema references that can be parsed by standard Kubernetes tooling.

  Suggested Fix

  Review and fix the OpenAPI schema definition for visibility.kueue.x-k8s.io/v1beta1 resources, specifically:
  - PendingWorkloadsSummary
  - PendingWorkload

Thank You !

## Timeline

- 2026-02-09T06:39:01Z · @mpsanj labels: added `kind/bug`

### 2026-02-09T06:43:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9051#issuecomment-3869680409)

Hi!

I think this is already fixed on the release branch and will be part of 0.16.1 this week.  

Are you able to test the release-0.16 branch or the main branch?

cc @mbobrovskyi @vladikkuzn

### 2026-02-09T06:43:19Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9051#issuecomment-3869680961)

Hi, thank you for reporting this issue. This is duplicated with https://github.com/kubernetes-sigs/kueue/issues/8873.

Please check the comment. This fix patch will be released in this week.

- 2026-05-10T07:32:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9051#issuecomment-4414737938)
- 2026-05-10T07:32:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-05-10T15:05:37Z · @vladikkuzn commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9051#issuecomment-4415602855)

/close
As duplicate of https://github.com/kubernetes-sigs/kueue/issues/8873

- 2026-05-10T15:06:14Z · @k8s-ci-robot closed this (completed)
- 2026-05-10T15:06:15Z · @k8s-ci-robot (bot): @vladikkuzn: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9051#issuecomment-4415604130)
- 2026-06-16T13:16:33Z · @mike-weiner referenced in stolostron/cluster-lifecycle-api issue [#56](https://github.com/stolostron/cluster-lifecycle-api/issues/56)
