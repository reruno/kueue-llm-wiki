---
kind: issue
number: 4164
title: "Support the use of Cert Manager"
url: "https://github.com/kubernetes-sigs/kueue/issues/4164"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-02-06T14:43:32Z
updated: 2025-04-24T18:29:39Z
closed: 2025-04-24T18:29:37Z
labels: ["kind/feature"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["kannon92", "mimowo", "sohankunkerkar", "tenzen-y"]
mentioned: ["kannon92", "mimowo", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4579]
reactions: 0
comments: 19
---

# Issue #4164: Support the use of Cert Manager

## Description

For my workflow, we want to rely on Cert Manager for deploying Kueue.

We found a few problems with using the upstream manifests.

I opened up https://github.com/kubernetes-sigs/kueue/pull/4082 but there is some more work needed.

- [x] https://github.com/kubernetes-sigs/kueue/pull/4082 
   -  Fix cert manager manifests
- [x] make sure the cert-manager supports running webhooks for all Job CRDs (like JobSet, KubeRay, KubeflowJobs etc),
- [x] use for metrics endpoint. 
  As discussed also in the https://github.com/kubernetes-sigs/kueue/issues/3259#issuecomment-2578652710 and https://github.com/kubernetes-sigs/kueue/pull/4082#issuecomment-2623625040

- [x] Verify step for cert manager manifests
- [x] e2e test

Verify step can be as simple as confirming that kustomize build works with Cert Manager configs

E2E test should be a simple test to verify kueue deployment works and we can follow [4112](https://github.com/kubernetes-sigs/kueue/pull/4112) as a template for how to test custom configs.

## Timeline

### 2025-02-06T14:45:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2640029205)

/kind feature

- 2025-02-06T14:45:30Z · @k8s-ci-robot labels: added `kind/feature`

### 2025-02-06T18:26:19Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2640682102)

/assign sohankunkerkar

- 2025-02-06T18:26:21Z · @k8s-ci-robot assigned @sohankunkerkar
- 2025-02-06T18:40:24Z · @kannon92 referenced in PR [#4082](https://github.com/kubernetes-sigs/kueue/pull/4082)

### 2025-02-07T07:16:25Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2642113746)

/retitle Support the use of Cert Manager

Proposal, I think "coverage" could be mistakenly understood as just tests.

I would also like to add to the requirements:
- use for metrics endpoint. As discussed also in the [comments](https://github.com/kubernetes-sigs/kueue/issues/3259#issuecomment-2578652710) and [here](https://github.com/kubernetes-sigs/kueue/pull/4082#issuecomment-2623625040)
- make sure the cert-manager supports running webhooks for all Job CRDs (like JobSet, KubeRay, KubeflowJobs etc), I'm not sure it was done as part of the work [here](https://github.com/kubernetes-sigs/kueue/pull/4082), @kannon92 ?

- 2025-02-07T07:16:28Z · @k8s-ci-robot changed the title from "Enhance Coverage for Cert Manager"

### 2025-02-24T14:21:52Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2678568988)

I created https://github.com/kubernetes-sigs/kueue/issues/4377 for metrics endpoint. Right now one cannot use cert manager with prometheus as their are no options provided to configure it.

### 2025-02-25T21:32:07Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2683343893)

>make sure the cert-manager supports running webhooks for all Job CRDs (like JobSet, KubeRay, KubeflowJobs etc),

I'm able to verify this by installing cert-manager using this [manifest](https://github.com/cert-manager/cert-manager/releases/latest/download/cert-manager.yaml) and running an e2e test suite for the single-cluster setup, which looks fine. Is there anything else I need to confirm? I will be writing an e2e test for this to further strengthen things.

### 2025-03-03T16:32:55Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2694946324)

Is the idea here to enable cert-manager by default or make it opt-in?

### 2025-03-03T16:33:58Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2694948949)

opt-in.

### 2025-03-03T16:46:41Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2694983182)

I think the idea is to make sure we have some kind of CI protection that Cert Manager integration still works.

We can inject a custom config and run e2e tests just to make sure everything works as intended.

Correct @mimowo?

### 2025-03-03T16:52:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2694997826)

Yes, automated E2e tests for the cert manager would be awesome. I think you can try to use the customconfigs CI job and the suite for the purpose.

- 2025-03-12T17:40:21Z · @sohankunkerkar referenced in PR [#4579](https://github.com/kubernetes-sigs/kueue/pull/4579)
- 2025-03-18T17:11:52Z · @k8s-ci-robot closed this (completed)

### 2025-03-18T17:15:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2734092653)

/reopen 
to complete the testing of the support

- 2025-03-18T17:15:38Z · @k8s-ci-robot reopened this
- 2025-03-18T17:15:39Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2734092878)

### 2025-03-18T17:16:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2734095455)

For posterity, https://github.com/kubernetes-sigs/kueue/pull/4579#issuecomment-2722262381.

- 2025-03-18T18:02:54Z · @sohankunkerkar referenced in PR [#4679](https://github.com/kubernetes-sigs/kueue/pull/4679)

### 2025-03-18T18:10:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2734285266)

@sohankunkerkar I think ideally, we also have an e2e test (part of the new certmanager suite), but for metrics endpoint.

We already have some testing for metrics, but we use -k, as the certs are self-signed and not trusted, see [here](https://github.com/kubernetes-sigs/kueue/blob/016692ab8908263063e1ef252edcf232bfafd738/test/e2e/singlecluster/metrics_test.go#L577). wdyt?

### 2025-03-18T18:27:11Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2734330346)

I think that's a good suggestion. I'll work on adding that.

- 2025-03-26T13:17:10Z · @sohankunkerkar referenced in PR [#4800](https://github.com/kubernetes-sigs/kueue/pull/4800)

### 2025-04-24T17:47:13Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2828393129)

@sohankunkerkar @mimowo anything outstanding on this?

### 2025-04-24T18:21:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2828511032)

not from me, I'm good to close, along with https://github.com/kubernetes-sigs/kueue/issues/3259

@kannon92 and @sohankunkerkar thank you for all the effort!

### 2025-04-24T18:26:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2828520934)

thank you everyone. I'm fine with closing this one as well

### 2025-04-24T18:29:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2828528009)

/close

- 2025-04-24T18:29:37Z · @k8s-ci-robot closed this (completed)
- 2025-04-24T18:29:38Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4164#issuecomment-2828528218)
