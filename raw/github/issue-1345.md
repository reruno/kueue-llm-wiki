---
kind: issue
number: 1345
title: "Failed to perform \"go list -modfile=./go.mod -m all\""
url: "https://github.com/kubernetes-sigs/kueue/issues/1345"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-11-20T03:00:29Z
updated: 2024-03-25T20:57:58Z
closed: 2024-03-25T20:57:58Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "B1F030", "tenzen-y", "x13n"]
mentioned: ["alculquicondor", "b1f030", "kerthcet", "kisieland", "mimowo", "tenzen-y", "trasc", "x13n"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1872]
reactions: 0
comments: 11
---

# Issue #1345: Failed to perform "go list -modfile=./go.mod -m all"

## Description

**What happened**:
I could not perform `go list -modfile=./go.mod -m all` to get all dependencies list, and I faced the following errors:

```shell
$ go list -modfile=./go.mod -m all
go: k8s.io/dynamic-resource-allocation@v0.0.0: invalid version: unknown revision v0.0.0
go: k8s.io/kube-scheduler@v0.0.0: invalid version: unknown revision v0.0.0
go: k8s.io/kubectl@v0.0.0: invalid version: unknown revision v0.0.0
go: k8s.io/legacy-cloud-providers@v0.0.0: invalid version: unknown revision v0.0.0
```

**What you expected to happen**:
The command is successful.

**How to reproduce it (as minimally and precisely as possible)**:
We can reproduce with `go list -modfile=./go.mod -m all` on our local.

**Anything else we need to know?**:
I guess that the error was caused by cluster-autoscaler dependencies. Actually, once I remove the cluster-autoscaler dependencies from our `go.mod`, and then the above error went away.

Also, I found that we can avoid the above error once I specify the module versions in the following:

```diff
go 1.21

require (
...
	sigs.k8s.io/structured-merge-diff/v4 v4.4.1
)

+replace (
+	k8s.io/dynamic-resource-allocation => k8s.io/dynamic-resource-allocation v0.28.3
+	k8s.io/kube-scheduler => k8s.io/kube-scheduler v0.28.3
+	k8s.io/kubectl => k8s.io/kubectl v0.28.3
+	k8s.io/legacy-cloud-providers => k8s.io/legacy-cloud-providers v0.28.3
+)
...
```

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`): main branch
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-11-20T03:00:29Z · @tenzen-y labels: added `kind/bug`

### 2023-11-20T03:18:09Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1818164133)

If you use Goland (JetBrains), you could face this error, and your local gopls and definition jumpings will stop working since Goland automatically runs the following commands every time:

```shell
go list -modfile=${GOPATH}/src/sigs.k8s.io/kueue/go.mod -m -json -mod=mod all`
```

I tried to avoid the above error, and then I couldn't find any way to resolve the issue completely.

However, I found that we can temporarily avoid the above error by disabling Goland's Go Module Integrations.
I left the way:

1. Select "Disable for current project, enable for other projects" in "Settings > Go > GO Modules > Download Go module dependencies"
2. Select External changes in "Settings > Build, Execution, Deployment > Build Tools > Reload project after changes in the build scripts"
3. Disable the following items in "Settings > Editor > Inspections > Go modules > General":
    1. dependency update available
    2. Deprecated dependency
    3. Retracted dependency version

Also, you needs to add the following dependencies to the go.mod, 

```
replace (
	k8s.io/dynamic-resource-allocation => k8s.io/dynamic-resource-allocation v0.28.3
	k8s.io/kube-scheduler => k8s.io/kube-scheduler v0.28.3
	k8s.io/kubectl => k8s.io/kubectl v0.28.3
	k8s.io/legacy-cloud-providers => k8s.io/legacy-cloud-providers v0.28.3
)
```

and then run `go list -modfile=${GOPATH}/src/sigs.k8s.io/kueue/go.mod -m -json -mod=mod all` to gather indexes for modules, then remove the added modules in the above.

### 2023-11-20T03:22:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1818166810)

I'm on the fence about whether or not we should have kubernetes dependency versions in our go modules only for "go list".
@alculquicondor @trasc @kerthcet @mimowo WDYT?

> ```
> ...
> replace (
> 	k8s.io/dynamic-resource-allocation => k8s.io/dynamic-resource-allocation v0.28.3
> 	k8s.io/kube-scheduler => k8s.io/kube-scheduler v0.28.3
> 	k8s.io/kubectl => k8s.io/kubectl v0.28.3
> 	k8s.io/legacy-cloud-providers => k8s.io/legacy-cloud-providers v0.28.3
> )
> ```

### 2023-11-20T14:04:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1819124484)

The dependency is coming from cluster-autoscaler, which imports k/k to reuse the scheduler logic.

I think the best solution is for cluster-autoscaler to put their APIs in a separate go module.
cc @x13n @kisieland

I thought maybe we could put the provisioning-request controller in a separate go module, but that would lead to the same dependency tree.

### 2023-11-20T15:59:05Z · @x13n commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1819341566)

Yeah, if CA APIs are imported in other components, it makes sense to extract them to a separate module with trimmed-down dependencies. We'd still keep CA & API modules versioning in sync, but it would address the dependency problem.

### 2023-11-20T16:01:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1819345363)

@tenzen-y is this something you could work on in k/autoscaling?

### 2023-11-21T03:50:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1820178129)

> @tenzen-y is this something you could work on in k/autoscaling?

@alculquicondor Yes, I can.

> it makes sense to extract them to a separate module with trimmed-down dependencies

@x13n That makes sense.

### 2023-11-21T08:45:58Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1820473671)

I'm facing the same problem in GoLand too.
Hope this could be fixed soon.

- 2023-11-21T09:20:27Z · @tenzen-y referenced in kubernetes/autoscaler issue [#6307](https://github.com/kubernetes/autoscaler/issues/6307)

### 2023-11-21T09:22:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1820531164)

> I'm facing the same problem in GoLand too. Hope this could be fixed soon.

@B1F030  I'm starting now: https://github.com/kubernetes/autoscaler/issues/6307
You can temporary avoid this issue by this workaround: https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1818164133

### 2023-11-21T20:33:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1821635590)

/assign

- 2023-11-21T20:33:26Z · @k8s-ci-robot assigned @tenzen-y
- 2024-02-04T03:20:19Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
- 2024-02-19T21:23:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1953173678)
- 2024-02-19T21:23:15Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-02-20T04:04:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1345#issuecomment-1953454454)

/remove-lifecycle stale

- 2024-02-20T04:04:57Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-03-09T10:07:55Z · @tenzen-y referenced in PR [#1807](https://github.com/kubernetes-sigs/kueue/pull/1807)
- 2024-03-20T16:54:44Z · @tenzen-y referenced in PR [#1872](https://github.com/kubernetes-sigs/kueue/pull/1872)
- 2024-03-25T20:57:59Z · @k8s-ci-robot closed this (completed)
