---
kind: issue
number: 4247
title: "FairSharing.Weight sensitive to high and low values"
url: "https://github.com/kubernetes-sigs/kueue/issues/4247"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-02-12T10:43:15Z
updated: 2025-09-25T11:34:26Z
closed: 2025-09-25T11:34:26Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["amy", "gabesaba", "PBundyra", "sanposhiho", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6925, 6986]
reactions: 0
comments: 13
---

# Issue #4247: FairSharing.Weight sensitive to high and low values

## Description

When `FairSharing.Weight` is set to a high number (~100+), _especially_ when the quantity of the resource in question is rather small (e.g. `gpu`), the fair sharing value quickly collapses to 0.

We should document (and perhaps limit via API validation) recommended range of `FairSharing.Weight`, and consider making it less sensitive to this collapse.

## Timeline

- 2025-02-12T10:43:15Z · @gabesaba labels: added `kind/cleanup`

### 2025-02-12T13:14:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-2653679973)

SGTM

### 2025-02-12T13:14:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-2653681411)

Maybe, this will improve UX? Let's say this as feature.

/remove-kind cleanup
/kind feature

- 2025-02-12T13:14:52Z · @k8s-ci-robot labels: added `kind/feature`; removed `kind/cleanup`
- 2025-02-20T11:48:07Z · @gabesaba referenced in issue [#4333](https://github.com/kubernetes-sigs/kueue/issues/4333)

### 2025-03-06T15:24:06Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-2704166938)

This is affecting a user. See #4333

- 2025-06-04T16:10:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-2940607810)
- 2025-06-04T16:10:06Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-04T16:13:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-2940618844)

/remove-lifecycle stale

- 2025-06-04T16:13:48Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-07-10T06:53:35Z · @sanposhiho commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-3055889469)

This looks more like a bug (at the API level) from a certain perspective, because you accept `resource.Quantity`, but only a specific range of numbers will work..

