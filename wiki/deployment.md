---
type: Guide
title: Deployment
description: "How to install Kueue: the kustomize overlays under config/, the Helm chart and its main values, the certificate options, and the optional components."
tags: [developer-workflow]
sources:
  - id: config-default-kustomization.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/default/kustomization.yaml
  - id: config-alpha-enabled-manager_config_patch.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/alpha-enabled/manager_config_patch.yaml
  - id: Makefile-artifacts
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L416-L430
  - id: charts-kueue-values.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/charts/kueue/values.yaml
  - id: charts-kueue-templates-manager-manager-config.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/charts/kueue/templates/manager/manager-config.yaml#L25-L37
  - id: charts-kueue-templates-_helpers.tpl
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/charts/kueue/templates/_helpers.tpl#L116-L125
  - id: apis-config-v1beta2-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/defaults.go#L98-L103
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/configuration_types.go#L108-L112
  - id: cmd-kueue-app-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L178-L213
  - id: pkg-util-cert-cert.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/cert/cert.go#L63-L132
  - id: site-content-en-docs-tasks-manage-productization-cert_manager.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/site/content/en/docs/tasks/manage/productization/cert_manager.md
  - id: config-components-prometheus-monitor.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/components/prometheus/monitor.yaml
  - id: config-components-visibility
    resource: https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/components/visibility
  - id: hack-processing-plan.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/processing-plan.yaml
  - id: pr-16312
    resource: https://github.com/kubernetes-sigs/kueue/pull/16312
  - id: issue-21339
    resource: https://github.com/kubernetes-sigs/kueue/issues/21339
  - id: charts-kueue-templates-prometheus-monitor.yaml-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/charts/kueue/templates/prometheus/monitor.yaml#L31-L40
  - id: charts-kueue-README.md-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/charts/kueue/README.md#L328
  - id: pr-19898
    resource: https://github.com/kubernetes-sigs/kueue/pull/19898
  - id: charts-kueue-templates-webhook-manifests.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/charts/kueue/templates/webhook/manifests.yaml#L53-L56
  - id: pr-21301
    resource: https://github.com/kubernetes-sigs/kueue/pull/21301
  - id: pr-21488
    resource: https://github.com/kubernetes-sigs/kueue/pull/21488
generated: { by: kueue-llm-wiki/claude, at: "2026-12-25T09:45:02Z" }
x-code-commit: "48134195f871750f3274c47794605e682c3b5000"
---

# Deployment

Kueue has two install paths: kustomize manifests under `config/` and the Helm chart under `charts/kueue`. Both come from the same generated files, so they install the same objects. This page describes the layout and the options of each path. Most code links are at commit `0d9e89905`. An audit checked them against commit `48134195f`.

## Where the manifests come from

