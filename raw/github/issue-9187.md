---
kind: issue
number: 9187
title: "Use replacements instead of vars in config/default"
url: "https://github.com/kubernetes-sigs/kueue/issues/9187"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-12T17:56:38Z
updated: 2026-02-21T11:29:39Z
closed: 2026-02-21T11:29:39Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["TapanManu"]
participants: ["mbobrovskyi", "TapanManu", "tenzen-y"]
mentioned: ["irvingmg", "mbobrovskyi", "mimowo", "tapanmanu"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9239]
reactions: 0
comments: 6
---

# Issue #9187: Use replacements instead of vars in config/default

## Description

**What would you like to be cleaned**:

When running `kustomize build config/default/` with CertManager enabled, we see the following warning:

```
# Warning: 'vars' is deprecated. Please use 'replacements' instead. [EXPERIMENTAL] Run 'kustomize edit fix' to update your Kustomization automatically.
2026/02/12 19:48:34 well-defined vars that were never replaced: VISIBILITY_CERTIFICATE_NAMESPACE,CERTIFICATE_NAME,CERTIFICATE_NAMESPACE,VISIBILITY_CERTIFICATE_NAME
```

**Why is this needed**:

To avoid using a deprecated feature, and as mentioned [here](https://kubectl.docs.kubernetes.io/references/kustomize/kustomization/vars/), it will not be included in the kustomize.config.k8s.io/v1 Kustomization API.

**How to reproduce it (as minimally and precisely as possible)**:

1. config/default/kustomization.yaml: uncomment certmanager resource, prometheus resource, and the vars: block
2. config/components/prometheus/kustomization.yaml: uncomment the patches: block

```
kustomize build config/default/
```

## Timeline

- 2026-02-12T17:56:40Z · @mbobrovskyi labels: added `kind/cleanup`

### 2026-02-12T17:57:13Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9187#issuecomment-3892503076)

/cc @TapanManu @IrvingMg

### 2026-02-13T17:02:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9187#issuecomment-3898275287)

+1

### 2026-02-14T05:19:28Z · @TapanManu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9187#issuecomment-3901063018)

@mimowo @mbobrovskyi let me take a look at this 👍🏻 , could you assign this issue to me ?

- 2026-02-14T07:04:29Z · @TapanManu referenced in PR [#9239](https://github.com/kubernetes-sigs/kueue/pull/9239)

### 2026-02-14T09:33:11Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9187#issuecomment-3901572238)

You can assign yourself – just use the /assign command.

### 2026-02-14T09:35:06Z · @TapanManu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9187#issuecomment-3901575146)

Thanks @mbobrovskyi

### 2026-02-14T09:35:15Z · @TapanManu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9187#issuecomment-3901575376)

/assign

- 2026-02-14T09:35:17Z · @k8s-ci-robot assigned @TapanManu
- 2026-02-21T11:29:39Z · @k8s-ci-robot closed this (completed)
- 2026-06-22T13:09:30Z · @TapanManu referenced in kubernetes/org issue [#6458](https://github.com/kubernetes/org/issues/6458)
- 2026-06-22T13:11:35Z · @TapanManu referenced in kubernetes/org issue [#6459](https://github.com/kubernetes/org/issues/6459)
