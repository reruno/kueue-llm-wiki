---
kind: issue
number: 4330
title: "ServiceMonitor TLS Verification Failure: Missing IP SAN in Self-Signed Certificate"
url: "https://github.com/kubernetes-sigs/kueue/issues/4330"
state: closed
state_reason: not_planned
author: sbathgate
author_association: NONE
created: 2025-02-19T19:05:38Z
updated: 2025-11-22T08:04:23Z
closed: 2025-11-22T08:04:22Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "sbathgate", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #4330: ServiceMonitor TLS Verification Failure: Missing IP SAN in Self-Signed Certificate

## Description

**What happened**:
Prometheus was unable to scrape the kueue controller-manager's metrics endpoint due to a TLS certificate verification error. The self-signed certificate used by the built-in certs did not include the IP address in its SANs, resulting in the error:  
```
tls: failed to verify certificate: x509: cannot validate certificate for xxx.xxx.xxx.xxx because it doesn’t contain any IP SANs
```
**What you expected to happen**:
The ServiceMonitor should successfully scrape the metrics endpoint over HTTPS, and Prometheus should display the metrics as "up" without any TLS errors.

**How to reproduce it (as minimally and precisely as possible)**:

1. Deploy the kueue controller-manager using the built-in self-signed certificates (not using cert-manager) and enablePrometheus.
```yaml
enablePrometheus: true
enableCertManager: false
```

3.	Observe that Prometheus logs show a TLS error similar to:
```
Get "https://xxx.xxx.xxx.xxx:8443/metrics": tls: failed to verify certificate: x509: cannot validate certificate for xxx.xxx.xxx.xxx because it doesn't contain any IP SANs
```

**Anything else we need to know?**:
The issue was resolved by specifying a serverName in the tlsConfig section of the ServiceMonitor. The serverName value must match the Common Name (or one of the SANs) on the self-signed certificate. The updated ServiceMonitor configuration could be achieved as shown below:
```
spec:
  endpoints:
  - bearerTokenFile: /var/run/secrets/kubernetes.io/serviceaccount/token
    path: /metrics
    port: https
    scheme: https
    tlsConfig:
      insecureSkipVerify: true
      serverName: {{ include "kueue.fullname" . }}-controller-manager-metrics-service.{{ .Release.Namespace }}.svc
```
By adding the serverName field, Prometheus now verifies the certificate against the expected hostname rather than the IP address, which resolved the TLS error.

**Environment**:
	•	Kubernetes version (use kubectl version): 1.27.10
	•	Kueue version (use git describe --tags --dirty --always): v0.10.1
	•	Cloud provider or hardware configuration: OpenStack Ussuri
	•	OS (e.g: cat /etc/os-release): AlmaLinux8

## Timeline

- 2025-02-19T19:05:38Z · @sbathgate labels: added `kind/bug`

### 2025-02-23T20:06:28Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4330#issuecomment-2677089276)

Wow! Thank you the report and the recommended fix.

Would you be interested in contributing a patch for this?

### 2025-02-24T07:26:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4330#issuecomment-2677613591)

+1, IIUC, we should start by adjusting the config, [`config/components/prometheus/monitor.yaml`](https://github.com/kubernetes-sigs/kueue/blob/04609d6e1b76af93529101802180b60df0b1ff41/config/components/prometheus/monitor.yaml#L14). Then, the yaml for the chart is derived by `./hack/update-helm.sh` which may require an adjustment too.

- 2025-05-25T07:53:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4330#issuecomment-2907674346)
- 2025-05-25T07:53:57Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-25T00:05:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4330#issuecomment-3002201251)
- 2025-06-25T00:05:53Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-06-25T06:23:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4330#issuecomment-3003495998)

/remove-lifecycle rotten

- 2025-06-25T06:23:27Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-09-23T06:36:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4330#issuecomment-3322619463)
- 2025-09-23T06:36:58Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-23T07:34:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4330#issuecomment-3435547301)
- 2025-10-23T07:34:59Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-23T07:35:00Z · @k8s-ci-robot labels: added `lifecycle/rotten`
- 2025-11-22T08:04:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4330#issuecomment-3566016643)
- 2025-11-22T08:04:22Z · @k8s-ci-robot closed this (not_planned)
- 2025-11-22T08:04:23Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4330#issuecomment-3566016920)
