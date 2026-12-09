---
kind: issue
number: 6256
title: "The clientConnection.qps can not disable client side rate limiter"
url: "https://github.com/kubernetes-sigs/kueue/issues/6256"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-07-29T15:00:24Z
updated: 2025-07-30T17:56:28Z
closed: 2025-07-30T17:56:28Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["mimowo", "tenzen-y"]
mentioned: ["gabesaba", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6300]
reactions: 0
comments: 15
---

# Issue #6256: The clientConnection.qps can not disable client side rate limiter

## Description

**What happened**:

The clientConnection.qps field does not allow for disabling the client-side rate limiter with `qps: -1`.

https://github.com/kubernetes-sigs/kueue/blob/dfa2f5dde84b254a2b61d0020bc7acf94cb1023f/config/components/manager/controller_manager_config.yaml#L23

```shell
E0729 14:48:33.970633       1 leaderelection.go:429] Failed to update lock optimistically: client rate limiter Wait returned an error: rate: Wait(n=1) would exceed context deadline, falling back to slow path
E0729 14:48:33.970789       1 leaderelection.go:436] error retrieving resource lock kueue-system/c1f6bfd2.kueue.x-k8s.io: client rate limiter Wait returned an error: rate: Wait(n=1) would exceed context deadline
E0729 14:48:35.971351       1 leaderelection.go:429] Failed to update lock optimistically: client rate limiter Wait returned an error: rate: Wait(n=1) would exceed context deadline, falling back to slow path
```

**What you expected to happen**:

We can disable the client-side rate limit by the `clientConnection.qps: -1`.

**How to reproduce it (as minimally and precisely as possible)**:

Deploying the kueue-controller-maanger with the following Configuration:

```
apiVersion: config.kueue.x-k8s.io/v1beta1
kind: Configuration
...
clientConnection:
  qps: -1
...
```

**Anything else we need to know?**:

The rest config allows to disable that with `-1` value as we confirmed the following comment:

```go
	// QPS indicates the maximum QPS to the master from this client.
	// If it's zero, the created RESTClient will use DefaultQPS: 5
	//
	// Setting this to a negative value will disable client-side ratelimiting
	// unless `Ratelimiter` is also set.
	QPS float32
```

https://github.com/kubernetes/client-go/blob/f78361a6474daec710d27e65e341613b4ae31413/rest/config.go#L117-L122

