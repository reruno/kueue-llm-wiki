---
kind: issue
number: 4433
title: "Securing APIService for Visibility Feature"
url: "https://github.com/kubernetes-sigs/kueue/issues/4433"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-02-27T14:50:59Z
updated: 2025-09-23T13:13:51Z
closed: 2025-09-23T13:13:50Z
labels: ["kind/feature", "help wanted"]
milestone: null
assignees: ["MaysaMacedo"]
participants: ["kannon92", "MaysaMacedo", "tenzen-y"]
mentioned: ["kannon92", "maysamacedo", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #4433: Securing APIService for Visibility Feature

## Description

**What would you like to be added**:
https://github.com/kubernetes-sigs/kueue/blob/main/config/components/visibility/apiservice_v1beta1.yaml

APIService skips TLS checks so we will not enable this feature for our cluster.

Kueue should provide support for securing this service using certificates.

**Why is this needed**:

For my organization, any endpoint not guarded by TLS or using insecure options is flagged as a potential security vulnerability. Since this is an optional feature we are not deploying this in our Kueue instalation. It would be a good feature to have.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-27T14:50:59Z · @kannon92 labels: added `kind/feature`
- 2025-05-28T15:16:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-2916729712)
- 2025-05-28T15:17:00Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-30T11:11:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-2922067773)

/remove-lifecycle stale

- 2025-05-30T11:11:10Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-23T16:44:58Z · @kannon92 referenced in issue [#5610](https://github.com/kubernetes-sigs/kueue/issues/5610)

### 2025-07-24T12:09:10Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-3113215586)

/help

- 2025-07-24T12:09:12Z · @k8s-ci-robot (bot): @kannon92: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there a… · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-3113215705)
- 2025-07-24T12:09:13Z · @k8s-ci-robot labels: added `help wanted`
- 2025-07-24T14:33:09Z · @kannon92 referenced in issue [#6152](https://github.com/kubernetes-sigs/kueue/issues/6152)

### 2025-08-25T19:01:56Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-3221403756)

/assign

- 2025-08-25T19:02:00Z · @k8s-ci-robot assigned @MaysaMacedo

### 2025-08-25T19:02:39Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-3221405616)

I would like to help with this issue if it's fine by everyone.

### 2025-08-26T01:57:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-3222293325)

> I would like to help with this issue if it's fine by everyone.

+1

Thank you for your help!

### 2025-08-28T13:47:47Z · @MaysaMacedo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-3233579445)

@kannon92 hello,
would you say that the following would be the requirements for this issue?

- Generate the certificate like it's done for other services https://github.com/openshift/kubernetes-sigs-kueue/blob/main/config/components/certmanager/certificate-metrics.yaml
-  Adapt `controller-manager` manifest to include the new certificate that exist in a secret as a volume
- Adapt `APIService` to include [caBundle](https://issues.redhat.com/browse/OCPNODE-3624#apiservice-apiregistration-k8s-io-v1) from the certificate generated in the secret https://cert-manager.io/docs/concepts/ca-injector/
- Adapt helm related charts

### 2025-08-28T13:49:58Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-3233588063)

That sounds like a good plan.

@tenzen-y @mimowo should we include e2e test relying on Cert Manager for this also?

### 2025-08-28T13:50:28Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-3233589839)

I would also add a bullet point for Helm related charts also.

- 2025-09-15T19:48:57Z · @kannon92 referenced in PR [#6798](https://github.com/kubernetes-sigs/kueue/pull/6798)

### 2025-09-23T13:13:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-3323968233)

This was reached by https://github.com/kubernetes-sigs/kueue/pull/6798
@MaysaMacedo Thanks!
/close

- 2025-09-23T13:13:50Z · @k8s-ci-robot closed this (completed)
- 2025-09-23T13:13:51Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4433#issuecomment-3323968674)
