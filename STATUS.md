# Wiki status

`scripts/lint_wiki.py --report STATUS.md` writes this file after each data collection. Do not edit it.

The wiki can contain errors. The code is the truth. This file lists what a script can find:
code links, file paths, labels, metrics, feature gates and PR states that disagree with the code at HEAD.
A page can be wrong also when this file lists nothing for it.

- Date: 2026-12-09
- Kueue commit: [`631bb41e4eeb`](https://github.com/kubernetes-sigs/kueue/commit/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113)
- Pages: 87. Pages checked against the code (`x-code-commit`): 0.
- Fact findings: 5 on 3 pages. `issue-state` 1, `gate-missing` 1, `path-missing` 1, `code-missing` 1, `pr-state` 1.
- Format: 0 errors, 0 warnings.

## Pages in audit order

"Checked at" is the `x-code-commit` of the page: the Kueue commit that an audit checked the full page against.
If an audit did not check the page, it shows the commit of the code links of the page.
"Code changes" is the number of Kueue commits after that commit that changed the code of the page.

| Page | Checked at | Code changes | Fact findings |
| :--- | :--- | ---: | ---: |
| [multikueue](wiki/multikueue.md) | not checked (links at `aa00a099`) | 2 | 3 |
| [job-framework-interface](wiki/job-framework-interface.md) | not checked (links at `272f3f31`) | 0 | 1 |
| [provisioning-request](wiki/provisioning-request.md) | not checked (links at `272f3f31`) | 0 | 1 |
| [security-authn-authz](wiki/security-authn-authz.md) | not checked (links at `aa00a099`) | 1 | 0 |
| [review-practices](wiki/review-practices.md) | not checked (links at `aa00a099`) | 1 | 0 |
| [kueue-overview](wiki/kueue-overview.md) | not checked (links at `272f3f31`) | 1 | 0 |
| [workload-aware-scheduling](wiki/workload-aware-scheduling.md) | not checked (links at `272f3f31`) | 1 | 0 |
| [architecture](wiki/architecture.md) | not checked (links at `272f3f31`) | 1 | 0 |
| [cache-architecture](wiki/cache-architecture.md) | not checked (links at `aa00a099`) | 1 | 0 |
| [build-system](wiki/build-system.md) | not checked (links at `272f3f31`) | 1 | 0 |
| [release-process](wiki/release-process.md) | not checked (links at `aa00a099`) | 1 | 0 |
| [testing-e2e](wiki/testing-e2e.md) | not checked (links at `272f3f31`) | 1 | 0 |
| [testing-integration](wiki/testing-integration.md) | not checked (links at `272f3f31`) | 1 | 0 |
| [testing-performance](wiki/testing-performance.md) | not checked (links at `aa00a099`) | 1 | 0 |
| [testing](wiki/testing.md) | not checked (links at `272f3f31`) | 1 | 0 |
| [workload-priority](wiki/workload-priority.md) | not checked (links at `aa00a099`) | 1 | 0 |
| [metrics](wiki/metrics.md) | not checked (links at `272f3f31`) | 1 | 0 |
| [security](wiki/security.md) | not checked (links at `aa00a099`) | 1 | 0 |
| [topology-aware-scheduling](wiki/topology-aware-scheduling.md) | not checked (links at `272f3f31`) | 1 | 0 |
| [wait-for-pods-ready](wiki/wait-for-pods-ready.md) | not checked (links at `aa00a099`) | 1 | 0 |
| [security-code-patterns](wiki/security-code-patterns.md) | not checked (no code links) |  | 0 |
| [security-denial-of-service](wiki/security-denial-of-service.md) | not checked (no code links) |  | 0 |
| [security-injection-and-input-validation](wiki/security-injection-and-input-validation.md) | not checked (no code links) |  | 0 |
| [security-best-practices](wiki/security-best-practices.md) | not checked (no code links) |  | 0 |
| [security-information-disclosure](wiki/security-information-disclosure.md) | not checked (links at `aa00a099`) | 0 | 0 |
| [security-supply-chain](wiki/security-supply-chain.md) | not checked (links at `aa00a099`) | 0 | 0 |
| [api-versions](wiki/api-versions.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [borrowing-and-lending](wiki/borrowing-and-lending.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [cluster-queue](wiki/cluster-queue.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [cohort](wiki/cohort.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [local-queue-defaulting](wiki/local-queue-defaulting.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [local-queue](wiki/local-queue.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [resource-flavor](wiki/resource-flavor.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [workload](wiki/workload.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [dynamic-quota-orchestration](wiki/dynamic-quota-orchestration.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [admission-fair-sharing](wiki/admission-fair-sharing.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [configurable-preemptions](wiki/configurable-preemptions.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [fair-sharing](wiki/fair-sharing.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [preemption-cost](wiki/preemption-cost.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [controller-manager](wiki/controller-manager.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [workload-garbage-collection](wiki/workload-garbage-collection.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [workload-lifecycle](wiki/workload-lifecycle.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [workload-max-execution-time](wiki/workload-max-execution-time.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integration-plain-pod](wiki/integration-plain-pod.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [pod-group](wiki/pod-group.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [labels-and-annotations](wiki/labels-and-annotations.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [code-quality](wiki/code-quality.md) | not checked (links at `aa00a099`) | 0 | 0 |
| [deployment](wiki/deployment.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [kep-index](wiki/kep-index.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [admission-check](wiki/admission-check.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [admission-gated-by-annotation](wiki/admission-gated-by-annotation.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [admission](wiki/admission.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [concurrent-admission](wiki/concurrent-admission.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [gang-scheduling](wiki/gang-scheduling.md) | not checked (links at `aa00a099`) | 0 | 0 |
| [queueing-strategy](wiki/queueing-strategy.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [scheduler-internals](wiki/scheduler-internals.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [workload-resource-adjustment](wiki/workload-resource-adjustment.md) | not checked (links at `aa00a099`) | 0 | 0 |
| [dashboard](wiki/dashboard.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [debugging-guide](wiki/debugging-guide.md) | not checked (links at `aa00a099`) | 0 | 0 |
| [experimental-tools](wiki/experimental-tools.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [failure-recovery](wiki/failure-recovery.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [importer](wiki/importer.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [kueuectl](wiki/kueuectl.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [performance-and-scale](wiki/performance-and-scale.md) | not checked (links at `aa00a099`) | 0 | 0 |
| [unadmitted-workloads-observability](wiki/unadmitted-workloads-observability.md) | not checked (links at `aa00a099`) | 0 | 0 |
| [visibility-api](wiki/visibility-api.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [feature-gates](wiki/feature-gates.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [glossary](wiki/glossary.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integrations](wiki/integrations.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [preemption](wiki/preemption.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [webhooks](wiki/webhooks.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [configuration-api](wiki/configuration-api.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [dra](wiki/dra.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [manage-jobs-selectively](wiki/manage-jobs-selectively.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [resource-transformer](wiki/resource-transformer.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integration-appwrapper](wiki/integration-appwrapper.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integration-argo-workflow](wiki/integration-argo-workflow.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integration-batchjob](wiki/integration-batchjob.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integration-jobset](wiki/integration-jobset.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integration-kubeflow](wiki/integration-kubeflow.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integration-leaderworkerset](wiki/integration-leaderworkerset.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integration-rayjob](wiki/integration-rayjob.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integration-spark](wiki/integration-spark.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integration-statefulset](wiki/integration-statefulset.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [integration-trainjob](wiki/integration-trainjob.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [multikueue-orchestrated-preemption](wiki/multikueue-orchestrated-preemption.md) | not checked (links at `272f3f31`) | 0 | 0 |
| [elastic-jobs](wiki/elastic-jobs.md) | not checked (links at `272f3f31`) | 0 | 0 |

## Fact findings

### [multikueue](wiki/multikueue.md)

- L385 `gate-missing`: feature gate `MultiKueueManagerQuotaAutomation` is not registered at HEAD
- L388 `path-missing`: `pkg/controller/admissionchecks/multikueue/clusterqueue.go` does not exist at HEAD
- L710 `code-missing`: `pkg/controller/admissionchecks/multikueue/clusterqueue.go` does not exist at HEAD

### [job-framework-interface](wiki/job-framework-interface.md)

- L421 `issue-state`: issue #16457 is closed; the text says that it is open

### [provisioning-request](wiki/provisioning-request.md)

- L191 `pr-state`: PR #20155 is closed; the text says that it is open
