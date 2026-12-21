---
type: Reference
title: kueuectl
description: "`kueuectl` (installable as the `kubectl-kueue` plugin) is Kueue's CLI for day-to-day operator and user tasks: creating ClusterQueues and LocalQueues, listing/stopping/resuming workloads, draining queues, and passing `get`/`describe`/`edit`/`patch`/`delete` on Kueue resource types through to `kubectl`."
tags: [operator-tooling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-15376
    resource: https://github.com/kubernetes-sigs/kueue/pull/15376
  - id: pr-16040
    resource: https://github.com/kubernetes-sigs/kueue/pull/16040
  - id: pr-16510
    resource: https://github.com/kubernetes-sigs/kueue/pull/16510
  - id: pr-16531
    resource: https://github.com/kubernetes-sigs/kueue/pull/16531
  - id: pr-16609
    resource: https://github.com/kubernetes-sigs/kueue/pull/16609
  - id: pr-16633
    resource: https://github.com/kubernetes-sigs/kueue/pull/16633
  - id: pr-16667
    resource: https://github.com/kubernetes-sigs/kueue/pull/16667
  - id: pr-16850
    resource: https://github.com/kubernetes-sigs/kueue/pull/16850
  - id: pr-16981
    resource: https://github.com/kubernetes-sigs/kueue/pull/16981
  - id: pr-17055
    resource: https://github.com/kubernetes-sigs/kueue/pull/17055
  - id: issue-17054
    resource: https://github.com/kubernetes-sigs/kueue/issues/17054
  - id: pr-17708
    resource: https://github.com/kubernetes-sigs/kueue/pull/17708
  - id: issue-17707
    resource: https://github.com/kubernetes-sigs/kueue/issues/17707
  - id: pr-17818
    resource: https://github.com/kubernetes-sigs/kueue/pull/17818
  - id: pr-17829
    resource: https://github.com/kubernetes-sigs/kueue/pull/17829
  - id: pr-17830
    resource: https://github.com/kubernetes-sigs/kueue/pull/17830
  - id: cmd-kueuectl-app-passthrough-passthrough.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueuectl/app/passthrough/passthrough.go
  - id: test-integration-singlecluster-kueuectl-passthrough_test.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/integration/singlecluster/kueuectl/passthrough_test.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: CHANGELOG-CHANGELOG-0.18.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md
  - id: pr-18174
    resource: https://github.com/kubernetes-sigs/kueue/pull/18174
  - id: pr-18054
    resource: https://github.com/kubernetes-sigs/kueue/pull/18054
  - id: pr-18057
    resource: https://github.com/kubernetes-sigs/kueue/pull/18057
  - id: pr-18075
    resource: https://github.com/kubernetes-sigs/kueue/pull/18075
  - id: pr-18197
    resource: https://github.com/kubernetes-sigs/kueue/pull/18197
  - id: pr-18138
    resource: https://github.com/kubernetes-sigs/kueue/pull/18138
  - id: pr-18296
    resource: https://github.com/kubernetes-sigs/kueue/pull/18296
  - id: pr-19943
    resource: https://github.com/kubernetes-sigs/kueue/pull/19943
  - id: issue-19942
    resource: https://github.com/kubernetes-sigs/kueue/issues/19942
  - id: pr-19966
    resource: https://github.com/kubernetes-sigs/kueue/pull/19966
  - id: pr-19967
    resource: https://github.com/kubernetes-sigs/kueue/pull/19967
  - id: pr-20041
    resource: https://github.com/kubernetes-sigs/kueue/pull/20041
  - id: config-components-crd-bases
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/config/components/crd/bases
  - id: pr-15435
    resource: https://github.com/kubernetes-sigs/kueue/pull/15435
  - id: pr-15739
    resource: https://github.com/kubernetes-sigs/kueue/pull/15739
  - id: issue-19873
    resource: https://github.com/kubernetes-sigs/kueue/issues/19873
  - id: pr-15866
    resource: https://github.com/kubernetes-sigs/kueue/pull/15866
  - id: pr-15963
    resource: https://github.com/kubernetes-sigs/kueue/pull/15963
  - id: pr-19848
    resource: https://github.com/kubernetes-sigs/kueue/pull/19848
  - id: pr-20624
    resource: https://github.com/kubernetes-sigs/kueue/pull/20624
  - id: issue-20623
    resource: https://github.com/kubernetes-sigs/kueue/issues/20623
  - id: pr-20629
    resource: https://github.com/kubernetes-sigs/kueue/pull/20629
  - id: issue-20625
    resource: https://github.com/kubernetes-sigs/kueue/issues/20625
  - id: cmd-kueuectl-app-cmd.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueuectl/app/cmd.go#L57
  - id: cmd-kueuectl-app-stop-stop_clusterqueue.go-L155
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueuectl/app/stop/stop_clusterqueue.go#L155
  - id: cmd-kueuectl-app-list-list_workload.go-L487
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueuectl/app/list/list_workload.go#L487
  - id: cmd-kueuectl-app-passthrough-passthrough.go-L52
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueuectl/app/passthrough/passthrough.go#L52
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md
  - id: issue-20746
    resource: https://github.com/kubernetes-sigs/kueue/issues/20746
  - id: pr-20755
    resource: https://github.com/kubernetes-sigs/kueue/pull/20755
  - id: cmd-kueuectl-app-list-list_workload_printer.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueuectl/app/list/list_workload_printer.go#L204-L215
  - id: issue-20750
    resource: https://github.com/kubernetes-sigs/kueue/issues/20750
  - id: pr-20753
    resource: https://github.com/kubernetes-sigs/kueue/pull/20753
  - id: cmd-kueuectl-app-flags-flags.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueuectl/app/flags/flags.go#L41-L55
  - id: pr-19903
    resource: https://github.com/kubernetes-sigs/kueue/pull/19903
  - id: cmd-kueuectl-app-stop-stop_localqueue.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueuectl/app/stop/stop_localqueue.go#L64
  - id: pr-20745
    resource: https://github.com/kubernetes-sigs/kueue/pull/20745
  - id: pr-20747
    resource: https://github.com/kubernetes-sigs/kueue/pull/20747
  - id: pr-20944
    resource: https://github.com/kubernetes-sigs/kueue/pull/20944
  - id: pr-20945
    resource: https://github.com/kubernetes-sigs/kueue/pull/20945
  - id: pr-17909
    resource: https://github.com/kubernetes-sigs/kueue/pull/17909
  - id: pr-16186
    resource: https://github.com/kubernetes-sigs/kueue/pull/16186
  - id: cmd-kueuectl-app-passthrough-passthrough.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueuectl/app/passthrough/passthrough.go#L111
  - id: cmd-kueuectl-app-create-create_clusterqueue.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueuectl/app/create/create_clusterqueue.go#L90
  - id: cmd-kueuectl-app-list-list_pods.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueuectl/app/list/list_pods.go#L201-L220
  - id: cmd-kueuectl-app-delete-delete_workload.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueuectl/app/delete/delete_workload.go#L252-L283
  - id: issue-19972
    resource: https://github.com/kubernetes-sigs/kueue/issues/19972
  - id: cmd-kueuectl-app-list-list_workload.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/cmd/kueuectl/app/list/list_workload.go#L505-L523
  - id: cmd-kueuectl-app-list-list_workload.go-run-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/cmd/kueuectl/app/list/list_workload.go#L261-L365
  - id: cmd-kueuectl-app-list-list_workload_printer.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/cmd/kueuectl/app/list/list_workload_printer.go#L172-L218
  - id: pr-21426
    resource: https://github.com/kubernetes-sigs/kueue/pull/21426
  - id: pr-21460
    resource: https://github.com/kubernetes-sigs/kueue/pull/21460
  - id: pr-21461
    resource: https://github.com/kubernetes-sigs/kueue/pull/21461
  - id: pr-21252
    resource: https://github.com/kubernetes-sigs/kueue/pull/21252
  - id: pr-21276
    resource: https://github.com/kubernetes-sigs/kueue/pull/21276
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# kueuectl

## Installation

Ships as a standalone binary and a `kubectl` plugin (`kubectl kueue ...`). The plugin pattern is conventional in the Kubernetes ecosystem and doesn't require anything special beyond the binary being on `$PATH`.

## Command surface

`NewKueuectlCmd` (`cmd/kueuectl/app/cmd.go`) builds the root command. It adds `create`, `resume`, `stop`, `list`, the pass-through commands and `version`. It also registers shell completion for `--namespace`, `--context`, `--cluster` and `--user`[^cmd-kueuectl-app-cmd.go]. Each subcommand has its own package under `cmd/kueuectl/app/`.

| Command | What it does | Code |
|---|---|---|
| `create clusterqueue NAME` | Creates a ClusterQueue from flags (`--cohort`, `--queuing-strategy`, `--nominal-quota`, `--borrowing-limit`, `--lending-limit`, preemption flags) | `create/create_clusterqueue.go` |
| `create localqueue NAME -c CQ` | Creates a LocalQueue. Without `--ignore-unknown-cq`, the ClusterQueue must exist | `create/create_localqueue.go` |
| `create resourceflavor NAME` | Creates a ResourceFlavor with node labels, taints and tolerations | `create/create_resourceflavor.go` |
| `list clusterqueue`, `list localqueue`, `list resourceflavor` | Lists the objects with filters (`--cohort`, `--clusterqueue`, `--active`, selectors) | `list/` |
| `list workload` | Lists Workloads with `--status` (`all`, `pending`, `quotareserved`, `admitted`, `finished`) and `--for TYPE/NAME` | `list/list_workload.go` |
| `list pods --for TYPE/NAME` | Lists the Pods of a job | `list/list_pods.go` |
| `stop workload`, `resume workload` | Sets `spec.active` to `false` or `true` | `options/update_workload_activation_options.go` |
| `stop clusterqueue`, `stop localqueue` | Sets `spec.stopPolicy` to `HoldAndDrain`. With `--keep-already-running`, it sets `Hold` | `stop/` |
| `resume clusterqueue`, `resume localqueue` | Sets `spec.stopPolicy` to `None` | `resume/` |
| `delete workload` | Kueue's own delete: it deletes the owner job too (see below) | `delete/delete_workload.go` |
| `get`, `describe`, `edit`, `patch`, `delete` TYPE | Pass-through to `kubectl` | `passthrough/passthrough.go` |
| `version` | Prints the client version and the controller-manager image | `version/version.go` |

**Stop policies.** `HoldAndDrain` stops new admissions and evicts the admitted Workloads. `Hold` stops new admissions and lets the admitted Workloads finish[^cmd-kueuectl-app-stop-stop_clusterqueue.go-L155].

**Queue position.** For each pending Workload, `list workload` calls the Visibility API endpoint `clusterqueues/<cq>/pendingworkloads` once for each ClusterQueue. It prints `positionInLocalQueue` in the "Position in Queue" column. If the endpoint returns NotFound, the column stays empty[^cmd-kueuectl-app-list-list_workload.go-L487]. If the endpoint returns Forbidden, the command also continues with an empty column. It prints `Warning: no access to clusterqueues/pendingworkloads; POSITION IN QUEUE is empty` to stderr one time. Other errors stop the command.[^cmd-kueuectl-app-list-list_workload.go-354e] Before [PR #20065](https://github.com/kubernetes-sigs/kueue/pull/20065), a Forbidden error stopped the full command. Thus, a namespace user who can list Workloads but cannot get `clusterqueues/pendingworkloads` got no list.[^issue-19972] `kueuectl` does not use the namespaced LocalQueue visibility endpoint as a fallback. The call uses the default `limit` of 1000, so a Workload after position 1000 gets no position (an inference from the code). See [visibility-api](visibility-api.md).

**History.** The CLI grew during v0.6 and v0.7. The tracking issues are create ([issue #2113](https://github.com/kubernetes-sigs/kueue/issues/2113)), list ([issue #2135](https://github.com/kubernetes-sigs/kueue/issues/2135), [issue #2114](https://github.com/kubernetes-sigs/kueue/issues/2114)), stop and resume ([issue #2132](https://github.com/kubernetes-sigs/kueue/issues/2132), [issue #2133](https://github.com/kubernetes-sigs/kueue/issues/2133), [issue #2137](https://github.com/kubernetes-sigs/kueue/issues/2137), [issue #2138](https://github.com/kubernetes-sigs/kueue/issues/2138), [issue #2139](https://github.com/kubernetes-sigs/kueue/issues/2139)), pass-through ([issue #2180](https://github.com/kubernetes-sigs/kueue/issues/2180)) and `list pods` ([issue #2204](https://github.com/kubernetes-sigs/kueue/issues/2204)). The drain and hold modes have separate flaky-test issues ([issue #2247](https://github.com/kubernetes-sigs/kueue/issues/2247), [issue #2245](https://github.com/kubernetes-sigs/kueue/issues/2245)).

**Shell completion (v0.21.0).** pr-19304 added completion for `--dry-run`, `--active` and `--status`, and for the enum flags of `create clusterqueue`[^CHANGELOG-CHANGELOG-0.21.md].

The generated CLI reference comes from `cmd/kueuectl-docs` (`make generate-kueuectl-docs`). See [experimental-tools](experimental-tools.md) for the other tools in the repository.

## Pass-through commands

`cmd/kueuectl/app/passthrough/passthrough.go` registers one cobra subcommand per (verb, type) pair. The verbs are `get`, `delete`, `edit`, `describe` and `patch`. The `RunE` does not call the API itself. It looks up `kubectl` on `$PATH`, replaces `os.Args[0]` with that path and `syscall.Exec`s it, so `kueuectl get cq foo -o yaml` runs as `kubectl get cq foo -o yaml` with every flag unchanged. Unknown flags are whitelisted for that reason (`FParseErrWhitelist{UnknownFlags: true}`). Without `kubectl` on `$PATH`, the command fails with `pass-through commands are not available: ..., PATH=...`[^cmd-kueuectl-app-passthrough-passthrough.go-0d9e]. The one exception is `delete workload`, which is Kueue's own command (`delete.NewWorkloadCmd`, which also deletes the owner; see below).

| Type | Aliases |
|---|---|
| `workload` | `kwl`, `kueueworkload`, `kueueworkloads` |
| `clusterqueue` | `cq` |
| `localqueue` | `lq` |
| `resourceflavor` | `rf` |
| `cohort` | `co` |
| `topology` | `topo` |
| `admissioncheck` | `ac` |
| `workloadpriorityclass` | `wpc` |
| `multikueuecluster` | `mkc` |
| `multikueueconfig` | `mkconf` |
| `provisioningrequestconfig` | `prc` |

**Cohort and Topology were added in v0.21.0**[^pr-17708][^CHANGELOG-CHANGELOG-0.21.md] (fixes [issue #17707](https://github.com/kubernetes-sigs/kueue/issues/17707)). Before, `kueuectl get cohort` failed with `unknown command "cohort" for "kueuectl get"`. pr-17708 was not cherry-picked, so v0.20.x and v0.19.x still reject both types. **Correction (2026-12-09)**: this page previously said "main only"; the v0.21.0 changelog lists #17708. pr-19276 (also v0.21.0) added AdmissionCheck, WorkloadPriorityClass, MultiKueueCluster, MultiKueueConfig and ProvisioningRequestConfig. Their aliases match the CRD short names[^cmd-kueuectl-app-passthrough-passthrough.go-L52]. Because the arguments go to `kubectl` unchanged, **an alias only works if the CRD declares it as a `shortName`**. The issue and PR first proposed `ch` for Cohort, and the reviewer had it changed to `co` to match `+kubebuilder:resource:scope=Cluster,shortName={co}` in `apis/kueue/v1beta2/cohort_types.go`. Topology declares `shortName={topo}`[^config-components-crd-bases] ([PR #17708](https://github.com/kubernetes-sigs/kueue/pull/17708) review). The generated CLI reference docs are rebuilt with `make generate-kueuectl-docs`.

**Test pattern** (`test/integration/singlecluster/kueuectl/passthrough_test.go`). The table runs every verb and alias against a real `kubectl` binary. ClusterQueue, ResourceFlavor, Cohort and Topology are cluster-scoped and reuse fixed names across entries and reruns. Cleanup used to rely on the CLI `delete` at the end of each entry, so a failed `get` or `patch` assertion left the object behind, and the next alias entry failed with `AlreadyExists`. Each entry now registers `ginkgo.DeferCleanup` right after `MustCreate`. The cleanup deletes with `client.IgnoreNotFound` and waits until the object is NotFound, so it is harmless once the CLI delete has already run[^pr-17818] (backported to release-0.19/0.20 as [PR #17829](https://github.com/kubernetes-sigs/kueue/pull/17829)/[PR #17830](https://github.com/kubernetes-sigs/kueue/pull/17830)). The PR text names `behavioral.ExpectObjectToBeDeleted`, but the merged code uses the inline `DeferCleanup` shown here (raw/kueue at kueue@966f00d21). General rule: register cleanup for cluster-scoped fixtures **immediately after creating them**, not at the end of the test body.

## Validation

`kueuectl create localqueue` validates that the target ClusterQueue exists ([issue #2112](https://github.com/kubernetes-sigs/kueue/issues/2112)). ResourceFlavor names with hyphens were rejected by an earlier validation bug ([issue #2701](https://github.com/kubernetes-sigs/kueue/issues/2701)).

### `create localqueue --dry-run=client` makes no API call

`Validate(ctx)` in `cmd/kueuectl/app/create/create_localqueue.go` called `ClusterQueues().Get()` unless `--ignore-unknown-cq` was set, even though `Run()` already skipped the create for client dry-run. Offline use (GitOps templating in CI with no cluster, or a ClusterQueue not yet applied) failed with `clusterqueues.kueue.x-k8s.io "<cq>" not found` or a dial error. The lookup is now guarded by `o.DryRunStrategy != dryrun.Client && !o.IgnoreUnknownCq`. `--dry-run=server` and a real create still fail on an unknown ClusterQueue unless `--ignore-unknown-cq` is passed[^pr-17055] (fixes [issue #17054](https://github.com/kubernetes-sigs/kueue/issues/17054); backports [PR #17109](https://github.com/kubernetes-sigs/kueue/pull/17109) to release-0.20, [PR #17110](https://github.com/kubernetes-sigs/kueue/pull/17110) to release-0.19).

## `create clusterqueue` quota parsing

`--nominal-quota`, `--borrowing-limit` and `--lending-limit` take `flavor:res=qty;res=qty,flavor2:...`, parsed by `parseUserSpecifiedResourceQuotas` in `cmd/kueuectl/app/create/create_clusterqueue.go`. Fixes in this window:

- **Flavor resources are sorted into `coveredResources` order.** Flavors covering the same resource set are merged into one resource group, but each flavor kept the user's typing order. The webhook matches `flavors[i].resources[j]` to `coveredResources[j]` **by position**, so `--nominal-quota "alpha:cpu=1;memory=1,beta:memory=2;cpu=2"` was rejected with `must match the name in coveredResources` (and `--dry-run=client` printed an invalid object). Borrowing and lending limits move with their resource. Shipped in v0.20.1 / v0.19.8[^pr-16531][^CHANGELOG-CHANGELOG-0.20.md] (backports [PR #16544](https://github.com/kubernetes-sigs/kueue/pull/16544), [PR #16545](https://github.com/kubernetes-sigs/kueue/pull/16545)).
- **Hyphenated resource names.** The resource-name segment regex was `\/?\w+`, and `\w` excludes `-`, so `example.com/v100-gpu`, `intel.com/sriov-net` or `habana.ai/gaudi-2` failed with `invalid resources specification`. PR #16981 changed the segment to `\/?[\w\.-]+=`[^pr-16981]. On main, `flavorQuotaSpecRegexp` only checks the separators (`[^\s:;=]+` for each part), and the API server rules validate the names (see below)[^cmd-kueuectl-app-create-create_clusterqueue.go-0d9e] (backports [PR #16987](https://github.com/kubernetes-sigs/kueue/pull/16987), [PR #16988](https://github.com/kubernetes-sigs/kueue/pull/16988); [issue #16980](https://github.com/kubernetes-sigs/kueue/issues/16980) tracked the same bug).
- **Shipped in v0.20.0**[^CHANGELOG-CHANGELOG-0.20.md]: decimal quantities such as `cpu=1.5` / `memory=1.5Gi` accepted (#15299); a trailing `;` accepted (#15491); a resource repeated in the same flag rejected with an error naming the resource and flag (#15514); `--borrowing-limit`/`--lending-limit` are optional per resource, and a limit for a resource with no nominal quota is reported instead of silently dropped; resource-group overlap detection made consistent (#14929).

Test convention reinforced by pr-16633.md: `cmp.Diff(want, got)` under a `(-want,+got)` label; `TestParseResourceQuotas` had the arguments reversed, so failures printed expected and actual swapped.

## Test infrastructure

`kueuectl` tests use a fake clock to avoid real-time flakiness ([issue #2287](https://github.com/kubernetes-sigs/kueue/issues/2287)).

## Deleting a Workload uses a UID precondition

`kueuectl delete workload` deletes the Workload's owner as well. It used to delete **by name**, so a stale Workload whose owner had already been deleted and recreated with the same name destroyed the *replacement* object. [PR #14831](https://github.com/kubernetes-sigs/kueue/pull/14831) (fixes [issue #14830](https://github.com/kubernetes-sigs/kueue/issues/14830); cherry-picks [PR #14882](https://github.com/kubernetes-sigs/kueue/pull/14882), [PR #14883](https://github.com/kubernetes-sigs/kueue/pull/14883)) preserves the UID from each Workload owner reference and passes it as a **delete precondition**, so the delete is refused when the UID no longer matches.

### Owners are deleted with background propagation

The owner deletes go through the dynamic client. Without a `PropagationPolicy` the server default applies, which for batch/v1 Job is **Orphan**: the Job disappeared but its Pods kept running and the Workload was never garbage-collected, contrary to the command's help text. `delete_workload.go` now passes `PropagationPolicy: Background`, matching `kubectl delete`; UID preconditions and dry-run behaviour are unchanged. The integration test deletes a real Job owner; envtest has no garbage collector, so an orphaning delete would leave the Job stuck on the `orphan` finalizer, which is what the test detects. The kueuectl integration suite registers a no-op Job webhook so the test can create Jobs. Shipped in v0.20.1 / v0.19.8[^pr-16510] (backports [PR #16511](https://github.com/kubernetes-sigs/kueue/pull/16511), [PR #16512](https://github.com/kubernetes-sigs/kueue/pull/16512)).

## `list clusterqueue` honours the chunk size

`list clusterqueue` never set `Options.Limit` in `Complete()`, unlike `list localqueue`, `list workload` and `list resourceflavor`, which all call `listRequestLimit()`. `KUEUECTL_LIST_REQUEST_LIMIT` therefore had no effect and every invocation issued a single unbounded LIST. [PR #14864](https://github.com/kubernetes-sigs/kueue/pull/14864) (cherry-picks [PR #14880](https://github.com/kubernetes-sigs/kueue/pull/14880), [PR #14881](https://github.com/kubernetes-sigs/kueue/pull/14881)) adds the missing call; an invalid limit is now rejected up front instead of silently producing an unusable setting.

Open inconsistency: `kueuectl create clusterqueue` validates resource-group overlap differently from the webhook ([issue #14926](https://github.com/kubernetes-sigs/kueue/issues/14926)).

## `list pods --for` fixes

- **Mixed label/annotation Pod groups (pr-17909; release-0.21 pick pr-20041, release-0.20 pick pr-20184).** `kueuectl list pods --for pod/NAME` could omit group members when some members of one Pod group carried the group name in the `kueue.x-k8s.io/pod-group-name` label and others in the annotation[^pr-17909][^pr-20041]. Now `completePodSelectors` reads the group name with `PodGroupNameFromMeta` (annotation or label). For each Pod with a group name, it clears the Pod label selector. `getPodsInfos` then lists the Pods of the namespace and `filterPodsByGroup` keeps the members client-side[^cmd-kueuectl-app-list-list_pods.go-0d9e]. The v0.21.1 and v0.20.10 changelogs list the fix.

- **Structured output is one `PodList`.** `-o json` / `-o yaml` used to print each matching Pod as a separate document, which is not valid JSON for `jq`; non-empty results are now wrapped in one `v1/PodList`, consistent with `list workload -o json`. Other output formats still print per Pod. Shipped in v0.20.0, backported to release-0.18/0.19[^pr-15376] (backports [PR #15518](https://github.com/kubernetes-sigs/kueue/pull/15518), [PR #15520](https://github.com/kubernetes-sigs/kueue/pull/15520)). Related v0.20.0 fixes: `list` with `-o yaml|json` spanning more than one page (`KUEUECTL_LIST_REQUEST_LIMIT`, default 100) merges all pages into one document (#15348), and `list pods` no longer treats any output format containing `wide` (for example a JSONPath expression) as `-o wide` (#15156)[^CHANGELOG-CHANGELOG-0.20.md].

History: before pr-17909, `--for pod/NAME` derived its selector from the Pod integration's `PodLabelSelector()`, which formats `kueue.x-k8s.io/pod-group-name=<value>` without checking the label exists. On main, `--for pod/NAME` does not use this selector[^cmd-kueuectl-app-list-list_pods.go-0d9e].

- **Standalone Pod.** The selector became `pod-group-name=` (empty value) and matched nothing (`No resources found`). The CLI now detects a Pod without the group label and selects it by namespace and name through a field selector, merged with any user `--field-selector` and `--selector`; `PodLabelSelector()` is unchanged[^pr-15435].
- **Annotation-based groups.** When the group name is stored in the `kueue.x-k8s.io/pod-group-name` **annotation** rather than the label (annotation form, see [integration-leaderworkerset](integration-leaderworkerset.md)), label selectors cannot match. kueuectl now reads the annotation, lists the namespace's Pods without a group selector and filters client-side[^pr-15739] (fixes [issue #15709](https://github.com/kubernetes-sigs/kueue/issues/15709)).

### Annotation-group scan warning (v0.21, pr-18174)

Kubernetes filters on label selectors server-side but not on annotations, so `kueuectl list pods --for pod/NAME` for a Pod group named by the `kueue.x-k8s.io/pod-group-name` **annotation** lists Pods in scope and filters client-side. The command now prints a warning to stderr first, stating the scan scope and the supplied label/field selectors and suggesting `--selector` when none was given. The scan stays in the anchor Pod's namespace, including with `--all-namespaces`. (An earlier variant, pr-18173, described an all-namespaces scan and was not merged.)[^pr-18174] After pr-17909, `warnPodGroupScan` prints the warning for each Pod with a group name, in the label or in the annotation, because both kinds of group are now scanned client-side. Only standalone Pods stay silent[^cmd-kueuectl-app-list-list_pods.go-0d9e].

## `list` request limit

`KUEUECTL_LIST_REQUEST_LIMIT` controls pagination for `kueuectl list`; it is now documented in `kueuectl list --help` and the website reference (pr-18054). Negative values are rejected with an error; `0` is accepted and disables pagination (v0.20.5 via #18087; v0.19.13 via #18681).[^pr-18054][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]

## `create clusterqueue` validation and error text

`create clusterqueue` validates quota specs with the API server's rules: valid values such as `cpu=1e-3` or a resource name like `foo--bar.example.com/gpu` are accepted, names the API server rejects are refused, and errors name the invalid spec and flag (v0.20.6 via #18540, v0.19.13 via #18542). The `invalid resource group` error names the conflicting flavors and the resources each covers (v0.20.5 / v0.19.12, #18097 / #18096). `kueuectl delete workload` usage now says it takes multiple names, that names and `--all` are mutually exclusive, and that `--all-namespaces` needs `--all` (v0.20.4 / v0.19.11).[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]

## Ownership and test conventions

`cmd/kueuectl` has `kueuectl-approvers` (mbobrovskyi, since pr-17846) and `kueuectl-reviewers` (henry3260 self-nominated, pr-18057) aliases, also applied to the kueuectl docs and test OWNERS (pr-18075). Tests were reshaped: the pass-through table became independent scenarios, a shared in-process execution helper exists (pr-18197), the create-clusterqueue tests use a single `wantErr` string and inline error sentinels (pr-18138, pr-18296), and the CI builds `kueuectl` only for test targets that run it.[^pr-18057][^pr-18075][^pr-18197][^pr-18138][^pr-18296]

## `--for` format validation

`decodeResourceTypeName` (`cmd/kueuectl/app/list/helpers.go`) used to return `found = true` for `--for job/` or `--for /name`, so the list commands queried with `metadata.name=""` and printed a misleading "No resources found". It now requires both the TYPE and NAME parts to be non-empty. `list workload` and `list pods` share one error, `invalid value '%s' used in --for flag; value must be in the format TYPE[.API-GROUP]/NAME` (`list workload` previously used a different message). Released on main in pr-19943 and picked to release-0.20 and release-0.19 (pr-19966, pr-19967; in v0.19.16)[^pr-19943][^issue-19942][^issue-19873].

## `list workload --for`

The command lists again without the job-uid label when the first query is empty, then keeps Workloads owned by the target object. The retry test was a substring check, so a `-l` selector already containing the job-uid requirement retried forever. The fallback now runs only while the list uses the selector the command built, and only once[^pr-16040] (fixes [issue #16038](https://github.com/kubernetes-sigs/kueue/issues/16038); release-0.19 backport [PR #16963](https://github.com/kubernetes-sigs/kueue/pull/16963)). With `DeploymentJobUIDLabel` on, `--for deployment/foo` returns that Deployment's Workloads (previously nothing; source: pr-15641.md).

**Search structure after pr-16850.** `WorkloadOptions.Run()` (`cmd/kueuectl/app/list/list_workload.go`) now decides the search once:

1. Without `--for`, a single paginated `listAndPrint` with the user selector.
2. With `--for`, the selector is `<user -l>,kueue.x-k8s.io/job-uid=<uid>`. The owner-reference fallback (user selector only, filtered by `filterByOwnerReference(ownerUID)`) starts **only if the job-uid search finds no Workload on any page**. The first page with items is reused, not listed again.

Previously a job-uid search that spanned pages and ended with an empty page could start the fallback and print Workloads twice. Pagination is in `forEachWorkloadPage`, printing in `printWorkloadPage`/`listAndPrint`; `filterList` takes `ownerUID *types.UID` (`nil` = no owner filter)[^pr-16850] (fixes [issue #16120](https://github.com/kubernetes-sigs/kueue/issues/16120)).

**Empty pages with a continue token (PR #21426).** Kubernetes allows a filtered list page to be empty and still have a continue token. After PR #16850, the CLI looked only at the first page of the job-uid search. If that page was empty but had a token, and all pages were empty, the CLI did not start the owner-reference fallback.[^pr-21426] Now `nextWorkloadPage` follows the continue tokens. It returns the first page with items, or the last page when no token is left, or an error. `Run` starts the fallback when this page is empty. The fallback lists with the user selector and no continue token. `forEachWorkloadPage` also calls `nextWorkloadPage`, so it skips empty pages in the middle of a list.[^cmd-kueuectl-app-list-list_workload.go-run-354e] PR #21460 backported the fix to release-0.21, and PR #21461 to release-0.20 (both `release-note-none`).[^pr-21460][^pr-21461]

**`JOB TYPE` column.** `apiResourceType(singularName, group)` in `list_workload_printer.go` gives the column value `<singularName>.<group>`, or only `<singularName>` when the group is empty. A value longer than `crdTypeMaxLength` is cut and ends with `...`. An owner without a discovered singular name adds no value. `crdTypes` takes the singular name from the discovered resource, and the group from the `apiVersion` of the owner reference. Discovery leaves `APIResource.Group` empty, which caused the bug that PR #20755 fixed. PR #21252 and PR #21276 changed only the signature and removed a redundant check. They do not change the output.[^pr-21252][^pr-21276][^cmd-kueuectl-app-list-list_workload_printer.go-354e]

**Workloads without `spec.queueName`.** `localQueues()` called `LocalQueues(ns).Get(ctx, "")` for any non-admitted Workload with an empty queue name. client-go rejects an empty name with `resource name may not be empty`, which `IgnoreNotFound` does not filter, so the **whole** `list workload` failed. Such Workloads are now listed with empty LOCALQUEUE and CLUSTERQUEUE columns[^pr-16667] (backports [PR #16986](https://github.com/kubernetes-sigs/kueue/pull/16986), [PR #16978](https://github.com/kubernetes-sigs/kueue/pull/16978)).

Other `list workload` fixes shipped in v0.20.0[^CHANGELOG-CHANGELOG-0.20.md]: `--clusterqueue` never matched pending Workloads, so `--clusterqueue X --status pending` always returned nothing (#15336); JOB TYPE / JOB NAME columns were printed in random order for multi-owner Workloads such as pod groups (#15357); `--for TYPE/NAME` for a non-existent object listed every Workload in the namespace and now prints `No resources found` (#15248); `--status` help now lists `quotareserved` (#15330).

## `list localqueue`: Active column and filter

`list localqueue` gained an `ACTIVE` column (from the LocalQueue `Active` condition) and `--active=true|false`, mirroring `list clusterqueue`; combinable with `--clusterqueue`; repeated `--active` values are rejected[^pr-15866]. Both shipped in v0.20.0, together with ACTIVE and REASON columns in `-o wide` for ClusterQueue and LocalQueue (#15633), and shell-completion fixes for `--clusterqueue`/`--localqueue` after a positional argument (#15375) and for `stop|resume workload` suggesting more than the one required name (#15449)[^CHANGELOG-CHANGELOG-0.20.md].

## `version`: namespace and controller lookup

`kueuectl version` looked up the `kueue-controller-manager` Deployment only in `kueue-system`. An explicit `-n/--namespace` is now honoured; unset keeps `kueue-system`[^pr-15963] (fixes [issue #15958](https://github.com/kubernetes-sigs/kueue/issues/15958); backports [PR #15976](https://github.com/kubernetes-sigs/kueue/pull/15976), [PR #15977](https://github.com/kubernetes-sigs/kueue/pull/15977)).

The lookup was also **by name**, and NotFound meant "not installed". The Helm chart names the Deployment after the release, so after `helm install foo ...` only the client version was printed. `cmd/kueuectl/app/version/version.go` now does a single List with the selector `app.kubernetes.io/name=kueue,control-plane=controller-manager` (both kustomize and Helm have set these labels since v0.7; `kueuectl version` first shipped in v0.8). 0 matches = not installed (client version only), 1 = print its image, more than one = error listing the names. A KueueViz Deployment does not match. A Helm `nameOverride` changes `app.kubernetes.io/name` and stays unsupported; `control-plane` alone was rejected because it also matches other kubebuilder operators such as JobSet[^pr-16609] (backports [PR #16953](https://github.com/kubernetes-sigs/kueue/pull/16953), [PR #16966](https://github.com/kubernetes-sigs/kueue/pull/16966)).

`kueuectl delete workload --all` lists the Workloads page by page. It follows the continue token, with the page size from `KUEUECTL_LIST_REQUEST_LIMIT`. Before PR #16186 (v0.21.0), it handled only the first page ([issue #16185](https://github.com/kubernetes-sigs/kueue/issues/16185))[^pr-16186][^cmd-kueuectl-app-delete-delete_workload.go-0d9e].

## Which release carries the 2026-10 CLI fixes

From the v0.20.2 and v0.19.9 changelogs (both prepared 2026-10-15)[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]:

| Fix (section above) | main PR | v0.20.2 | v0.19.9 |
|---|---|---|---|
| hyphenated resource names in `create clusterqueue` | pr-16981 | #16987 | #16988 |
| `list workload` with an empty `spec.queueName` | pr-16667 | #16986 | #16978 |
| `version` on a Helm install with another release name | pr-16609 | #16953 | #16966 |
| `list workload --for` duplicates after an empty last page | pr-16850 | #17084 | #16850 |
| `list workload --for` never finishing when `-l` already has `job-uid` | pr-16040 | (in v0.20.0) | #16963 |
| `create localqueue --dry-run=client` makes no API call | pr-17055 | #17109 | #17110 |

The coveredResources ordering fix and `delete workload` background propagation shipped earlier, in v0.20.1 / v0.19.8.

**Release-note convention.** kueuectl fixes use the `CLI:` prefix in release notes (maintainers ask for it in review; source: pr-17055.md).

## `kueuectl delete workload` confirmation order (pr-19848, fixes issue-19847)

The confirmation prompt listed Workloads in map-iteration order and inserted blank lines (trailing `\n` plus `strings.Join(..., "\n")`). Owner resources are now held in an ordered slice: the prompt and the deletions follow the order given on the command line, or list order with `--all`. It does **not** sort by namespace or name. Workloads without associated resources are skipped in the prompt; UID preconditions, dry-run and NotFound handling are unchanged[^pr-19848].

## `list workload` and `create resourceflavor` fixes (pr-20624, pr-20629; 2026-12)

- `WorkloadOptions.filterList` (`cmd/kueuectl/app/list/list_workload.go`) made `filteredItems` with the capacity `len(o.LocalQueueFilter)`. Now it uses `len(list.Items)`. If the `--for` object is not `*unstructured.Unstructured`, `WorkloadOptions.Complete` now returns `unexpected type %T`, as `list_pods.go` does. Before, it printed a nil value and exited with 0. The early return in `filterList` that [issue #20623](https://github.com/kubernetes-sigs/kueue/issues/20623) asked for is not implemented[^pr-20624][^issue-20623].
- `parseToleration` (`cmd/kueuectl/app/create/create_resourceflavor.go`) now rejects a `--tolerations` spec with an empty key when the spec contains `=` or has no effect (`=`, `=:NoSchedule`, `:`). The error is `invalid toleration spec`. `:NoSchedule` stays valid[^pr-20629][^issue-20625]. Backports: PR #20745 (release-0.21) and PR #20747 (release-0.20)[^pr-20745][^pr-20747].

## `list workload` shows the API group, and `--output` completes (pr-20755, pr-20753)

- `JOB TYPE` of `kueuectl list workload` showed only the singular name, for example `job` for both `batch/v1` and `batch.volcano.sh/v1alpha1`. Discovery leaves `APIResource.Group` empty except for subresources, so the group was never added[^issue-20746]. Now `apiResourceType` takes the group from the `apiVersion` of the owner reference, and the column shows `job.batch`. The column limit `crdTypeMaxLength` grew from 20 to 40[^pr-20755][^cmd-kueuectl-app-list-list_workload_printer.go-a3b8]. Backports: PR #20944 (release-0.21) and PR #20945 (release-0.20)[^pr-20944][^pr-20945].
- `flags.AddPrintFlags` binds `PrintFlags` and registers completion for `--output` / `-o` with `printFlags.AllowedFormats()`. `list pods` also offers `wide`. The `create`, `list`, `resume` and `stop` subcommands use it. Before, `<TAB>` after `-o` completed local file names[^issue-20750][^pr-20753][^cmd-kueuectl-app-flags-flags.go-a3b8].

## `resume` and `stop` print the action (pr-19903)

`kueuectl resume` and `kueuectl stop` for a LocalQueue or a ClusterQueue now print the operation, as the `workload` subcommands do. For example: `localqueue.kueue.x-k8s.io/lq1 resumed` or `clusterqueue.kueue.x-k8s.io/cq1 stopped`. The `-h` text of both commands has LocalQueue and ClusterQueue examples[^pr-19903][^cmd-kueuectl-app-stop-stop_localqueue.go-a3b8].

## Related pages

- [kueue-overview](kueue-overview.md) — what Kueue is and where the CLI fits.
- [cluster-queue](cluster-queue.md) — the CLI's main creation target.
- [local-queue](local-queue.md) — tenant-side CLI target.
- [workload](workload.md) — what `stop` / `resume` / `list` act on.
- [visibility-api](visibility-api.md) — what some list commands query under the hood.
- [debugging-guide](debugging-guide.md) — when `kueuectl` helps diagnose stuck workloads.

[^pr-17708]: [PR #17708](https://github.com/kubernetes-sigs/kueue/pull/17708)
[^config-components-crd-bases]: [`config/components/crd/bases`](https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/config/components/crd/bases)
[^pr-17818]: [PR #17818](https://github.com/kubernetes-sigs/kueue/pull/17818)
[^pr-17055]: [PR #17055](https://github.com/kubernetes-sigs/kueue/pull/17055)
[^pr-16531]: [PR #16531](https://github.com/kubernetes-sigs/kueue/pull/16531)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pr-16981]: [PR #16981](https://github.com/kubernetes-sigs/kueue/pull/16981)
[^pr-16510]: [PR #16510](https://github.com/kubernetes-sigs/kueue/pull/16510)
[^pr-20041]: [PR #20041](https://github.com/kubernetes-sigs/kueue/pull/20041)
[^pr-15376]: [PR #15376](https://github.com/kubernetes-sigs/kueue/pull/15376)
[^pr-15435]: [PR #15435](https://github.com/kubernetes-sigs/kueue/pull/15435)
[^pr-15739]: [PR #15739](https://github.com/kubernetes-sigs/kueue/pull/15739)
[^pr-18174]: [PR #18174](https://github.com/kubernetes-sigs/kueue/pull/18174)
[^pr-18054]: [PR #18054](https://github.com/kubernetes-sigs/kueue/pull/18054)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-18057]: [PR #18057](https://github.com/kubernetes-sigs/kueue/pull/18057)
[^pr-18075]: [PR #18075](https://github.com/kubernetes-sigs/kueue/pull/18075)
[^pr-18197]: [PR #18197](https://github.com/kubernetes-sigs/kueue/pull/18197)
[^pr-18138]: [PR #18138](https://github.com/kubernetes-sigs/kueue/pull/18138)
[^pr-18296]: [PR #18296](https://github.com/kubernetes-sigs/kueue/pull/18296)
[^pr-19943]: [PR #19943](https://github.com/kubernetes-sigs/kueue/pull/19943)
[^issue-19942]: [issue #19942](https://github.com/kubernetes-sigs/kueue/issues/19942)
[^issue-19873]: [issue #19873](https://github.com/kubernetes-sigs/kueue/issues/19873)
[^pr-16040]: [PR #16040](https://github.com/kubernetes-sigs/kueue/pull/16040)
[^pr-16850]: [PR #16850](https://github.com/kubernetes-sigs/kueue/pull/16850)
[^pr-21426]: [PR #21426](https://github.com/kubernetes-sigs/kueue/pull/21426)
[^pr-21460]: [PR #21460](https://github.com/kubernetes-sigs/kueue/pull/21460)
[^pr-21461]: [PR #21461](https://github.com/kubernetes-sigs/kueue/pull/21461)
[^pr-21252]: [PR #21252](https://github.com/kubernetes-sigs/kueue/pull/21252)
[^pr-21276]: [PR #21276](https://github.com/kubernetes-sigs/kueue/pull/21276)
[^cmd-kueuectl-app-list-list_workload.go-run-354e]: [`cmd/kueuectl/app/list/list_workload.go` L261-L365](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/cmd/kueuectl/app/list/list_workload.go#L261-L365)
[^cmd-kueuectl-app-list-list_workload_printer.go-354e]: [`cmd/kueuectl/app/list/list_workload_printer.go` L172-L218](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/cmd/kueuectl/app/list/list_workload_printer.go#L172-L218)
[^pr-16667]: [PR #16667](https://github.com/kubernetes-sigs/kueue/pull/16667)
[^pr-15866]: [PR #15866](https://github.com/kubernetes-sigs/kueue/pull/15866)
[^pr-15963]: [PR #15963](https://github.com/kubernetes-sigs/kueue/pull/15963)
[^pr-16609]: [PR #16609](https://github.com/kubernetes-sigs/kueue/pull/16609)
[^pr-19848]: [PR #19848](https://github.com/kubernetes-sigs/kueue/pull/19848)
[^pr-20624]: [PR #20624](https://github.com/kubernetes-sigs/kueue/pull/20624)
[^issue-20623]: [issue #20623](https://github.com/kubernetes-sigs/kueue/issues/20623)
[^pr-20629]: [PR #20629](https://github.com/kubernetes-sigs/kueue/pull/20629)
[^issue-20625]: [issue #20625](https://github.com/kubernetes-sigs/kueue/issues/20625)
[^cmd-kueuectl-app-cmd.go]: [`cmd/kueuectl/app/cmd.go#L57`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueuectl/app/cmd.go#L57)
[^cmd-kueuectl-app-stop-stop_clusterqueue.go-L155]: [`cmd/kueuectl/app/stop/stop_clusterqueue.go#L155`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueuectl/app/stop/stop_clusterqueue.go#L155)
[^cmd-kueuectl-app-list-list_workload.go-L487]: [`cmd/kueuectl/app/list/list_workload.go#L487`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueuectl/app/list/list_workload.go#L487)
[^issue-19972]: [issue #19972](https://github.com/kubernetes-sigs/kueue/issues/19972)
[^cmd-kueuectl-app-list-list_workload.go-354e]: [`cmd/kueuectl/app/list/list_workload.go` L505-L523](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/cmd/kueuectl/app/list/list_workload.go#L505-L523)
[^cmd-kueuectl-app-passthrough-passthrough.go-L52]: [`cmd/kueuectl/app/passthrough/passthrough.go#L52`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueuectl/app/passthrough/passthrough.go#L52)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md)
[^issue-20746]: [Issue #20746](https://github.com/kubernetes-sigs/kueue/issues/20746)
[^pr-20755]: [PR #20755](https://github.com/kubernetes-sigs/kueue/pull/20755)
[^cmd-kueuectl-app-list-list_workload_printer.go-a3b8]: [`cmd/kueuectl/app/list/list_workload_printer.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueuectl/app/list/list_workload_printer.go#L204-L215)
[^issue-20750]: [Issue #20750](https://github.com/kubernetes-sigs/kueue/issues/20750)
[^pr-20753]: [PR #20753](https://github.com/kubernetes-sigs/kueue/pull/20753)
[^cmd-kueuectl-app-flags-flags.go-a3b8]: [`cmd/kueuectl/app/flags/flags.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueuectl/app/flags/flags.go#L41-L55)
[^pr-19903]: [PR #19903](https://github.com/kubernetes-sigs/kueue/pull/19903)
[^cmd-kueuectl-app-stop-stop_localqueue.go-a3b8]: [`cmd/kueuectl/app/stop/stop_localqueue.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueuectl/app/stop/stop_localqueue.go#L64)
[^pr-20745]: [PR #20745](https://github.com/kubernetes-sigs/kueue/pull/20745)
[^pr-20747]: [PR #20747](https://github.com/kubernetes-sigs/kueue/pull/20747)
[^pr-20944]: [PR #20944](https://github.com/kubernetes-sigs/kueue/pull/20944)
[^pr-20945]: [PR #20945](https://github.com/kubernetes-sigs/kueue/pull/20945)
[^pr-17909]: [PR #17909](https://github.com/kubernetes-sigs/kueue/pull/17909)
[^pr-16186]: [PR #16186](https://github.com/kubernetes-sigs/kueue/pull/16186)
[^cmd-kueuectl-app-passthrough-passthrough.go-0d9e]: [`cmd/kueuectl/app/passthrough/passthrough.go#L111`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueuectl/app/passthrough/passthrough.go#L111)
[^cmd-kueuectl-app-create-create_clusterqueue.go-0d9e]: [`cmd/kueuectl/app/create/create_clusterqueue.go#L90`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueuectl/app/create/create_clusterqueue.go#L90)
[^cmd-kueuectl-app-list-list_pods.go-0d9e]: [`cmd/kueuectl/app/list/list_pods.go#L201-L220`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueuectl/app/list/list_pods.go#L201-L220)
[^cmd-kueuectl-app-delete-delete_workload.go-0d9e]: [`cmd/kueuectl/app/delete/delete_workload.go#L252-L283`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/kueuectl/app/delete/delete_workload.go#L252-L283)
