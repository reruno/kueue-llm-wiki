---
kind: issue
number: 1601
title: "Utilize and expose functions for starting up the manager"
url: "https://github.com/kubernetes-sigs/kueue/issues/1601"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2024-01-17T17:31:33Z
updated: 2026-01-31T09:19:43Z
closed: 2026-01-31T09:19:42Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 28
---

# Issue #1601: Utilize and expose functions for starting up the manager

## Description

**What would you like to be cleaned**:
I would like to utilize and expose the below functions for starting up the manager:
We can probably cut an `initialize` package under the `pkg` directory, and then we can put the below functions there.

https://github.com/kubernetes-sigs/kueue/blob/60177bf1ace328629bafae6ac3dcbe9ff5568aac/cmd/kueue/main.go#L194

https://github.com/kubernetes-sigs/kueue/blob/60177bf1ace328629bafae6ac3dcbe9ff5568aac/cmd/kueue/main.go#L221

https://github.com/kubernetes-sigs/kueue/blob/60177bf1ace328629bafae6ac3dcbe9ff5568aac/cmd/kueue/main.go#L317

https://github.com/kubernetes-sigs/kueue/blob/60177bf1ace328629bafae6ac3dcbe9ff5568aac/cmd/kueue/main.go#L343

https://github.com/kubernetes-sigs/kueue/blob/60177bf1ace328629bafae6ac3dcbe9ff5568aac/cmd/kueue/main.go#L365

https://github.com/kubernetes-sigs/kueue/blob/60177bf1ace328629bafae6ac3dcbe9ff5568aac/cmd/kueue/main.go#L369

https://github.com/kubernetes-sigs/kueue/blob/60177bf1ace328629bafae6ac3dcbe9ff5568aac/cmd/kueue/main.go#L373

https://github.com/kubernetes-sigs/kueue/blob/60177bf1ace328629bafae6ac3dcbe9ff5568aac/cmd/kueue/main.go#L403

**Why is this needed**:

When the platform developers implement the managers for the in-house custom jobs, they can avoid copying and pasting those functions to their manager.

## Timeline

- 2024-01-17T17:31:33Z · @tenzen-y labels: added `kind/cleanup`

### 2024-01-17T17:31:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-1896276922)

/assign

- 2024-01-17T17:31:43Z · @k8s-ci-robot assigned @tenzen-y

### 2024-01-17T18:14:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-1896354153)

Some of them don't seem to be necessary for a custom integration, unless you are essentially forking kueue?

My general recommendation would be run the custom integration in a separate binary that can be released independently, similar to https://github.com/kubernetes-sigs/kueue/blob/main/cmd/experimental/podtaintstolerations/main.go

### 2024-01-17T18:24:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-1896380060)

> My general recommendation would be run the custom integration in a separate binary that can be released independently, similar to https://github.com/kubernetes-sigs/kueue/blob/main/cmd/experimental/podtaintstolerations/main.go

Yes, I meant a separate binary. Currently, separate main function can not import functions like `setupProbeEndpoints` since those functions aren't exported.

It means that the platform developer implements the main function like the following:
I would like to avoid copying these similar functions. @alculquicondor Does this make sense?

```golang
func main() {
...
	ctx := ctrl.SetupSignalHandler()
	setupIndexes(ctx, mgr)
	setupProbeEndpoints(mgr)
	go setupControllers(mgr, certsReady, &cfg)

	setupLog.Info("starting manager")
	if err := mgr.Start(ctx); err != nil {
		setupLog.Error(err, "could not run manager")
		os.Exit(1)
	}

func setupIndexes(ctx context.Context, mgr ctrl.Manager) {
	err := jobframework.ForEachIntegration(func(name string, cb jobframework.IntegrationCallbacks) error {
		if err := cb.SetupIndexes(ctx, mgr.GetFieldIndexer()); err != nil {
			return fmt.Errorf("integration %s: %w", name, err)
		}
		return nil
	})
	if err != nil {
		setupLog.Error(err, "unable to setup jobs indexes")
	}
}

func setupProbeEndpoints(mgr ctrl.Manager) {
	defer setupLog.Info("probe endpoints are configured on healthz and readyz")

	if err := mgr.AddHealthzCheck("healthz", healthz.Ping); err != nil {
		setupLog.Error(err, "unable to set up health check")
		os.Exit(1)
	}
	if err := mgr.AddReadyzCheck("readyz", healthz.Ping); err != nil {
		setupLog.Error(err, "unable to set up ready check")
		os.Exit(1)
	}
}

func setupControllers(mgr ctrl.Manager, certsReady chan struct{}, cfg *configapi.Configuration) {
...
	opts := []jobframework.Option{
		jobframework.WithManageJobsWithoutQueueName(cfg.ManageJobsWithoutQueueName),
		jobframework.WithWaitForPodsReady(waitForPodsReady(cfg)),
	}
	err := jobframework.ForEachIntegration(func(name string, cb jobframework.IntegrationCallbacks) error {
		log := setupLog.WithValues("jobFrameworkName", name)
		if err := cb.NewReconciler(
			mgr.GetClient(),
			mgr.GetEventRecorderFor(fmt.Sprintf("%s-%s-controller", name, constants.ManagerName)),
			opts...,
...
	if err != nil {
		os.Exit(1)
	}
	// +kubebuilder:scaffold:builder
}

func waitForPodsReady(cfg *configapi.Configuration) bool {
	return cfg.WaitForPodsReady != nil && cfg.WaitForPodsReady.Enable
}
```