But the RateLimiter that the manager uses in [main.go](https://github.com/kubernetes-sigs/kueue/blob/dfa2f5dde84b254a2b61d0020bc7acf94cb1023f/cmd/kueue/main.go#L191) does not allow us that.

So, I would like to use the `kubeConfig.QPS = -1` instead of `kubeConfig.RateLimiter = flowcontrol.NewTokenBucketRateLimiter(QPS, Burst)` when the specified qps is -1.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-07-29T15:00:25Z · @tenzen-y labels: added `kind/bug`

### 2025-07-29T15:05:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3132959803)

In my cluster, all API requests are fully controlled by API Priority and Fairness features (a.k.a. Server Side Rate Limiter), dynamically.
So, I would like to disable the client-side rate limiter and avoid managing the static qps and burst parameters.

- 2025-07-29T15:06:36Z · @tenzen-y changed the title from "The clientConnection.qps can not be disabled client side rate limiter"

### 2025-07-29T16:16:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3133205032)

As I went through the previous issues, I found https://github.com/kubernetes-sigs/kueue/issues/2423.
And the #2433 was a valid issue only when the controller-runtime is <= 0.20: https://github.com/kubernetes-sigs/controller-runtime/blob/v0.20.2/pkg/client/config/config.go#L95-L120

Since 0.21, the controller-runtime stop to override the QPS and Burst: https://github.com/kubernetes-sigs/controller-runtime/commit/ab40409635dc0c91781f575a87c64a579680be95

So, we could migrate from RateLimiter to QPS and Burst in our config setup at main.go.

### 2025-07-29T16:16:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3133205333)

cc @gabesaba @mimowo

### 2025-07-30T15:41:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3136883146)

@tenzen-y I understand the proposal to enable disabling the rate limited (main issue objective), but I don't understand how this is related to making the rate limiter per type vs global (last comment), can you clarify / rephrase?

In particular IIUC https://github.com/kubernetes-sigs/kueue/pull/2462 introduced single rate limitter across all types. Do you intend to change that, or keep?

### 2025-07-30T15:58:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3136936818)

Before controller-runtime v0.20 (<= 0.20), the qps and burst are overwritten with static values by controller-runtime (https://github.com/kubernetes-sigs/controller-runtime/blob/v0.20.2/pkg/client/config/config.go#L95-L120).

So, we changed the qps and burst specification way with `kubeConfig.RateLimiter = flowcontrol.NewTokenBucketRateLimiter(QPS, Burst)`, IIUC.

After controller-runtime v0.21, the client side rate limiter is disabled by default: https://github.com/kubernetes-sigs/controller-runtime/commit/ab40409635dc0c91781f575a87c64a579680be95

So, my proposal is the following way:

(a. Keeping client side rate limit when they do not specify anything

1. Changing the KubeConfig generation with the following:

```go
if *cfg.ClientConnection.QPS != -1 {
  kubeConfig.RateLimiter = flowcontrol.NewTokenBucketRateLimiter(*cfg.ClientConnection.QPS, int(*cfg.ClientConnection.Burst))
}
```

(b. If they do not specify anything, kueue disables client side rate limiter

1 Changing the KubeConfig generation with the following:

```go
if cfg.ClientConnection.QPS != nil || cfg.ClientConnection.Burst != nil {
  kubeConfig.RateLimiter = flowcontrol.NewTokenBucketRateLimiter(*cfg.ClientConnection.QPS, int(*cfg.ClientConnection.Burst))
}
```

2 Removing the following defaulting:

https://github.com/kubernetes-sigs/kueue/blob/3263c4fbf52a4132893ee8b6f4bb738f380addb5/apis/config/v1beta1/defaults.go#L94-L95

### 2025-07-30T16:00:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3136941530)

We can select (a. or (b. approach.

### 2025-07-30T16:21:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3137014154)

I see, so IIUC there are essentially 2 options:
1. keep the defaulting, but assume QPS=-1 means disable rate limiter
2. drop the defaulting and assume if QPS or Burst are unspecified then disable rate limiter

I think long term might be desired, but (1.) seems safer for existing environments. We can always follow up with dropping of the defaults later.

### 2025-07-30T16:30:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3137051803)

> I see, so IIUC there are essentially 2 options:
> 
> 1. keep the defaulting, but assume QPS=-1 means disable rate limiter
> 2. drop the defaulting and assume if QPS or Burst are unspecified then disable rate limiter
> 
> I think long term might be desired, but (1.) seems safer for existing environments. We can always follow up with dropping of the defaults later.

That makes sense. But, in case of v0.12, we use the controller-runtime v0.20.

https://github.com/kubernetes-sigs/kueue/blob/b4306accba45a46b19c1aecc014de269dfeb9e13/go.mod#L37

So, in v0.12, we need to do the following instead of (a. approach since the controller-runtime v0.20 does not disable the client side rate limiter by default: 

```go
if *cfg.ClientConnection.QPS == -1 {
  kubeConfig.QPS = *cfg.ClientConnection.QPS
} else {
  kubeConfig.RateLimiter = flowcontrol.NewTokenBucketRateLimiter(*cfg.ClientConnection.QPS, int(*cfg.ClientConnection.Burst))
}
```

@mimowo is this acceptable for you?

### 2025-07-30T16:34:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3137065427)

> @mimowo is this acceptable for you?

yes, but should also update comments to the QPS config indicating that -1 means disabled rate limiter. 

IIUC in the past the behaviour was "undefined" as we relied on controller-runtime defaulting rather than specified the semantic in Kueue.

### 2025-07-30T16:36:33Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3137076688)

> > [@mimowo](https://github.com/mimowo) is this acceptable for you?
> 
> yes, but should also update comments to the QPS config indicating that -1 means disabled rate limiter.

Yes, we should update the API comment.

> IIUC in the past the behaviour was "undefined" as we relied on controller-runtime defaulting rather than specified the semantic in Kueue.

If users do not specify clientConnection, Kueue mutates default values to those: https://github.com/kubernetes-sigs/kueue/blob/3263c4fbf52a4132893ee8b6f4bb738f380addb5/apis/config/v1beta1/defaults.go#L94-L95

### 2025-07-30T16:39:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3137090859)

> If users do not specify clientConnection, Kueue mutates default values to those:

Yes, I meant if the user specifies to -1.

### 2025-07-30T16:42:06Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3137099557)

> > If users do not specify clientConnection, Kueue mutates default values to those:
> 
> Yes, I meant if the user specifies to -1.

Yes, that's right. Specifying -1 means relying on the controller-runtime. And the Kueue will fail starting up.

`Failed to update lock optimistically: client rate limiter Wait returned an error: rate: Wait(n=1) would exceed context deadline, falling back to slow pat`

```shell
E0729 14:48:33.970633       1 leaderelection.go:429] Failed to update lock optimistically: client rate limiter Wait returned an error: rate: Wait(n=1) would exceed context deadline, falling back to slow path
E0729 14:48:33.970789       1 leaderelection.go:436] error retrieving resource lock kueue-system/c1f6bfd2.kueue.x-k8s.io: client rate limiter Wait returned an error: rate: Wait(n=1) would exceed context deadline
E0729 14:48:35.971351       1 leaderelection.go:429] Failed to update lock optimistically: client rate limiter Wait returned an error: rate: Wait(n=1) would exceed context deadline, falling back to slow path
```

### 2025-07-30T16:43:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3137105008)

/assign

- 2025-07-30T16:43:51Z · @k8s-ci-robot assigned @tenzen-y

### 2025-07-30T16:44:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3137106988)

Cool, in that case I think we can handle this even as a small cherrypickable feature or bug, because the change of semantics for -1 would not work anyway

### 2025-07-30T16:45:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6256#issuecomment-3137112183)

> Cool, in that case I think we can handle this even as a small cherrypickable feature or bug, because the change of semantics for -1 would not work anyway

Yes, that's why I reported this as a bug.

- 2025-07-30T17:01:41Z · @tenzen-y referenced in PR [#6300](https://github.com/kubernetes-sigs/kueue/pull/6300)
- 2025-07-30T17:56:28Z · @k8s-ci-robot closed this (completed)
- 2026-09-14T05:42:11Z · @KR-Ravindra referenced in issue [#15537](https://github.com/kubernetes-sigs/kueue/issues/15537)
