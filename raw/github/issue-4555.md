---
kind: issue
number: 4555
title: "Add environment variable to control logging verbosity in integration tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/4555"
state: closed
state_reason: completed
author: nasedil
author_association: CONTRIBUTOR
created: 2025-03-11T11:34:13Z
updated: 2025-03-17T08:05:52Z
closed: 2025-03-17T08:05:52Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "nasedil", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4585]
reactions: 0
comments: 14
---

# Issue #4555: Add environment variable to control logging verbosity in integration tests

## Description

**What would you like to be added**:
Add support to control logging verbosity in integration tests via environment variable.
**Why is this needed**:
Right now it's needed to change the code to change verbosity:
https://github.com/kubernetes-sigs/kueue/blob/f8015cb273f9115c34f9be32b35f7e1308c16459/test/integration/framework/framework.go#L72

## Timeline

- 2025-03-11T11:34:13Z · @nasedil labels: added `kind/feature`
- 2025-03-11T11:34:48Z · @nasedil referenced in PR [#4552](https://github.com/kubernetes-sigs/kueue/pull/4552)

### 2025-03-11T11:40:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2713829595)

/remove-kind feature
/kind cleanup

- 2025-03-11T11:40:11Z · @k8s-ci-robot labels: added `kind/cleanup`; removed `kind/feature`

### 2025-03-13T00:31:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2719440099)

Shouldn't this ginkgo option enough?

```
  --vv 
    If set, emits with maximal verbosity - includes skipped and pending tests.
```

### 2025-03-13T06:25:24Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720110026)

> Shouldn't this ginkgo option enough?
> 
> ```
>   --vv 
>     If set, emits with maximal verbosity - includes skipped and pending tests.
> ```

The `--vv` flag increasing only ginkgo verbosity. 

We already have `API_LOG_LEVEL` variable and we are using it to change testEnv verbosity. 

https://github.com/kubernetes-sigs/kueue/blob/c5dae03dc28beb0d3f47fa1da08f1134140d49fb/test/integration/framework/framework.go#L93-L97

Maybe we should set `API_LOG_LEVEL` value on `ctrl.SetLogger()` as well.

### 2025-03-13T07:00:31Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720170815)

Yeah, I think we could reuse "API_LOG_LEVEL", but the name seems confusing as it already does more than the log level to api-server. Maybe we just rename `API_LOG_LEVEL` to `INTEGRATION_VLEVEL`, and use it for kube-apiserver and kueue test code?

IIUC `API_LOG_LEVEL` is only used for integration tests anyway. Another name could be `INTEGRATION_LOG_LEVEL`.

### 2025-03-13T07:04:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720177792)

> > Shouldn't this ginkgo option enough?
> > ```
> >   --vv 
> >     If set, emits with maximal verbosity - includes skipped and pending tests.
> > ```
> 
> The `--vv` flag increasing only ginkgo verbosity.
> 
> We already have `API_LOG_LEVEL` variable and we are using it to change testEnv verbosity.
> 
> [kueue/test/integration/framework/framework.go](https://github.com/kubernetes-sigs/kueue/blob/c5dae03dc28beb0d3f47fa1da08f1134140d49fb/test/integration/framework/framework.go#L93-L97)
> 
> Lines 93 to 97 in [c5dae03](/kubernetes-sigs/kueue/commit/c5dae03dc28beb0d3f47fa1da08f1134140d49fb)
> 
>  if level, err := strconv.Atoi(os.Getenv("API_LOG_LEVEL")); err == nil && level > 0 { 
>  	f.testEnv.ControlPlane.GetAPIServer().Configure().Append("v", strconv.Itoa(level)) 
>  	f.testEnv.ControlPlane.GetAPIServer().Out = ginkgo.GinkgoWriter 
>  	f.testEnv.ControlPlane.GetAPIServer().Err = ginkgo.GinkgoWriter 
>  } 
> Maybe we should set `API_LOG_LEVEL` value on `ctrl.SetLogger()` as well.

Good point, I agree with you

### 2025-03-13T07:04:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720178458)

> Yeah, I think we could reuse "API_LOG_LEVEL", but the name seems confusing as it already does more than the log level to api-server. Maybe we just rename `API_LOG_LEVEL` to `INTEGRATION_VLEVEL`, and use it for kube-apiserver and kueue test code?
> 
> IIUC `API_LOG_LEVEL` is only used for integration tests anyway. Another name could be `INTEGRATION_LOG_LEVEL`.

+1

### 2025-03-13T07:15:11Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720200402)

/assign

- 2025-03-13T07:15:14Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-03-13T07:22:13Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720214746)

> Yeah, I think we could reuse "API_LOG_LEVEL", but the name seems confusing as it already does more than the log level to api-server. Maybe we just rename `API_LOG_LEVEL` to `INTEGRATION_VLEVEL`, and use it for kube-apiserver and kueue test code?
> 
> IIUC `API_LOG_LEVEL` is only used for integration tests anyway. Another name could be `INTEGRATION_LOG_LEVEL`.

It also used on E2E tests.

https://github.com/kubernetes-sigs/kueue/blob/c5dae03dc28beb0d3f47fa1da08f1134140d49fb/test/e2e/singlecluster/suite_test.go#L61

### 2025-03-13T07:36:27Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720242960)

Is the `API_LOG_LEVEL` used in e2e tests? Maybe for e2e tests we could have E2ETEST_LOG_LEVEL?

### 2025-03-13T07:58:28Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720290105)

> Is the `API_LOG_LEVEL` used in e2e tests? Maybe for e2e tests we could have E2ETEST_LOG_LEVEL?

Do you think we need to split between E2E and integration?

### 2025-03-13T08:02:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720297867)

Not necessarily, do you have an alternative proposal?

### 2025-03-13T08:05:20Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720305257)

Umm, I think I understand what the `API_LOG_LEVEL` variable does.

https://github.com/kubernetes-sigs/kueue/blob/c5dae03dc28beb0d3f47fa1da08f1134140d49fb/Makefile-test.mk#L45-L47

This isn’t a log level; it’s a verbosity level, and it’s disabled by default.

So we still need to keep it and create a new one.

### 2025-03-13T08:06:00Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720306970)

> Not necessarily, do you have an alternative proposal?

I think `LOG_LEVEL` is good.

### 2025-03-13T08:06:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4555#issuecomment-2720308860)

Maybe `TEST_LOG_LEVEL`?

- 2025-03-13T08:37:34Z · @mbobrovskyi referenced in PR [#4585](https://github.com/kubernetes-sigs/kueue/pull/4585)
- 2025-03-17T08:05:52Z · @k8s-ci-robot closed this (completed)
- 2025-03-23T12:08:52Z · @mbobrovskyi referenced in PR [#4756](https://github.com/kubernetes-sigs/kueue/pull/4756)
- 2025-03-23T12:30:11Z · @mbobrovskyi referenced in PR [#4757](https://github.com/kubernetes-sigs/kueue/pull/4757)
- 2026-08-18T12:41:19Z · @Singularity23x0 referenced in issue [#12629](https://github.com/kubernetes-sigs/kueue/issues/12629)
