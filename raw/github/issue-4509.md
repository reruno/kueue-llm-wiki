---
kind: issue
number: 4509
title: "Increase the threshold for the output size for a failed ginkgo assert"
url: "https://github.com/kubernetes-sigs/kueue/issues/4509"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-06T08:21:49Z
updated: 2026-01-29T15:12:59Z
closed: 2026-01-29T15:12:58Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 9
---

# Issue #4509: Increase the threshold for the output size for a failed ginkgo assert

## Description

**What would you like to be added**:

Increase the output length in case of a failed ginkgo assert.

We need to be careful not to make it too long, as then we risk issues at the browser (client) side with rendering. However, being able to see one full output should still be ok probably for 4 pods (or at least one full). An actual research on how much a browser can handle would help to make a decision about the threshold. 

**Why is this needed**:

When ginkgo tests fail, for example due to unexpected set of pods, the output is truncated and we cannot see the status of the Pod. This would have helped with investigating 
https://github.com/kubernetes-sigs/kueue/issues/4495 and https://github.com/kubernetes-sigs/kueue/issues/4508.

Currently the output looks like:
```
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/tas/appwrapper_test.go:129 with:
Expected
    <[]v1.Pod | len:5, cap:8>: [
        {
            TypeMeta: {Kind: "", APIVersion: ""},
            ObjectMeta: {
                Name: "job-0-2tk5q",
                GenerateName: "job-0-",
                Namespace: "e2e-tas-aw-dnz4h",
                SelfLink: "",
                UID: "7e5b1126-3a4b-4310-9637-41e061a0de48",
                ResourceVersion: "5578",
                Generation: 0,
                CreationTimestamp: {
                    Time: 2025-03-05T08:20:44Z,
                },
                DeletionTimestamp: nil,
                DeletionGracePeriodSeconds: nil,
                Labels: {
                    "job-name": "job-0",
                    "kueue.x-k8s.io/podset": "appwrapper-0",
                    "kueue.x-k8s.io/tas": "true",
                    "workload.codeflare.dev/appwrapper": "appwrapper",
                    "batch.kubernetes.io/controller-uid": "0e203b4a-8c6d-4507-8e61-0f991d37493e",
                    "batch.kubernetes.io/job-name": "job-0",
                    "controller-uid": "0e203b4a-8c6d-4507-8e61-0f991d37493e",
                },
                Annotations: {
                    "kueue.x-k8s.io/podset-preferred-topology": "cloud.provider.com/topology-rack",
                    "kueue.x-k8s.io/workload": "appwrapper-appwrapper-5f337",
                },
                OwnerReferences: [
                    {
                        APIVersion: "batch/v1",
                        Kind: "Job",
                        Name: "job-0",
                        UID: "0e203b4a-8c6d-4507-8e61-0f991d37493e",
                        Controller: true,
                        BlockOwnerDeletion: true,
                    },
                ],
                Finalizers: nil,
                ManagedFields: [
                    {
                        Manager: "kube-controller-manager",
                        Operation: "Update",
                        APIVersion: "v1",
                        Time: {
                            Time: 2025-03-05T08:20:44Z,
                        },
                        FieldsType: "FieldsV1",
                        FieldsV1: {
                            Raw: "{\"f:metadata\":{\"f:annotations\":{\".\":{},\"f:kueue.x-k8s.io/podset-preferred-topology\":{},\"f:kueue.x-k8s.io/workload\":{}},\"f:generateName\":{},\"f:labels\":{\".\":{},\"f:batch.kubernetes.io/controller-uid\":{},\"f:batch.kubernetes.io/job-name\":{},\"f:controller-uid\":{},\"f:job-name\":{},\"f:kueue.x-k8s.io/podset\":{},\"f:kueue.x-k8s.io/tas\":{},\"f:workload.codeflare.dev/appwrapper\":{}},\"f:ownerReferences\":{\".\":{},\"k:{\\\"uid\\\":\\\"0e203b4a-8c6d-4507-8e61-0f991d37493e\\\"}\":{}}},\"f:spec\":{\"f:containers\":{\"k:{\\\"name\\\":\\\"c\\\"}\":{\".\":{},\"f:args\":{},\"f:image\":{},\"f:imagePullPolicy\":{},\"f:name\":{},\"f:resources\":{\".\":{},\"f:limits\":{\".\":{},\"f:cpu\":{},\"f:example.com/gpu\":{}},\"f:requests\":{\".\":{},\"f:cpu\":{},\"f:example.com/gpu\":{}}},\"f:terminationMessagePath\":{},\"f:terminationMessagePolicy\":{}}},\"f:dnsPolicy\":{},\"f:enableServiceLinks\":{},\"f:restartPolicy\":{},\"f:schedulerName\":{},\"f:securityContext\":{},\"f:terminationGracePeriodSeconds\":{}}}",
                        },
                        Subresource: "",
                    },
                    {
                        Manager: "kueue",
                        Operation: "Update",
                        APIVersion: "v1",
                        Time: {
                            Time: 2025-03-05T08:20:45Z,
                        },
                        FieldsType: "FieldsV1",
                        FieldsV1: {
                            Raw: "{\"f:spec\":{\"f:nodeSelector\":{}}}",
                        },
                        Subresource: "",
                    },
                    {
                        Manager: "kubelet",
                        Operation: "Update",
                        APIVersion: "v1",
                        Time: {
                            Time:...

Gomega truncated this representation as it exceeds 'format.MaxLength'.
Consider having the object provide a custom 'GomegaStringer' representation
or adjust the parameters in Gomega's 'format' package.

```

## Timeline

- 2025-03-06T08:21:49Z · @mimowo labels: added `kind/feature`
- 2025-03-06T08:22:08Z · @mimowo referenced in issue [#4508](https://github.com/kubernetes-sigs/kueue/issues/4508)

### 2025-03-06T08:26:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4509#issuecomment-2703142847)

cc @tenzen-y

- 2025-06-04T09:08:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4509#issuecomment-2939232918)
- 2025-06-04T09:08:06Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-04T09:09:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4509#issuecomment-2939236268)

/remove-lifecycle stale

- 2025-06-04T09:09:17Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-02T09:45:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4509#issuecomment-3244592520)
- 2025-09-02T09:45:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-02T09:47:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4509#issuecomment-3244600395)

/remove-lifecycle stale

- 2025-09-02T09:47:34Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-01T10:45:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4509#issuecomment-3595851698)
- 2025-12-01T10:45:28Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-01T10:48:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4509#issuecomment-3595863310)

/remove-lifecycle stale

- 2025-12-01T10:48:22Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-01-29T15:12:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4509#issuecomment-3818319210)

/close 
This is already done in https://github.com/kubernetes-sigs/kueue/pull/8487

- 2026-01-29T15:12:58Z · @k8s-ci-robot closed this (completed)
- 2026-01-29T15:12:59Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4509#issuecomment-3818319713)