The flow has three steps. `make manifests` writes the CRDs, the `manager-role` ClusterRole and the webhook configurations into `config/components`. `make update-helm` turns the same files into chart templates and adds the Helm conditions and names that `hack/processing-plan.yaml` defines[^hack-processing-plan.yaml]. `make artifacts` then renders the overlays into release files, and `make helm-chart-package` packages the chart. Edit the Go markers or the kustomize components, never the generated chart templates. [build-system](build-system.md#generated-code-and-manifests) has the details. `make verify-kustomization-resources` checks that each manifest that the chart ships is also in a kustomization.

## Kustomize layout

### Components

`config/components/` has one folder for each part of the install:

| Component | Content |
|---|---|
| `crd` | The CRDs (`bases/`), with the conversion webhook patches. `crd/alpha` has the alpha CRDs (`apis/kueue/v1alpha1`). |
| `rbac` | `manager-role`, the leader-election Role, the editor and viewer ClusterRoles for each resource, and the bindings. |
| `manager` | The `controller-manager` Deployment and `controller_manager_config.yaml` (the `Configuration` object). |
| `webhook` | The webhook configurations and the `webhook-service`. |
| `internalcert` | The empty Secrets that the internal cert rotator fills: the webhook cert and the visibility server cert. |
| `certmanager` | The cert-manager `Issuer` and `Certificate` objects for the webhook, metrics and visibility server. |
| `visibility` | The `v1beta2.visibility.kueue.x-k8s.io` APIService, the `visibility-server` Service (port 443 to 8082), and the `visibility-server-auth-reader` RoleBinding in `kube-system`. |
| `visibility-apf` | A `FlowSchema` and a `PriorityLevelConfiguration` for visibility API requests. |
| `prometheus` | A `ServiceMonitor` and a Role for Prometheus. |
| `kueueviz` | The KueueViz backend and frontend. See [dashboard](dashboard.md). |
| `networkpolicy` | Ingress NetworkPolicies for the manager and KueueViz. |
| `map` | `MutatingAdmissionPolicy` objects, for example `clear-nominated-cluster-names` for MultiKueue. |

### Overlays

`make artifacts` renders each overlay into one release file. It also renders the experimental `kueue-priority-booster` config[^Makefile-artifacts]. Before PR #21370, it also rendered the `kueue-populator` config. That PR moved the populator to the `kubernetes-sigs/kueue-addons` repository:

| Overlay | Release file | Content |
|---|---|---|
| `config/default` | `manifests.yaml` | Namespace `kueue-system`, name prefix `kueue-`. Resources: `crd`, `rbac`, `manager`, `internalcert`, `visibility`, `webhook` and the metrics Service. Patches add the config, webhook, visibility and metrics ports to the Deployment[^config-default-kustomization.yaml]. |
| `config/dev` | `manifests-dev.yaml` | `default` with `--zap-devel` and `--zap-log-level=3`. |
| `config/alpha-enabled` | `manifests-alpha-enabled.yaml` | `default` plus the alpha CRDs, with `--feature-gates=AllAlpha=true,AllBeta=true,DisableWaitForPodsReady=false` and `--zap-log-level=2`[^config-alpha-enabled-manager_config_patch.yaml]. |
| `config/prometheus` | `prometheus.yaml` | The `ServiceMonitor` and its Role. Apply it after `manifests.yaml`. |
| `config/visibility-apf` | `visibility-apf.yaml` | The visibility API Priority and Fairness objects. |
| `config/kueueviz` | `kueueviz.yaml` | KueueViz with a separate Ingress for the backend and the frontend. |
| `config/kueueviz-single-host` | `kueueviz-single-host.yaml` | KueueViz with one path-routed Ingress. |
| `config/networkpolicy` | `network-policies.yaml` | The NetworkPolicies. See [security-authn-authz](security-authn-authz.md#opt-in-networkpolicies-pr-14142). |
| `config/components/map` | `workload-map.yaml` | The MutatingAdmissionPolicies. |
| `config/components/crd/alpha` | `alpha-crds.yaml` | Only the alpha CRDs. |

`make deploy` sets the images of the current build in the kustomizations and applies `config/default` with server-side apply. `make prometheus` applies `config/prometheus`.

## Helm chart

The chart is `charts/kueue`. `Chart.yaml` has the chart version (`APP_VERSION`) and the app version (`RELEASE_VERSION`). `make prepare-release-branch` writes both. `values.schema.json` validates the values. `charts/kueue/tests` has helm-unittest suites, and `make verify` runs them. Released charts are OCI artifacts at `oci://registry.k8s.io/kueue/charts/kueue`.

### Important values

| Value | Default | Effect |
|---|---|---|
| `controllerManager.featureGates` | `[]` | A list of `{name, enabled}`. The chart renders it as one `--feature-gates=` flag[^charts-kueue-templates-_helpers.tpl]. |
| `managerConfig` | `{}` | The manager `Configuration`. It takes only `mode`, `structuredOverrides` and `controllerManagerConfigYaml`. The defaults are in `templates/manager/_config.tpl`. `structuredOverrides` merges into the defaults. `controllerManagerConfigYaml` replaces them[^pr-16312]. See [architecture](architecture.md#configuring-the-manager-through-helm). |
| `controllerManager.replicas` | `1` | Manager replicas. Leader election is on in the default config. |
| `controllerManager.manager.image.repository`, `.tag`, `.pullPolicy` | staging registry, `main`, `Always` | A release chart sets `registry.k8s.io/kueue/kueue` and the release tag. |
| `controllerManager.manager.logLevel` | `2` | The `--zap-log-level` flag. |
| `controllerManager.manager.resources` | requests 500m CPU and 512Mi, limits 2 CPU and 512Mi | Manager resources. |
| `controllerManager.hostNetwork`, `dnsPolicy`, `strategy` | `false`, `""`, `{}` | For clusters where the API server reaches webhooks through node IPs. With host network, set `strategy.rollingUpdate.maxSurge: 0`. |
| `controllerManager.podDisruptionBudget.enabled` | `false` | Adds a PodDisruptionBudget with `minAvailable: 1`. |
| `enableCertManager`, `certManager.issuerRef` | `false`, `{}` | Use cert-manager for certificates (see below). |
| `enablePrometheus`, `metrics.prometheusNamespace`, `metrics.serviceMonitor.tlsConfig` | `false`, `monitoring`, `{}` | Add the `ServiceMonitor` and its Role. |
| `metrics.serviceMonitor.authorization` | `{}` | An `authorization` block for the ServiceMonitor endpoint, for example `type: Bearer` and `credentials: {name, key}` of a Secret in the release namespace. When set, the chart renders `authorization` and omits `bearerTokenFile`. When empty, the endpoint keeps `bearerTokenFile: /var/run/secrets/kubernetes.io/serviceaccount/token`.[^charts-kueue-templates-prometheus-monitor.yaml-354e] Use it when Prometheus sets `arbitraryFSAccessThroughSMs.deny: true`, because the Prometheus Operator then rejects a ServiceMonitor with `bearerTokenFile`.[^issue-21339] Added by [PR #21411](https://github.com/kubernetes-sigs/kueue/pull/21411). PR #21488 backported it to the release-0.21 chart.[^pr-21488] |
| `enableVisibilityAPF` | `false` | Add the visibility FlowSchema and PriorityLevelConfiguration. |
| `enableVisibilityAuthReaderRoleBinding` | `true` | Create the RoleBinding in `kube-system`. Set `false` when a GitOps project cannot write to `kube-system`, and create it out of band. |
| `enableMutatingAdmissionPolicy` | `false` | Install the MutatingAdmissionPolicy that clears `nominatedClusterNames` (Kubernetes 1.36+). |
| `enableKueueViz`, `kueueViz.*` | `false` | Install KueueViz with its images, Ingress and authentication settings. |
| `enableAlphaAPIs` | `false` | Install the alpha CRDs, for example DynamicQuotaOrchestrator and CapacityProvider. |
| `networkPolicy.enabled`, `networkPolicy.extraIngress` | `false`, `[]` | Install the ingress NetworkPolicies. They are skipped for the manager when `hostNetwork` is on. |
| `webhookService.ipDualStack.enabled` | `false` | Dual-stack webhook Service. |
| `mutatingWebhook.reinvocationPolicy` | `Never` | The reinvocation policy of the mutating webhooks. |
| `integrationWebhooks.objectSelector` | `{}` | An `objectSelector` for the mutating and validating webhooks of the job integrations. It does not apply to the webhooks of the Kueue API group or to the Pod webhooks. Empty means no selector. Use it so that objects that Kueue does not manage do not depend on the Kueue webhook server.[^charts-kueue-README.md-354e] The chart templates add the selector to each integration webhook.[^charts-kueue-templates-webhook-manifests.yaml] Added on main by PR #19898.[^pr-19898] PR #21301 backported it to the release-0.21 chart.[^pr-21301] |

Sources: `charts/kueue/values.yaml`[^charts-kueue-values.yaml]. `charts/kueue/README.md` lists every value; `make generate-helm-docs` generates it.

Feature gates have two inputs. The chart passes `controllerManager.featureGates` on the command line. The `Configuration` also has a `featureGates` map, but Kueue does not accept both at the same time[^apis-config-v1beta2-configuration_types.go]. Use one of them.

## Certificates

The manager serves the admission webhooks, the CRD conversion webhook (`/convert`), the metrics endpoint and the visibility API over TLS. Kueue supports two certificate sources.

### Internal certificate management (default)

`internalCertManagement.enable` defaults to `true`. The default `webhookServiceName` is `kueue-webhook-service` and the default `webhookSecretName` is `kueue-webhook-server-cert`[^apis-config-v1beta2-defaults.go]. The Helm chart sets both names from the release name.

At startup, `cmd/kueue/app/server.go` calls `cert.BootstrapCerts` before it creates the main manager[^cmd-kueue-app-server.go]. `BootstrapCerts` starts a small manager with a cert rotator (`open-policy-agent/cert-controller`). The rotator creates a self-signed CA (`kueue-ca`), writes the serving cert into the Secret, and injects the CA bundle into the webhook configurations and the conversion CRDs (ClusterQueue, Cohort, LocalQueue, MultiKueueCluster, Workload). If `VisibilityOnDemand` is on, a second rotator does the same for the visibility server Secret and the APIService. The function returns only when all certs are ready, so the main manager never starts with an empty CA bundle[^pkg-util-cert-cert.go]. After that, `ManageCerts` and `ManageVisibilityCerts` add rotators to the main manager for rotation.

The RBAC for the rotator is scoped to the object names without a prefix (`mutating-webhook-configuration`, `validating-webhook-configuration`, the five CRDs, the visibility APIService). Each installer adds its own prefix: kustomize through `namePrefix` and Helm through `kueue.fullname`.

### cert-manager

With Helm, set `enableCertManager: true`. The chart then:

- writes `internalCertManagement.enable: false` into the manager config, if the config does not set `internalCertManagement` itself[^charts-kueue-templates-manager-manager-config.yaml];
- installs a self-signed `Issuer` and `Certificate` objects for the webhook, metrics and visibility server, or uses `certManager.issuerRef` instead of its own `Issuer`;
- adds `cert-manager.io/inject-ca-from` to the CRDs, the webhook configurations and the APIService.

With kustomize, there is no ready overlay. Set `internalCertManagement.enable: false` in the configuration, remove `../components/internalcert` from `config/default/kustomization.yaml`, and uncomment the `[CERTMANAGER]` sections there and in `config/components/crd/kustomization.yaml`[^site-content-en-docs-tasks-manage-productization-cert_manager.md]. The e2e suite `test-e2e-certmanager` uses `test/e2e/config/certmanager` as an example.

## Metrics and Prometheus

The manager serves metrics on `:8443` over HTTPS (`metrics.bindAddress`). The `controller-manager-metrics-service` exposes the port. By default the endpoint requires authentication and authorization. Under the Alpha `MetricsAccessControl` gate, `metrics.accessControlMode: None` removes this check on a loopback listener only (see [security-authn-authz](security-authn-authz.md#metrics-listener-opting-out-of-authentication)).

The kustomize `ServiceMonitor` scrapes `/metrics` on the `https` port with the Pod service account token and `insecureSkipVerify: true`[^config-components-prometheus-monitor.yaml]. With cert-manager, uncomment the `[PROMETHEUS-WITH-CERTS]` patch in `config/components/prometheus/kustomization.yaml`. The patch makes Prometheus verify the cert in the `metrics-server-cert` Secret. In the chart, `enablePrometheus: true` adds the same `ServiceMonitor`. The chart verifies the metrics cert from cert-manager when `enableCertManager` is on, and skips the check otherwise. If you set `metrics.serviceMonitor.tlsConfig`, the chart uses it instead, and adds `insecureSkipVerify: true` when the value does not set that key. See [metrics](metrics.md) for the metrics.

## Visibility API

The visibility API is an aggregated API server inside the manager. It starts when the `VisibilityOnDemand` gate is on (Beta, on by default since v0.9). The default install registers the `v1beta2.visibility.kueue.x-k8s.io` APIService, which points at the `visibility-server` Service (port 443 to container port 8082)[^config-components-visibility]. The manager needs the `extension-apiserver-authentication-reader` Role in `kube-system` to read the client CA. That is why the `visibility-server-auth-reader` RoleBinding is in `kube-system`. Add `visibility-apf.yaml` (or `enableVisibilityAPF`) to give visibility requests their own API Priority and Fairness level. See [visibility-api](visibility-api.md).

## Related pages

- [build-system](build-system.md) — the targets that generate the manifests and package the chart.
- [architecture](architecture.md) — the manager process and its Helm configuration.
- [security-authn-authz](security-authn-authz.md) — RBAC, NetworkPolicies and metrics access control.
- [visibility-api](visibility-api.md) — the API that the visibility components serve.
- [metrics](metrics.md) — what the Prometheus integration scrapes.
- [dashboard](dashboard.md) — KueueViz, which the `kueueviz` overlays install.
- [release-process](release-process.md) — how releases build and publish these files.

[^config-default-kustomization.yaml]: [`config/default/kustomization.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/default/kustomization.yaml)
[^issue-21339]: [issue #21339](https://github.com/kubernetes-sigs/kueue/issues/21339)
[^charts-kueue-templates-prometheus-monitor.yaml-354e]: [`charts/kueue/templates/prometheus/monitor.yaml` L31-L40](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/charts/kueue/templates/prometheus/monitor.yaml#L31-L40)
[^charts-kueue-README.md-354e]: [`charts/kueue/README.md` L328](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/charts/kueue/README.md#L328)
[^charts-kueue-templates-webhook-manifests.yaml]: [`charts/kueue/templates/webhook/manifests.yaml` L53-L56](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/charts/kueue/templates/webhook/manifests.yaml#L53-L56)
[^pr-19898]: [PR #19898](https://github.com/kubernetes-sigs/kueue/pull/19898)
[^pr-21301]: [PR #21301](https://github.com/kubernetes-sigs/kueue/pull/21301) (release-0.21 cherry-pick of PR #19898, with the release note)
[^config-alpha-enabled-manager_config_patch.yaml]: [`config/alpha-enabled/manager_config_patch.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/alpha-enabled/manager_config_patch.yaml)
[^Makefile-artifacts]: [`Makefile` L416-L430](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L416-L430)
[^charts-kueue-values.yaml]: [`charts/kueue/values.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/charts/kueue/values.yaml)
[^charts-kueue-templates-manager-manager-config.yaml]: [`charts/kueue/templates/manager/manager-config.yaml` L25-L37](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/charts/kueue/templates/manager/manager-config.yaml#L25-L37)
[^charts-kueue-templates-_helpers.tpl]: [`charts/kueue/templates/_helpers.tpl` L116-L125](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/charts/kueue/templates/_helpers.tpl#L116-L125)
[^apis-config-v1beta2-defaults.go]: [`apis/config/v1beta2/defaults.go` L98-L103](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/defaults.go#L98-L103)
[^apis-config-v1beta2-configuration_types.go]: [`apis/config/v1beta2/configuration_types.go` L108-L112](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/configuration_types.go#L108-L112)
[^cmd-kueue-app-server.go]: [`cmd/kueue/app/server.go` L178-L213](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueue/app/server.go#L178-L213)
[^pkg-util-cert-cert.go]: [`pkg/util/cert/cert.go` L63-L132](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/cert/cert.go#L63-L132)
[^site-content-en-docs-tasks-manage-productization-cert_manager.md]: [`site/content/en/docs/tasks/manage/productization/cert_manager.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/site/content/en/docs/tasks/manage/productization/cert_manager.md)
[^config-components-prometheus-monitor.yaml]: [`config/components/prometheus/monitor.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/components/prometheus/monitor.yaml)
[^config-components-visibility]: [`config/components/visibility`](https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/config/components/visibility)
[^hack-processing-plan.yaml]: [`hack/processing-plan.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/processing-plan.yaml)
[^pr-16312]: [PR #16312](https://github.com/kubernetes-sigs/kueue/pull/16312)
[^pr-21488]: [PR #21488](https://github.com/kubernetes-sigs/kueue/pull/21488) (release-0.21 cherry-pick of PR #21411)
