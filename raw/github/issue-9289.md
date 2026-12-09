---
kind: issue
number: 9289
title: "MultiKueue development setup relies on `MultiKueueAllowInsecureKubeconfigs`"
url: "https://github.com/kubernetes-sigs/kueue/issues/9289"
state: closed
state_reason: completed
author: kshalot
author_association: MEMBER
created: 2026-02-16T13:38:14Z
updated: 2026-02-17T12:45:06Z
closed: 2026-02-17T12:45:06Z
labels: ["priority/important-soon", "kind/cleanup", "area/multikueue"]
milestone: null
assignees: []
participants: ["IrvingMg", "kannon92", "kshalot", "mimowo", "mszadkow"]
mentioned: ["irvingmg", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9312]
reactions: 3
comments: 13
---

# Issue #9289: MultiKueue development setup relies on `MultiKueueAllowInsecureKubeconfigs`

## Description

**What would you like to be cleaned**:

The MultiKueue development configuration seems to rely on the `MultiKueueAllowInsecureKubeconfigs` feature gate being active. This is because the generated Kubeconfig is using `insecure-skip-verify-tls`:
https://github.com/kubernetes-sigs/kueue/blob/79fcc7335cc48b19caa0eb77626f30e002f93afd/site/static/examples/multikueue/dev/setup-kind-multikueue-tas.sh#L163

The removal of this flag would break this setup.

I'm not sure whether the e2e tests for MultiKueue rely on this configuration option. Either they need to be aligned as well or they can serve as an example of how to set up the TLS for the Kind deployment.

**Why is this needed**:

The `MultiKueueAllowInsecureKubeconfigs` feature gate is set to be removed in `0.17.0`:
https://github.com/kubernetes-sigs/kueue/blob/79fcc7335cc48b19caa0eb77626f30e002f93afd/pkg/features/kube_features.go#L191

## Timeline

- 2026-02-16T13:38:15Z · @kshalot labels: added `kind/cleanup`

### 2026-02-16T13:38:24Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3908552323)

/priority important-soon
/area multikueue

- 2026-02-16T13:38:26Z · @k8s-ci-robot labels: added `priority/important-soon`, `area/multikueue`

### 2026-02-16T13:45:45Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3908583701)

Thank you for reporting that. 

> I'm not sure whether the e2e tests for MultiKueue rely on this configuration option. Either they need to be aligned as well or they can serve as an example of how to set up the TLS for the Kind deployment.

Yeah, I cannot recall why MultiKueue e2e tests use this flag - we should not need to do that. Maybe @mszadkow can recall that? I suppose it might be because for tests we self-sign the certificates, and maybe this is considered insecure? I think this is something where we could consider relaxing our expectations / verification.

### 2026-02-16T13:46:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3908588526)

For now this effectively blocks dropping the FG which is anti-pattern.

- 2026-02-16T13:53:08Z · @kannon92 referenced in issue [#8855](https://github.com/kubernetes-sigs/kueue/issues/8855)

### 2026-02-16T15:01:47Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3908956022)

> Yeah, I cannot recall why MultiKueue e2e tests use this flag - we should not need to do that.

I don't think this flag is used in e2e tests (I did a [quick search](https://github.com/search?q=repo%3Akubernetes-sigs%2Fkueue%20MultiKueueAllowInsecureKubeconfigs&type=code)). From what I can see, the kubeconfigs generated for the e2e tests do not have `insecure-skip-verify-tls`:
https://github.com/kubernetes-sigs/kueue/blob/afe666df7d41600f8c6e8a939c225bae3bd5a510/test/util/multikueue.go#L168-L171

The dev setup is not setting the CA data at all so tweaking this **could** solve the issue:
https://github.com/kubernetes-sigs/kueue/blob/79fcc7335cc48b19caa0eb77626f30e002f93afd/site/static/examples/multikueue/dev/setup-kind-multikueue-tas.sh#L161-L165

So potentially this wouldn't block the removal of the gate, if it's a simple fix.

### 2026-02-16T16:18:54Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3909352295)

Yes, this is not being used in e2e tests, I also checked.
We did that one for backward-compatibility for user that didn't adapt their config yet.
However we recommend to use this for MultiKueue and TAS setup  - https://github.com/kubernetes-sigs/kueue/blob/main/site/static/examples/multikueue/dev/setup-kind-multikueue-tas.sh
But I believe it's just to simplify the configuration, we might want to update that with TLS and we can drop this flag completely.

### 2026-02-16T16:26:09Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3909398609)

/cc @IrvingMg is that correct?

### 2026-02-16T16:34:48Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3909468212)

I guess the best path forward is for someone to try making the changes (prototype) and we will see if we are missing something or not.

### 2026-02-16T16:49:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3909533237)

I think the key question is: are the KubeConfigs we generate for MultiKueue dev setup passing validation when `MultiKueueAllowInsecureKubeconfigs=false`. 

If they pass the validation, then I'm pretty sure dropping the FG should be easy, we just need to tweak the conditions under which we set `insecure-skip-tls-verify: true` so that it does not depend directly on the  `MultiKueueAllowInsecureKubeconfigs` FG

### 2026-02-16T16:56:07Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3909561727)

> /cc [@IrvingMg](https://github.com/IrvingMg) is that correct?

Yes, the script https://github.com/kubernetes-sigs/kueue/blob/main/site/static/examples/multikueue/dev/setup-kind-multikueue-tas.sh focuses on demonstrating the Multikueue + TAS setup and was added in https://github.com/kubernetes-sigs/kueue/pull/7712 as a guide for developers. It was not intended to exemplify a production-ready setup.

Still, if we want to remove `MultiKueueAllowInsecureKubeconfigs`, I guess we can use the same script to validate that it still works.

### 2026-02-16T17:02:45Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3909587808)

> I think the key question is: are the KubeConfigs we generate for MultiKueue dev setup passing validation when `MultiKueueAllowInsecureKubeconfigs=false`.
> 
> If they pass the validation, then I'm pretty sure dropping the FG should be easy, we just need to tweak the conditions under which we set `insecure-skip-tls-verify: true` so that it does not depend directly on the `MultiKueueAllowInsecureKubeconfigs` FG

Yes, they pass.

### 2026-02-16T17:54:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3909801155)

https://github.com/kubernetes-sigs/kueue/pull/9297#issuecomment-3909618032

- 2026-02-16T18:32:41Z · @mimowo referenced in PR [#9297](https://github.com/kubernetes-sigs/kueue/pull/9297)

### 2026-02-17T09:12:57Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3913246620)

> Yes, they pass.

But doesn't this script explicitly set `insecure-skip-verify-tls`?
https://github.com/kubernetes-sigs/kueue/blob/e9c6db2352724382ec52240778ca5327fd731d30/site/static/examples/multikueue/dev/setup-kind-multikueue-tas.sh#L163

I don't think this will pass validation:

https://github.com/kubernetes-sigs/kueue/blob/e9c6db2352724382ec52240778ca5327fd731d30/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L523-L526

- 2026-02-17T10:21:34Z · @kshalot referenced in PR [#9312](https://github.com/kubernetes-sigs/kueue/pull/9312)

### 2026-02-17T10:22:32Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9289#issuecomment-3913696765)

Unless you meant that they pass if we remove `insecure-skip-tls-verify`, I'm not fully following the conversation.

Anyways, PTAL at #9312. I was running MultiKueue locally anyway, so I tested out my fix. Seems to have worked.

- 2026-02-17T12:45:06Z · @k8s-ci-robot closed this (completed)
