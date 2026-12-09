---
kind: issue
number: 5509
title: "webhook mutation failure"
url: "https://github.com/kubernetes-sigs/kueue/issues/5509"
state: closed
state_reason: completed
author: "likku123"
author_association: NONE
created: 2025-06-05T04:29:25Z
updated: 2025-06-08T13:52:56Z
closed: 2025-06-08T13:52:56Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["kannon92", "likku123", "mimowo"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #5509: webhook mutation failure

## Description

Tried testing in 0.12.1 and 0.12.2

In helm chart when enabled

enableCertManager: True

I get the below failure.

Error from server (InternalError): error when creating "0-resource-flavour.yaml": Internal error occurred: failed calling webhook "mresourceflavor.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s": tls: failed to verify certificate: x509: certificate signed by unknown authority

When tried with internalCertManagement: true. It works perfect.

## Timeline

- 2025-06-05T04:29:26Z · @likku123 labels: added `kind/bug`

### 2025-06-05T04:56:22Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5509#issuecomment-2942746561)

Thank you for reporting.

afaik we have E2e tests for cert manager so I would assume it is a configuration issue (and there are some manual steps involved). 

Did you try following the steps on https://kueue.sigs.k8s.io/docs/tasks/manage/productization/cert_manager/?

cc @kannon92

### 2025-06-05T09:09:40Z · @likku123 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5509#issuecomment-2943368911)

Yes, I have followed exact steps.

In my initial installation it worked fine but after the multiple uninstall and deployment of Kueue web hook mutation starts failing when I tried to create the Kueue resources (resource-flavour,cluster queues)

### 2025-06-05T09:15:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5509#issuecomment-2943392435)

Is the Kueue deployment itself available ? Maybe check `kubectl describe  deploy -nkueue-system` and `kubectl describe pods -nkueue-system`.

### 2025-06-05T11:19:13Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5509#issuecomment-2943789130)

Do you update the config map in the helm chart to not use internalCertManager?

https://github.com/kubernetes-sigs/kueue/blob/9515191febbcbc2017ed39b514caddea9240abcb/charts/kueue/values.yaml#L102

You have to uncomment that and set it it to false.

### 2025-06-08T13:52:56Z · @likku123 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5509#issuecomment-2954091557)

That did the trick . Thank you !

- 2025-06-08T13:52:56Z · @likku123 closed this (completed)
