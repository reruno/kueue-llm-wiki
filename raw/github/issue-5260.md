---
kind: issue
number: 5260
title: "Opt-in namespace approach for Kueue for all workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/5260"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-05-15T16:25:37Z
updated: 2025-08-03T19:20:22Z
closed: 2025-08-03T19:20:22Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["dgrove-oss", "kannon92", "mimowo", "mtparet"]
mentioned: ["dgrove-oss", "kannon92", "pannagarao", "varshaprasad96"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5323]
reactions: 0
comments: 11
---

# Issue #5260: Opt-in namespace approach for Kueue for all workloads

## Description

**What would you like to be added**:

Provide a way for opt-in namespace approach for Kueue.

Expand `managedJobsNamespaceSelector` for all workloads.

**Why is this needed**:

For our openshift deployment of Kueue, we found that the only "safe" way to enable Kueue is only allow Kueue to manage resources in labeled namespaces for Kueue.

We find that there are admin namespaces and user namespaces. An admin namespace may be deploying operators/CRDs/Jobs and we do not want Kueue interfering with these resources. Namespaces are also dynamic.

For Openshift AI and MLBatch (IBM based Openshift AI) we find it is difficult to enable the Job integration. Many projects use batch jobs and these can be critical services like NFD or GPUOperator and we want to exclude kueue management from those.

In these projects we had to disable the batchJob integration as there is not a way to safely exclude batch jobs if you enable kueue to manage all batch jobs.

**Existing Issues**:

- https://github.com/kubernetes-sigs/kueue/issues/5244
- https://github.com/kubernetes-sigs/kueue/issues/4141

**Proposal**
I think this should be defined in a KEP but I wanted to sketch the idea here.

Expand `managedJobsNamespaceSelector` for all workloads.

It is true that if a user does not set `ManagedJobsWithoutQueueName=true`, then there will be a label present on a workload. This could be used in the webhook labelSelector but this does not help thouse who want kueue to manage all batch jobs.

Kueue has a clear idea how to do this via pod based integrations (namespaceSelector with `managedJobsWithoutNamespaceSelector`).

So our following setup:

a) Kueue based namespaces get labeled with a `managed-by-kueue: true` (naming TBD).
b) We set the `namespaceSelector` on all webhooks.
c) Webhooks only operate on namespaces with this label.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-15T16:25:38Z · @kannon92 labels: added `kind/feature`

### 2025-05-15T16:26:53Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5260#issuecomment-2884414033)

cc @varshaprasad96 @dgrove-oss

### 2025-05-15T17:00:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5260#issuecomment-2884500606)

> So our following setup:
> a) Kueue based namespaces get labeled with a managed-by-kueue: true (naming TBD).
> b) We set the namespaceSelector on all webhooks.
> c) Webhooks only operate on namespaces with this label.

It is not clear to me what is missing in this setup and what you want to change by "Expand managedJobsNamespaceSelector for all workloads.". 

I would be reluctant to further complicate the logic of determining if a job is managed by Kueue or not. The logic already getting quite complex, and requires exhaustive testing.

Be aware we graduate the LocalQueueDefaulting in 0.12. Maybe you could rely more on this?

### 2025-05-15T17:15:43Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5260#issuecomment-2884535992)

Right now, webhooks for suspend based workloads do not use a namespaceSelector for the webhook.

So I can probably experiment with this on my internal operator and I will have to do this.

Right now, the problem I have is that if I use a Job, kueue will manage any job that has the KueueName label. And even if a Job does not have the label, Kueue's webhooks are still used. 

For example, deployments webhook manifest:

```yaml
  - admissionReviewVersions:
      - v1
    clientConfig:
      service:
        name: '{{ include "kueue.fullname" . }}-webhook-service'
        namespace: '{{ .Release.Namespace }}'
        path: /mutate-apps-v1-deployment
    name: mdeployment.kb.io
    {{- if has "deployment" $integrationsConfig.frameworks }}
    failurePolicy: Fail
    {{- else }}
    failurePolicy: Ignore
    {{- end }}
    namespaceSelector:
      {{- if (hasKey $managerConfig "managedJobsNamespaceSelector") -}}
        {{- toYaml $managerConfig.managedJobsNamespaceSelector | nindent 6 -}}
      {{- else }}
      matchExpressions:
        - key: kubernetes.io/metadata.name
          operator: NotIn
          values:
            - kube-system
            - '{{ .Release.Namespace }}'
      {{- end }}
    rules:
      - apiGroups:
          - apps
        apiVersions:
          - v1
        operations:
          - CREATE
          - UPDATE
        resources:
          - deployments
    sideEffects: None
    reinvocationPolicy: '{{ .Values.mutatingWebhook.reinvocationPolicy }}'
```

While suspend based (jobs, kubeflow, JobSet, etc):

```yaml
  - admissionReviewVersions:
      - v1
    clientConfig:
      service:
        name: '{{ include "kueue.fullname" . }}-webhook-service'
        namespace: '{{ .Release.Namespace }}'
        path: /mutate-batch-v1-job
    failurePolicy: Fail
    name: mjob.kb.io
    rules:
      - apiGroups:
          - batch
        apiVersions:
          - v1
        operations:
          - CREATE
        resources:
          - jobs
    sideEffects: None
    reinvocationPolicy: '{{ .Values.mutatingWebhook.reinvocationPolicy }}'
```

### 2025-05-15T17:17:43Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5260#issuecomment-2884541015)

https://kubernetes.io/docs/concepts/cluster-administration/admission-webhooks-good-practices/#webhook-limit-scope

### 2025-05-15T17:43:09Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5260#issuecomment-2884603027)

I think @kannon92 point is that we patch the webhooks for pods, deployments, and statefulsets to have a namespace selector [here](https://github.com/kubernetes-sigs/kueue/blob/6cbeab98c6c31b27e5a5093f91fcfded43282886/config/components/webhook/kustomization.yaml#L8-L38).
But we don't do that to the webhook for other kinds.

### 2025-05-15T18:06:31Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5260#issuecomment-2884664517)

It may also be a bit more than that because I see that PodWebhooks actually use `ManagedJobNamespaceSelector` while Job does not at all.

https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobs/job/job_webhook.go#L77

### 2025-05-23T12:20:43Z · @mtparet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5260#issuecomment-2904244735)

https://github.com/kubernetes-sigs/kueue/pull/5323

- 2025-05-23T12:25:15Z · @mtparet referenced in PR [#5323](https://github.com/kubernetes-sigs/kueue/pull/5323)
- 2025-05-26T12:44:18Z · @k8s-ci-robot closed this (completed)

### 2025-05-30T18:23:39Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5260#issuecomment-2923100869)

There is still some work needed here to achieve what I want.

/reopen

We limit webhooks but the job reconcile will still unspend workloads if there is a label regardless of namespace.

- 2025-05-30T18:23:43Z · @k8s-ci-robot reopened this
- 2025-05-30T18:23:44Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5260#issuecomment-2923101067)
- 2025-06-12T19:35:52Z · @PannagaRao referenced in PR [#5636](https://github.com/kubernetes-sigs/kueue/pull/5636)
- 2025-06-12T20:50:09Z · @PannagaRao referenced in PR [#5638](https://github.com/kubernetes-sigs/kueue/pull/5638)
- 2025-06-18T03:56:12Z · @PannagaRao referenced in PR [#5678](https://github.com/kubernetes-sigs/kueue/pull/5678)
- 2025-06-25T17:11:38Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)

### 2025-06-25T17:12:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5260#issuecomment-3005544761)

I tentatively add the issue to nice-to-haves for 0.13: https://github.com/kubernetes-sigs/kueue/issues/5713

### 2025-08-03T19:20:22Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5260#issuecomment-3148646110)

Nice job @PannagaRao!

KEP and implementation are merged. Other than tracking this for beta, I don't think we need to keep this open.

/close

- 2025-08-03T19:20:22Z · @kannon92 closed this (completed)
