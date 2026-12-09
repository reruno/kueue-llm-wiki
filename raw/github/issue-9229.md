---
kind: issue
number: 9229
title: "Rename packages that conflict with Go standard library package names"
url: "https://github.com/kubernetes-sigs/kueue/issues/9229"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2026-02-13T17:02:44Z
updated: 2026-02-15T10:26:01Z
closed: 2026-02-15T10:26:01Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["kannon92", "tenzen-y"]
mentioned: ["mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9244]
reactions: 0
comments: 11
---

# Issue #9229: Rename packages that conflict with Go standard library package names

## Description

**What would you like to be cleaned**:

Several packages in the codebase use names that conflict with Go standard library packages, triggering the revive `var-naming` rule: *"avoid package names that conflict with Go standard library package names"*. These are currently suppressed via exclusion rules in `.golangci.yaml` (added in the golangci-lint v2.9.0 upgrade). The packages should be renamed to remove the exclusions.

ref: https://github.com/kubernetes-sigs/kueue/pull/9199

Affected packages fall into three categories:

**1. Utility packages shadowing stdlib (`pkg/util/`)**
- `pkg/util/cmp/` → conflicts with `cmp`
- `pkg/util/heap/` → conflicts with `container/heap`
- `pkg/util/maps/` → conflicts with `maps`
- `pkg/util/slices/` → conflicts with `slices`
- `pkg/util/strings/` → conflicts with `strings`
- `pkg/util/testing/` → conflicts with `testing`

**2. Test wrapper packages using `package testing` instead of their directory name (`pkg/util/testingjobs/`)**
- `jaxjob/`, `job/`, `mpijob/`, `pytorchjob/`, `tfjob/`, `trainjob/`, `xgboostjob/` all declare `package testing`

**3. Other packages**
- `cmd/kueuectl/app/list/` → conflicts with `container/list`
- `cmd/kueuectl/app/testing/` → conflicts with `testing`
- `cmd/kueuectl/app/version/` → conflicts with `go/version`
- `pkg/metrics/` → conflicts with `runtime/metrics`
- `pkg/version/` → conflicts with `go/version`
- `test/integration/singlecluster/importer/` → conflicts with `go/importer`

**Why is this needed**:

- Following Go best practices for package naming avoids confusion and potential shadowing issues.
- Removes 13 linter exclusion rules from `.golangci.yaml` that were added as a workaround during the golangci-lint v2.9.0 upgrade.
- Category 2 packages (testingjobs subdirs) are the simplest to fix — they just need their package declaration changed to match their directory name. Category 1 may require more thought on naming. Category 3 may or may not warrant renaming depending on the effort/disruption tradeoff.

## Timeline

- 2026-02-13T17:03:20Z · @kannon92 referenced in PR [#9199](https://github.com/kubernetes-sigs/kueue/pull/9199)

### 2026-02-13T17:06:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9229#issuecomment-3898296625)

cc @tenzen-y @mbobrovskyi

### 2026-02-13T17:10:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9229#issuecomment-3898314146)

Thank you for opening this tracking issue.
I want to evaluate if it would be worth replacing all those package names before proceeding.
Because I believe that some of those seem still well-named-scope.

### 2026-02-13T18:40:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9229#issuecomment-3898751088)

/kind cleanup

- 2026-02-13T18:40:29Z · @k8s-ci-robot labels: added `kind/cleanup`

### 2026-02-13T18:44:06Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9229#issuecomment-3898770319)

> Thank you for opening this tracking issue. I want to evaluate if it would be worth replacing all those package names before proceeding. Because I believe that some of those seem still well-named-scope.

Have we also checked if any of the utlities could be replaced by golang std lib?

### 2026-02-13T18:50:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9229#issuecomment-3898806319)

> > Thank you for opening this tracking issue. I want to evaluate if it would be worth replacing all those package names before proceeding. Because I believe that some of those seem still well-named-scope.
> 
> Have we also checked if any of the utlities could be replaced by golang std lib?

Yes, we have.

- 2026-02-13T18:55:47Z · @kannon92 referenced in PR [#9236](https://github.com/kubernetes-sigs/kueue/pull/9236)

### 2026-02-13T19:06:30Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9229#issuecomment-3898886269)

I opened up a PR to address 2. https://github.com/kubernetes-sigs/kueue/pull/9236

- 2026-02-13T19:09:24Z · @kannon92 referenced in PR [#9237](https://github.com/kubernetes-sigs/kueue/pull/9237)

### 2026-02-14T18:30:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9229#issuecomment-3902325983)

I don't think that those changes are valuable. Indeed, we make an alias (`utilXYZ`) if it is the same std package name like `slices`. So, I would propose disabling this detection at all.

```yaml
linters:
  settings:
    revive:
      enable-default: true
      enable-default-rules: true
      rules:
        - name: var-naming
          arguments:
           - []
           - []
           - - skip-package-name-collision-with-go-std: true
```

https://revive.run/r#var-naming

### 2026-02-14T19:17:16Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9229#issuecomment-3902377735)

Yea I was trying to address it and it seems to be difficult and not much value.

We already exclude this rule by adding exceptions where the failure occur. I think going forward having packages avoid conflicts with stdlib is a good change.

But I think maybe we should just close this issue as most of these I don't think are worth fixing.

### 2026-02-14T19:39:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9229#issuecomment-3902401210)

> Yea I was trying to address it and it seems to be difficult and not much value.
> 
> We already exclude this rule by adding exceptions where the failure occur. I think going forward having packages avoid conflicts with stdlib is a good change.
> 
> But I think maybe we should just close this issue as most of these I don't think are worth fixing.

I think that the avove my proposed golangci-lint.yaml could reduce redundant configurations. So, I think that replacing current redundant ones with the above would be better.

Indeed, enabling the stdlib collision check by default is still a topic of discussion. So, I would propose to disable that altogether.

https://github.com/mgechev/revive/issues/1637
https://github.com/mgechev/revive/issues/1602

### 2026-02-14T19:42:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9229#issuecomment-3902405379)

Let me clarify my proposal:

1. Remove https://github.com/kubernetes-sigs/kueue/blob/9c069eab72732d108916b88ba07f401e9daba766/.golangci.yaml#L113-L160 configurations
2. Add the following configuration to disable std lib name collision check at all:

```yaml
linters:
  settings:
    revive:
      enable-default: true
      enable-default-rules: true
      rules:
        - name: var-naming
          arguments:
           - []
           - []
           - - skip-package-name-collision-with-go-std: true
```

- 2026-02-15T03:40:32Z · @kannon92 referenced in PR [#9244](https://github.com/kubernetes-sigs/kueue/pull/9244)

### 2026-02-15T03:44:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9229#issuecomment-3903173042)

@tenzen-y opened up https://github.com/kubernetes-sigs/kueue/pull/9244.

- 2026-02-15T10:26:01Z · @k8s-ci-robot closed this (completed)
- 2026-03-04T19:45:55Z · @ringods referenced in pulumi/ci-mgmt issue [#2100](https://github.com/pulumi/ci-mgmt/issues/2100)