- 2025-08-19T18:29:30Z · @tenzen-y referenced in PR [#6617](https://github.com/kubernetes-sigs/kueue/pull/6617)

### 2025-08-19T19:00:49Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-3201886783)

/cc

- 2025-08-20T10:52:49Z · @gabesaba referenced in issue [#6621](https://github.com/kubernetes-sigs/kueue/issues/6621)
- 2025-09-19T12:40:03Z · @gabesaba referenced in PR [#6925](https://github.com/kubernetes-sigs/kueue/pull/6925)

### 2025-09-19T13:06:51Z · @gabesaba commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-3312129775)

We are losing some precison due to MilliValue https://github.com/kubernetes-sigs/kueue/blob/b3c4426a1428a0ac8fb339631b0e456d08a79e01/pkg/cache/scheduler/fair_sharing.go#L84

Additionally, it seems there is a lower-bound to the size of values `resource.Quantity` can represent before it collapses to zero

edit: I updated this, as the previous result was wrong (because of `fmt.Sprintf` losing float precision). MilliValue is accurate down to 10^-3, while AsFloat64Slow is accurate down to 10^-9.

```
func accuracy(q string) {
	fmt.Println("Quantity:", q)
	quantity := resource.MustParse(q)
	milli := quantity.DeepCopy()
	approx := quantity.DeepCopy()
	slow := quantity.DeepCopy()

	fmt.Println("  MilliValue:", milli.MilliValue())
	fmt.Println("  ApproxValue:", approx.AsApproximateFloat64())
	fmt.Println("  SlowValue:", slow.AsFloat64Slow())
}

accuracy("0.1")
accuracy("0.0001")
accuracy("0.000001")
accuracy("0.0000000001")
accuracy("0.00000000001")
```

```
Quantity: 0.1
  MilliValue: 100
  ApproxValue: 0.1
  SlowValue: 0.1
Quantity: 0.0001
  MilliValue: 1
  ApproxValue: 0.0001
  SlowValue: 0.0001
Quantity: 0.000001
  MilliValue: 1
  ApproxValue: 1e-06
  SlowValue: 1e-06
Quantity: 0.0000000001
  MilliValue: 1
  ApproxValue: 1e-09
  SlowValue: 1e-09
Quantity: 0.00000000001
  MilliValue: 1
  ApproxValue: 1e-09
  SlowValue: 1e-09
```

### 2025-09-19T13:10:46Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-3312141931)

/retitle FairSharing.Weight sensitive to high and low values

- 2025-09-19T13:10:49Z · @k8s-ci-robot changed the title from "FairSharing.Weight sensitive to high values"
- 2025-09-22T12:34:18Z · @k8s-ci-robot closed this (completed)

### 2025-09-24T09:44:05Z · @gabesaba commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-3327485372)

/reopen

fixed the high-value sensitivity, but not low-value

- 2025-09-24T09:44:09Z · @k8s-ci-robot reopened this
- 2025-09-24T09:44:10Z · @k8s-ci-robot (bot): @gabesaba: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-3327485656)
- 2025-09-24T09:57:14Z · @gabesaba referenced in PR [#6986](https://github.com/kubernetes-sigs/kueue/pull/6986)

### 2025-09-24T11:39:09Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-3327990371)

Does it also mean we should use [AsApproximateFloat64](https://github.com/kubernetes/apimachinery/blob/v0.34.1/pkg/api/resource/quantity.go#L467) [¶](https://pkg.go.dev/k8s.io/apimachinery/pkg/api/resource#Quantity.AsApproximateFloat64) instead of [AsFloat64Slow](https://github.com/kubernetes/apimachinery/blob/v0.34.1/pkg/api/resource/quantity.go#L488) [¶](https://pkg.go.dev/k8s.io/apimachinery/pkg/api/resource#Quantity.AsFloat64Slow)?

### 2025-09-24T12:26:06Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4247#issuecomment-3328168025)

I don't think so. There are still some small precision issues (you can play around with code below). Especially if we can get #6983 working, so that this call isn't on hot-path

```
func same(t *testing.T, q string) {
	quantity := resource.MustParse(q)

	if quantity.AsApproximateFloat64() != quantity.AsFloat64Slow() {
		t.Error(q, quantity.AsApproximateFloat64(), quantity.AsFloat64Slow())
	}
}

func TestSame(t *testing.T) {
	//for i := range 1_000_000_000 {
	for i := range 1_000 {
		floatStr := fmt.Sprintf("0.%09d", i)
		same(t, floatStr)
	}
}

```

```
    fair_sharing_test.go:788: 0.000000003 3.0000000000000004e-09 3e-09
    fair_sharing_test.go:788: 0.000000006 6.000000000000001e-09 6e-09
    fair_sharing_test.go:788: 0.000000007 7.000000000000001e-09 7e-09
    fair_sharing_test.go:788: 0.000000009 9.000000000000001e-09 9e-09
    fair_sharing_test.go:788: 0.000000011 1.1000000000000001e-08 1.1e-08
    fair_sharing_test.go:788: 0.000000012 1.2000000000000002e-08 1.2e-08
    fair_sharing_test.go:788: 0.000000014 1.4000000000000001e-08 1.4e-08
    fair_sharing_test.go:788: 0.000000015 1.5000000000000002e-08 1.5e-08
    fair_sharing_test.go:788: 0.000000018 1.8000000000000002e-08 1.8e-08
    fair_sharing_test.go:788: 0.000000021 2.1000000000000003e-08 2.1e-08
    fair_sharing_test.go:788: 0.000000022 2.2000000000000002e-08 2.2e-08
    fair_sharing_test.go:788: 0.000000024 2.4000000000000003e-08 2.4e-08
    fair_sharing_test.go:788: 0.000000025 2.5000000000000002e-08 2.5e-08
    fair_sharing_test.go:788: 0.000000028 2.8000000000000003e-08 2.8e-08
    fair_sharing_test.go:788: 0.000000030 3.0000000000000004e-08 3e-08
    fair_sharing_test.go:788: 0.000000033 3.3000000000000004e-08 3.3e-08
```

- 2025-09-25T11:34:26Z · @k8s-ci-robot closed this (completed)
