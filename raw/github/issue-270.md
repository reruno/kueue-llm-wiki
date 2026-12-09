---
kind: issue
number: 270
title: "Make internal cert parameters configurable via component config"
url: "https://github.com/kubernetes-sigs/kueue/issues/270"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-06-07T06:58:03Z
updated: 2022-09-09T16:35:21Z
closed: 2022-09-09T14:47:25Z
labels: ["kind/feature", "help wanted", "priority/important-longterm"]
milestone: null
assignees: ["tenzen-y"]
participants: ["ahg-g", "alculquicondor", "kerthcet", "tenzen-y"]
mentioned: ["alculquicondor", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: [362]
reactions: 0
comments: 21
---

# Issue #270: Make internal cert parameters configurable via component config

## Description

**What would you like to be added**:
Make parameters configurable

**Why is this needed**:
refer to https://github.com/kubernetes-sigs/kueue/pull/265/files#r890449020
**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-06-07T06:58:03Z · @kerthcet labels: added `kind/feature`
- 2022-06-07T07:05:43Z · @kerthcet referenced in PR [#265](https://github.com/kubernetes-sigs/kueue/pull/265)
- 2022-06-07T07:07:11Z · @kerthcet changed the title from "Add internal cert configurations via component config"

### 2022-08-11T20:57:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1212485374)

I'm ok leaving this for 0.3.0 if you don't have time for this @kerthcet

Otherwise, we can open it up to other contributors?

### 2022-08-12T08:52:26Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1212882553)

Yes, I didn't assign to myself. 
/help

- 2022-08-12T08:52:27Z · @k8s-ci-robot (bot): @kerthcet: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there a… · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1212882581)
- 2022-08-12T08:52:28Z · @k8s-ci-robot labels: added `help wanted`

### 2022-08-12T08:53:16Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1212883249)

/priority important-longterm

- 2022-08-12T08:53:18Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2022-08-28T17:38:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1229515919)

@kerthcet @alculquicondor Hi.
I'm interested in this issue. Can I take this?

### 2022-08-29T00:40:09Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1229603085)

> @kerthcet @alculquicondor Hi.
> 
> I'm interested in this issue. Can I take this?
> 
> 

Thanks, plz go ahead.

### 2022-08-29T01:36:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1229638448)

@kerthcet Thanks for your response.
I think that we can extend the `config.kueue.x-k8s.io` API such as the following patterns:

- A

```diff
type Configuration struct {
...
    EnableInternalCertManagement *bool `json:"enableInternalCertManagement,omitempty"`

+   InternalCertManagementServiceName string `json:"internalCertManagementServiceName"`

+   InternalCertManagementSecretName string `json:"internalCertManagementSecretName"`
}
```
- B

```diff
type Configuration struct {
...
    EnableInternalCertManagement *bool `json:"enableInternalCertManagement,omitempty"`

+   InternalCertManagementConfig InternalCertManagementConfig `json:"internalCertManagementConfig"`
}

+type InternalCertManagementConfig struct {
+    ServiceName string `json:"internalCertManagementServiceName"`

+    SecretName string `json:"internalCertManagementSecretName"`
}
```

- C

```diff
type Configuration struct {
...
-   EnableInternalCertManagement *bool `json:"enableInternalCertManagement,omitempty"`

+   InternalCertManagement InternalCertManagement `json:"internalCertManagement"`
}

+type InternalCertManagement struct {
+   Enable *bool `json:"enable"`

+   ServiceName string `json:"internalCertManagementServiceName"`

+   SecretName string `json:"internalCertManagementSecretName"`
}
```

What do you assume API structure?

### 2022-08-29T01:36:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1229638613)

/assign

- 2022-08-29T01:36:51Z · @k8s-ci-robot assigned @tenzen-y

### 2022-08-29T13:34:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1230315567)

I like C.... although that means that we need to bump the API version to v1alpha2. That's fine. The API is alpha.

### 2022-08-29T13:47:03Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1230332711)

Agree, C is better.

### 2022-08-29T14:46:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1230415162)

Thanks for your comments. I think so too.
Do we remove the old API (v1alph1)? Or keep it?

### 2022-08-29T14:57:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1230428016)

Remove it. But please add a release note in the CHANGELOG folder (in a new file for 0.3)

### 2022-08-29T14:58:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1230430625)

> please add a release note in the CHANGELOG folder

It makes sense.

- 2022-08-29T20:04:51Z · @tenzen-y referenced in PR [#362](https://github.com/kubernetes-sigs/kueue/pull/362)

### 2022-09-08T21:35:46Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1241258170)

Late question, why do we need to make them configurable, do we really expect admins to change them?

### 2022-09-08T21:52:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1241271095)

It's an extreme case, but some people might need to. For example, to install kueue in their own namespace, instead of asking an admin to install it. Although with cluster-scoped resources, they might still not have the permissions.

### 2022-09-08T21:52:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1241271838)

But more generally, the container shouldn't make assumptions about in which namespace it is running.

### 2022-09-08T21:56:47Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1241275188)

The namespace is fine to make it configurable, I was mostly referring to the other parameters (service names and such). I am not against it in principle, I just hope we don't clutter the component config API.

### 2022-09-09T05:36:29Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1241518085)

I'm ok with this since we defined these fields in an embedded struct `InternalCertManagement`. If people is really interest with these configurations, he/she can visit this struct. Or just ignore it.

- 2022-09-09T14:47:25Z · @k8s-ci-robot closed this (completed)

### 2022-09-09T15:59:09Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1242159093)

General suggestion: I would be more conservative moving forward and expose new configs mostly when there is an explicit ask and a valid use case to keep a lean and simple to configure controller. 

Assuming that admins can just ignore those extra configs is not a good UX, if it is exposed, then we are saying that admins should consider configuring it.

### 2022-09-09T16:25:07Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1242190781)

Sorry for that. We haven't release a new version yet, we can still do something. So do you mean configuring them via CLI flags? I mean `ServiceName` and `SecretName `

### 2022-09-09T16:35:21Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/270#issuecomment-1242202548)

I wouldn't change anything now, just a general advise on how to look at CC moving forward.
