---
kind: issue
number: 171
title: "Add webhook for APIs defaulting and validation"
url: "https://github.com/kubernetes-sigs/kueue/issues/171"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-04-04T21:07:52Z
updated: 2022-09-01T20:36:16Z
closed: 2022-09-01T20:36:16Z
labels: ["kind/feature", "priority/important-soon", "kind/productionization"]
milestone: null
assignees: ["knight42"]
participants: ["ahg-g", "alculquicondor", "kerthcet", "knight42"]
mentioned: ["ahg-g", "alculquicondor", "kerthcet", "knight42"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 26
---

# Issue #171: Add webhook for APIs defaulting and validation

## Description

A webhook for APIs defaulting and validation; see example: https://book.kubebuilder.io/cronjob-tutorial/webhook-implementation.html

## Timeline

- 2022-04-04T21:07:52Z · @ahg-g labels: added `kind/feature`, `priority/important-soon`
- 2022-04-13T01:59:01Z · @ahg-g labels: added `kind/hardening`
- 2022-04-13T02:02:07Z · @ahg-g labels: added `kind/productionization`; removed `kind/hardening`

### 2022-04-13T14:40:48Z · @knight42 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1098135168)

@ahg-g Hi! I would like to volunteer!
/assign

Could you please tell me the defaulting rule and the validation rule, such as which values needs defaulting?

- 2022-04-13T14:40:49Z · @k8s-ci-robot assigned @knight42

### 2022-04-13T15:15:09Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1098176663)

In terms of defaulting, we are using CRD defaults, like this one: https://github.com/kubernetes-sigs/kueue/blob/f8e104a886599c075fd1521c71eb063d64a6663e/apis/core/v1alpha1/workload_types.go#L66

That works if you don't set it through a yaml. But I think it doesn't work if you submit the object through the client, like we do in https://github.com/kubernetes-sigs/kueue/blob/425bf7f9e9499df0fc20edd717be7071e200979d/pkg/controller/workload/job/job_controller.go#L330

So you could start adding those defaults.

Next, we can look into validation. We don't have an exhaustive list yet, but you could start validating all the enums and integers (most of them should only be positive). You can go through all the APIs and check what makes sense to validate.

### 2022-04-13T15:27:50Z · @knight42 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1098191148)

@alculquicondor Hi! Thanks for your comments, that would definitely be a good start!

I am trying to follow the steps described in https://book.kubebuilder.io/cronjob-tutorial/webhook-implementation.html to scaffold the webhook, but I failed:
```
$ git diff PROJECT
diff --git PROJECT PROJECT
index bab428b..93389ef 100644
--- PROJECT
+++ PROJECT
@@ -12,7 +12,7 @@ resources:
   domain: x-k8s.io
   group: kueue
   kind: Queue
-  path: sigs.k8s.io/kueue/api/v1alpha1
+  path: sigs.k8s.io/kueue/apis/core/v1alpha1
   version: v1alpha1
 - api:
     crdVersion: v1

$ kubebuilder create webhook --group kueue --version v1alpha1 --kind Queue --defaulting --programmatic-validation
Writing kustomize manifests for you to edit...
Error: failed to create webhook: unable to scaffold with "kustomize.common.kubebuilder.io/v1": error updating resource: unable to update Resource (Path "sigs.k8s.io/kueue/apis/core/v1alpha1") with another with non-matching Path "sigs.k8s.io/kueue/apis/kueue/v1alpha1"
...
```
It seems the current project layout confused `kubebuilder`, shall we rename `apis/core` to `apis/kueue`? Or am I missing something?

### 2022-04-13T17:11:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1098291157)

It seems that we didn't do a good job keeping the `PROJECT` file in-sync with the renames. It looks like you have to change:

```
group: core
```

### 2022-04-13T17:50:47Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1098325379)

Changing to the group to `core` is going to produce `core.x-k8s.io` as the group name for future apis (including crd file names) instead of `kueue.x-k8s.io`; so I don't think we should change the group.

perhaps only update the paths.

### 2022-04-13T17:59:46Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1098332656)

I think for kubebuilder tool to work smoothly we indeed need to move `core` to `kueue`, which sounds redundant, but might unfortunately be necessary if we want to continue to rely on the kubebuilder tool

- 2022-04-13T18:43:03Z · @alculquicondor referenced in PR [#219](https://github.com/kubernetes-sigs/kueue/pull/219)

### 2022-04-13T18:43:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1098369506)

Opened #219

- 2022-04-14T12:01:28Z · @knight42 referenced in PR [#220](https://github.com/kubernetes-sigs/kueue/pull/220)
- 2022-04-15T14:38:25Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-04-20T03:55:58Z · @knight42 referenced in PR [#225](https://github.com/kubernetes-sigs/kueue/pull/225)

### 2022-05-08T16:35:56Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1120449330)

Now that we started with `Workload`, do we believe we are done with defaulting and validation for that resource? Should some fields be marked immutable (e.g., PodSets)?

### 2022-05-09T13:20:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1121095010)

as a hole? Are we sold on the idea of not adding the node affinities to the Workload, but add them directly to the Job?

### 2022-05-09T13:59:36Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1121139520)

>  Are we sold on the idea of not adding the node affinities to the Workload

Is there a setup where we would consider adding affinities to the workload itself?

### 2022-05-09T19:00:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1121463786)

I'm trying to think of ways to avoid the custom controllers to look at the ResourceFlavors and only look at the Workload.

Although, just directly modifying the Workload's pod specs is probably not the best idea. Maybe at admission time we can add the node labels somewhere in the `.spec.admission` struct.

So, you are right, making the PodSpecs immutable makes sense.

### 2022-05-10T00:04:58Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1121699517)

Adding the labels to spec.admission makes sense I think.

ok, lets round up the workload validation with making the spec immutable and then perhaps we focus on the next one, queue is probably the easier?

@knight42 would you like to send a PR validating that the PodSet is immutable?

### 2022-05-10T03:24:22Z · @knight42 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1121844353)

> @knight42 would you like to send a PR validating that the PodSet is immutable?

Yeah I am glad to do that!

- 2022-05-10T13:07:27Z · @knight42 referenced in PR [#256](https://github.com/kubernetes-sigs/kueue/pull/256)

### 2022-05-12T20:01:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1125373900)

Did you already add a webhook for Queue? It would be useful to make `.spec.clusterQueue` immutable.

### 2022-05-13T15:03:35Z · @knight42 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1126155057)

> Did you already add a webhook for Queue? It would be useful to make `.spec.clusterQueue` immutable.

Nope, now there is only webhook for `Workload`. I will add it in upcoming days.

- 2022-05-15T12:30:29Z · @knight42 referenced in PR [#264](https://github.com/kubernetes-sigs/kueue/pull/264)

### 2022-07-06T20:15:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1176668627)

We should also validate Workload updates. We probably want to make most of the fields immutable. Also, we should disallow changing the queue of an Admitted workload.

- 2022-07-07T18:24:59Z · @alculquicondor referenced in PR [#291](https://github.com/kubernetes-sigs/kueue/pull/291)

### 2022-07-13T19:22:49Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1183591616)

To track what is left, lets try and list the validations we want to do:

- [x] **Workload validation**
1. Queue and Admitted fields are immutable on update once set. 

- [x] **Queue validation** https://github.com/kubernetes-sigs/kueue/pull/264

1. ClusterQueue is a valid name.
1. ClusterQueue is immutable

- [ ] **ClusterQueue validation**

1. Two resources can either have completely different flavors or they must share all flavors and their order. 
2. Resource name is a valid name
3. NamespaceSelector is a valid selector
4. Quota: max > min
5. Resource flavor name is a valid name

- [x] **ResourceFlavor validation** https://github.com/kubernetes-sigs/kueue/pull/299
1. Validate labels

### 2022-07-13T19:23:09Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1183591898)

@alculquicondor  anything else?

### 2022-07-13T19:35:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1183601871)

edited the comment above

### 2022-07-19T11:35:02Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1188942655)

/cc

- 2022-07-21T08:39:04Z · @kerthcet referenced in PR [#307](https://github.com/kubernetes-sigs/kueue/pull/307)

### 2022-07-27T16:18:51Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1196970419)

@kerthcet do you want to send a PR for CQ validation?

### 2022-07-27T16:41:23Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1196994826)

Yes, I'll finish it soon.

### 2022-07-28T23:59:08Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1198735434)

Almost there, only one left is validating CQ

- 2022-08-02T04:01:08Z · @kerthcet referenced in PR [#309](https://github.com/kubernetes-sigs/kueue/pull/309)

### 2022-08-09T10:27:10Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1209201137)

FYI: We only leave one validation now.

`Two resources can either have completely different flavors or they must share all flavors and their order.`

### 2022-08-09T18:29:17Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1209736102)

> FYI: We only leave one validation now.
> 
> `Two resources can either have completely different flavors or they must share all flavors and their order.`

We need to do that as well, we have scheduling logic assuming that this is validated.

- 2022-08-19T07:58:41Z · @kerthcet referenced in issue [#312](https://github.com/kubernetes-sigs/kueue/issues/312)

### 2022-09-01T20:36:16Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/171#issuecomment-1234753483)

Done

- 2022-09-01T20:36:16Z · @ahg-g closed this (completed)