### 2024-01-17T18:41:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-1896427934)

oh I see. So you have a single binary to add multiple integrations. Then it might make sense to export things like `SetupIndexes` and `SetupControllers`.

But I don't think you should be using Kueue's Configuration API. You should probably have your own.

### 2024-01-17T18:51:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-1896441416)

> oh I see. So you have a single binary to add multiple integrations. Then it might make sense to export things like SetupIndexes and SetupControllers.

Yes, I will expose the only needed functions.

> But I don't think you should be using Kueue's Configuration API. You should probably have your own.

In my env, I deployed another ConfigMap embedded [Kueue Config](https://github.com/kubernetes-sigs/kueue/blob/d21995757b9307aaa4cf8c8caad60dd8a3557fda/config/components/manager/controller_manager_config.yaml#L1-L2) to cluster and then the another Kueue Config is mounted on the inhouse kueue manager.

It means that I have 2 configMaps embedded kueue config.

### 2024-01-17T18:59:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-1896452541)

I think we shouldn't make the same assumption in the exported functions. The functions could take some specific fields.

### 2024-01-17T19:18:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-1896478043)

> I think we shouldn't make the same assumption in the exported functions. The functions could take some specific fields.

Maybe, I couldn't understand correctly what you want to mean.

> But I don't think you should be using Kueue's Configuration API. You should probably have your own.

Does this mean that you suggested not mounting another Kueue's Configuration on the in-house Kueue manager?
Or you meant that we shouldn't expose functions with Kueue's Configuration as args?

### 2024-01-17T19:19:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-1896480465)

I think we should export something like `SetupControllers(mgr ctrl.Manager, certsReady chan struct{}, opts... jobframework.Options)`, without making assumptions about how your configuration API looks like.

### 2024-01-17T19:21:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-1896487014)

> I think we should export something like `SetupControllers(mgr ctrl.Manager, certsReady chan struct{}, opts... jobframework.Options)`, without making assumptions about how your configuration API looks like.

Ah, it makes sense. Thank you for the clarifications!

- 2024-01-22T11:20:10Z · @tenzen-y referenced in PR [#1630](https://github.com/kubernetes-sigs/kueue/pull/1630)
- 2024-01-26T20:12:20Z · @tenzen-y referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)

### 2024-02-07T14:05:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-1932120503)

@tenzen-y I see https://github.com/kubernetes-sigs/kueue/pull/1630 merged. Is there more to do, or we can close?

### 2024-02-07T14:07:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-1932125654)

> @tenzen-y I see #1630 merged. Is there more to do, or we can close?

I'm still working on this, but I'm not sure if we can finalize this by the deadline for v0.6.

- 2024-05-05T02:16:18Z · @tenzen-y referenced in PR [#2130](https://github.com/kubernetes-sigs/kueue/pull/2130)
- 2024-05-07T15:45:27Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-2098771871)
- 2024-05-07T15:45:29Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-05-07T15:46:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-2098773953)

/remove-lifecycle stale

- 2024-05-07T15:46:31Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-08-05T16:34:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-2269473906)
- 2024-08-05T16:35:00Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-08-05T16:36:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-2269477183)

/remove-lifecycle stale

- 2024-08-05T16:36:56Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-11-03T17:28:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-2453504331)
- 2024-11-03T17:28:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-11-04T06:22:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-2453903857)

/remove-lifecycle stale

- 2024-11-04T06:22:23Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-02-02T06:41:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-2629267682)
- 2025-02-02T06:41:06Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-02T08:24:10Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-2629295623)

/remove-lifecycle stale

- 2025-02-02T08:24:13Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-05-03T08:54:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-2848527640)
- 2025-05-03T08:54:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-06T06:26:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-2853415378)

/remove-lifecycle stale

- 2025-05-06T06:26:49Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-04T07:02:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-3149379789)
- 2025-08-04T07:02:38Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-09-03T07:04:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-3247953331)
- 2025-09-03T07:04:37Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-09-03T07:46:21Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-3248082857)

/remove-lifecycle rotten

- 2025-09-03T07:46:23Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-12-02T07:53:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-3600699817)
- 2025-12-02T07:53:28Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-01T08:35:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-3703418428)
- 2026-01-01T08:35:14Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-31T09:19:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-3827977943)
- 2026-01-31T09:19:42Z · @k8s-ci-robot closed this (not_planned)
- 2026-01-31T09:19:43Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1601#issuecomment-3827978096)
