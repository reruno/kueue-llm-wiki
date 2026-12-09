---
kind: issue
number: 1658
title: "Flaky Multikueue E2E tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/1658"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-01-26T18:19:24Z
updated: 2024-02-01T20:26:51Z
closed: 2024-02-01T20:26:51Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "mimowo", "tenzen-y", "trasc"]
mentioned: ["mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1676]
reactions: 0
comments: 16
---

# Issue #1658: Flaky Multikueue E2E tests

## Description

**What happened**:

It looks like the Kueue managers start properly, but somehow they crash later.
As a result, we observe:

```
Internal error occurred: failed calling webhook "mclusterqueue.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-clusterqueue?timeout=10s": dial tcp 10.96.160.164:443: connect: connection refused
```

In `End To End MultiKueue Suite: kindest/node:v1.28.0: [It] MultiKueue when Creating a multikueue admission check Should run a job on worker if admitted`

**What you expected to happen**:

Kueue managers to continue to run properly

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1607/pull-kueue-test-e2e-main-1-28/1750942764473782272

Note that this PR only changes documentation, so the flakiness is definitely on the multikueue code.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-01-26T18:19:24Z · @alculquicondor labels: added `kind/bug`

### 2024-01-26T18:19:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1912492229)

/assign @trasc 
cc @mimowo

- 2024-01-26T18:19:38Z · @k8s-ci-robot assigned @trasc
- 2024-01-26T18:20:16Z · @alculquicondor referenced in PR [#1520](https://github.com/kubernetes-sigs/kueue/pull/1520)
- 2024-01-26T18:22:40Z · @alculquicondor referenced in PR [#1631](https://github.com/kubernetes-sigs/kueue/pull/1631)

### 2024-01-26T20:00:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1912618456)

I think this is duplicated with #1649.
We can close one of these.

- 2024-01-26T20:58:27Z · @alculquicondor referenced in issue [#1649](https://github.com/kubernetes-sigs/kueue/issues/1649)

### 2024-01-26T23:27:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1912823378)

/kind flaky

- 2024-01-26T23:27:20Z · @k8s-ci-robot (bot): @tenzen-y: The label(s) `kind/flaky` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1912823390)

### 2024-01-26T23:27:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1912823473)

/kind flake

- 2024-01-26T23:27:30Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-01-29T07:46:04Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1914133133)

For this behavior, I wold expect the kueue controller manager to be crushed, since before starting the suite it is checked that all the clusters are able to create a resource flavor. 

So , very likely this is happening due to the heavy load in multikueue case.

- 2024-01-29T08:02:36Z · @trasc referenced in PR [#1659](https://github.com/kubernetes-sigs/kueue/pull/1659)
- 2024-01-29T09:18:32Z · @tenzen-y referenced in PR [#1650](https://github.com/kubernetes-sigs/kueue/pull/1650)
- 2024-01-29T09:56:48Z · @tenzen-y referenced in PR [#1638](https://github.com/kubernetes-sigs/kueue/pull/1638)
- 2024-01-29T12:58:05Z · @tenzen-y referenced in PR [#1652](https://github.com/kubernetes-sigs/kueue/pull/1652)
- 2024-01-29T21:06:50Z · @tenzen-y referenced in PR [#1670](https://github.com/kubernetes-sigs/kueue/pull/1670)

### 2024-01-30T13:56:57Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1916908617)

As discussed under https://github.com/kubernetes-sigs/kueue/pull/1659 I run experiments looping the e2e multikueue tests. 

First, I was able to repro the issue locally with a failure rate around 1 out of 4, which is close to the one on GH CI.

Second, when running on existing clusters I don't get any failures (37 passes in a row, interrupted manually), which suggests the issue is only during startup.

Third, with the following code change I eliminated the failures locally (30 passes in a row, still running):

```golang
func KueueReadyForTesting(ctx context.Context, client client.Client) {
	resourceKueue := utiltesting.MakeResourceFlavor("default").Obj()
	gomega.Eventually(func() error {
		return client.Create(ctx, resourceKueue)
	}, StartUpTimeout, Interval).Should(gomega.Succeed())

	cqKueueTest := utiltesting.MakeClusterQueue("q1").
		ResourceGroup(
			*utiltesting.MakeFlavorQuotas("default").
				Resource(corev1.ResourceCPU, "1").
				Obj(),
		).
		Obj()

	gomega.Eventually(func() error {
		return client.Create(ctx, cqKueueTest)
	}, StartUpTimeout, Interval).Should(gomega.Succeed())

	ExpectClusterQueueToBeDeleted(ctx, client, cqKueueTest, true)
	ExpectResourceFlavorToBeDeleted(ctx, client, resourceKueue, true)
}
```
This suggests also the issue is only on startup. Further, it suggests that for multikueue, where the system is loaded there might be a signifficant difference when the ResourceFlavor webhooks and the ClusterQueue webhooks are functional. This also appears to explain why the PR https://github.com/kubernetes-sigs/kueue/pull/1659 is stable.

IIUC there is another ongoing effort by @trasc to see if we can have a more generic solution: https://github.com/kubernetes-sigs/kueue/pull/1674.

### 2024-01-30T15:07:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1917106724)

Ok, I got failure on 32st loop, but on creating LocalQueue, because the localqueue_webhook wasn't ready. This reinforces the statement that the webhooks become ready at different points in time. However, this also means that we would need to add creating LocalQueues to `KueueReadyForTesting` (and virtually any object).

### 2024-01-30T15:24:16Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1917190615)

> Ok, I got failure on 32st loop, but on creating LocalQueue, because the localqueue_webhook wasn't ready. This reinforces the statement that the webhooks become ready at different points in time. However, this also means that we would need to add creating LocalQueues to `KueueReadyForTesting` (and virtually any object).

What was the error?

### 2024-01-30T15:34:32Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1917242851)

> What was the error?

```
2024-01-30 15:06:10.751971   [FAILED] Expected success, but got an error:
2024-01-30 15:06:10.751998       <*errors.StatusError | 0xc000593360>: 
2024-01-30 15:06:10.752025       Internal error occurred: failed calling webhook "vlocalqueue.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/validate-kueue-x-k8s-io-v1beta1-localqueue?timeout=10s": dial tcp 10.244.1.4:9443: connect: connection refused
2024-01-30 15:06:10.752054       {
2024-01-30 15:06:10.752083           ErrStatus: {
2024-01-30 15:06:10.752110               TypeMeta: {Kind: "", APIVersion: ""},
2024-01-30 15:06:10.752138               ListMeta: {
2024-01-30 15:06:10.752166                   SelfLink: "",
2024-01-30 15:06:10.752193                   ResourceVersion: "",
2024-01-30 15:06:10.752220                   Continue: "",
2024-01-30 15:06:10.752247                   RemainingItemCount: nil,
2024-01-30 15:06:10.752276               },
2024-01-30 15:06:10.752304               Status: "Failure",
2024-01-30 15:06:10.752331               Message: "Internal error occurred: failed calling webhook \"vlocalqueue.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/validate-kueue-x-k8s-io-v1beta1-localqueue?timeout=10s\": dial tcp 10.244.1.4:9443: connect: connection refused",
2024-01-30 15:06:10.752360               Reason: "InternalError",
2024-01-30 15:06:10.752387               Details: {
2024-01-30 15:06:10.752414                   Name: "",
2024-01-30 15:06:10.752440                   Group: "",
2024-01-30 15:06:10.752467                   Kind: "",
2024-01-30 15:06:10.752494                   UID: "",
2024-01-30 15:06:10.752521                   Causes: [
2024-01-30 15:06:10.752548                       {
2024-01-30 15:06:10.752575                           Type: "",
2024-01-30 15:06:10.752602                           Message: "failed calling webhook \"vlocalqueue.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/validate-kueue-x-k8s-io-v1beta1-localqueue?timeout=10s\": dial tcp 10.244.1.4:9443: connect: connection refused",
2024-01-30 15:06:10.752630                           Field: "",
2024-01-30 15:06:10.752657                       },
2024-01-30 15:06:10.752687                   ],
2024-01-30 15:06:10.752714                   RetryAfterSeconds: 0,
2024-01-30 15:06:10.752765               },
2024-01-30 15:06:10.752793               Code: 500,
2024-01-30 15:06:10.752820           },
2024-01-30 15:06:10.752846       }
2024-01-30 15:06:10.752873   In [BeforeEach] at: /.../src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:162 @ 01/30/24 15:06:08.444
```

### 2024-01-30T15:37:41Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1917257397)

I expect `connect: connection refused` to be a L4 error and no be impacted by the handlers the webhook server has registered at some point.

### 2024-01-30T15:51:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1917312424)

> I expect connect: connection refused to be a L4 error and no be impacted by the handlers the webhook server has registered at some point.

Not sure I understand to be able to follow up. Do you suggest that this is not caused by webhooks, or that there is a bug in API server that 500 is returned in this case?

### 2024-01-30T20:00:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1917793134)

I wonder if the `connection refused` is caused because the `caBundle` is still not set in the ValidatingWebhookConfiguration or MutatingWebhookConfiguration objects.

That might be consistent with @mimowo's observations.

However, when we added the MK tests, we didn't increase resource requests in the E2E jobs, did we? Perhaps we can start there?

### 2024-01-30T22:09:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1917980173)

I think we should do both #1674 and increasing the requests.

- 2024-01-31T08:48:29Z · @mimowo referenced in PR [#1676](https://github.com/kubernetes-sigs/kueue/pull/1676)

### 2024-01-31T08:59:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1918665728)

I think I understand now what was happening. Described here: https://github.com/kubernetes-sigs/kueue/pull/1659#issuecomment-1918658045. Essentially, with 2 replicas running the registered webhooks are distributed randomly between the two replicas. With the `KueueReadyForTesting` we would only make sure a subset of webhooks is working, but if unlucky some webooks which are supported by the other replica would fail.

### 2024-01-31T09:04:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1658#issuecomment-1918673469)

I have also opened an alternative proposal using probes to wait for the ready replicaes: https://github.com/kubernetes-sigs/kueue/pull/1676. Seems to pass consitently, but going to yet test more.

- 2024-02-01T20:26:51Z · @k8s-ci-robot closed this (completed)
- 2024-02-07T16:36:42Z · @tenzen-y referenced in issue [#1700](https://github.com/kubernetes-sigs/kueue/issues/1700)
