---
kind: issue
number: 6663
title: "CrashLoopBackOff when using config/alpha-enabled due to missing AdmissionFairSharing config"
url: "https://github.com/kubernetes-sigs/kueue/issues/6663"
state: closed
state_reason: completed
author: "abhijeet-dhumal"
author_association: CONTRIBUTOR
created: 2025-08-25T15:07:29Z
updated: 2025-08-26T09:32:13Z
closed: 2025-08-26T09:32:13Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["abhijeet-dhumal", "kannon92", "mbobrovskyi"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6670]
reactions: 0
comments: 4
---

# Issue #6663: CrashLoopBackOff when using config/alpha-enabled due to missing AdmissionFairSharing config

## Description

**What happened**:

When deploying Kueue with `config/alpha-enabled` (which uses `--feature-gates=AllAlpha=true`), the controller crashes with a nil pointer dereference resulting in CrashLoopBackOff

Reference thread : https://github.com/kubernetes-sigs/kueue/pull/6597#issuecomment-3220069521

The issue occurs because:
1. `AllAlpha=true` flag enables the AdmissionFairSharing feature
2. No `admissionFairSharing` configuration is provided in the default config (commented out in `kueue-manager-config` ConfigMap)
3. `cfg.AdmissionFairSharing = nil` (no config provided)
4. Scheduler calls `CalculateEntryPenalty(requests, nil)`
5. Crash at line 49: `afs.UsageSamplingInterval.Seconds()` when `afs` is nil

**What you expected to happen**:

The controller should start successfully when using `config/alpha-enabled`, either by:
- Providing a default configuration for AdmissionFairSharing when the feature is enabled
- Gracefully handling the nil configuration case

**How to reproduce it (as minimally and precisely as possible)**:

1. Deploy Kueue using alpha-enabled configuration:
   ```bash
   kubectl apply -k config/alpha-enabled
   ```
2. Observe controller pod in CrashLoopBackOff state:
   ```bash
   kubectl get pods -n kueue-system
   kubectl logs -n kueue-system -l app=kueue-controller-manager
   ```

**Anything else we need to know?**:

**Workarounds that work:**

1. Add nil check in `pkg/util/admissionfairsharing/admission_fair_sharing.go`:
   ```go
   func CalculateEntryPenalty(totalRequests corev1.ResourceList, afs *config.AdmissionFairSharing) corev1.ResourceList {
   	// Return empty penalty if no admission fair sharing config is provided
   	if afs == nil {
   		return corev1.ResourceList{}
   	}
   	alpha := CalculateAlphaRate(
   		afs.UsageSamplingInterval.Seconds(),
   		afs.UsageHalfLifeTime.Seconds(),
   	)
   	return resource.MulByFloat(totalRequests, alpha)
   }
   ```

2. Or provide explicit AdmissionFairSharing configuration in `kueue-manager-config` ConfigMap:
   ```yaml
   admissionFairSharing:
     usageHalfLifeTime: "168h"
     usageSamplingInterval: "5m"
     resourceWeights:
       cpu: 1
       memory: 1
   ```

This affects TrainJob v2 integration testing as the controller cannot start with alpha features enabled

## Timeline

- 2025-08-25T15:07:30Z · @abhijeet-dhumal labels: added `kind/bug`
- 2025-08-25T15:08:01Z · @abhijeet-dhumal changed the title from "Controller crashes with nil pointer dereference when AllAlpha=true enables AdmissionFairSharing without config"

### 2025-08-25T16:04:45Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6663#issuecomment-3220857479)

Thank you for the report.
Would you be interested in proposing a patch?

### 2025-08-25T16:05:27Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6663#issuecomment-3220859489)

> This affects TrainJob v2 integration testing as the controller cannot start with alpha features enabled

Looking at that PR, there isn't any reason why you have to enable the alpha features. TrainJob is not under a feature gate.

### 2025-08-25T18:19:57Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6663#issuecomment-3221290852)

cc @PBundyra

- 2025-08-26T08:13:26Z · @mbobrovskyi referenced in PR [#6670](https://github.com/kubernetes-sigs/kueue/pull/6670)

### 2025-08-26T08:24:44Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6663#issuecomment-3223135478)

/assign

- 2025-08-26T08:24:46Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-08-26T09:32:13Z · @k8s-ci-robot closed this (completed)
