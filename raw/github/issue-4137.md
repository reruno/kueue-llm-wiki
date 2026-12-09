---
kind: issue
number: 4137
title: "Problem serializing some Kueue types for logging"
url: "https://github.com/kubernetes-sigs/kueue/issues/4137"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-02-03T14:26:18Z
updated: 2025-03-04T13:07:44Z
closed: 2025-03-04T13:07:44Z
labels: ["kind/bug"]
milestone: null
assignees: ["nasedil"]
participants: ["gabesaba", "mimowo", "nasedil", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4420]
reactions: 2
comments: 8
---

# Issue #4137: Problem serializing some Kueue types for logging

## Description

**What happened**:
Observing error messages like the following in logs:

```
"nominatedAssignmentError": "json: unsupported type: resources.FlavorResourceQuantities"
"resourcesError": "json: unsupported type: resources.FlavorResourceQuantities"
"resourcesRequiringPreemptionError": "json: unsupported type: sets.Set[[sigs.k8s.io/kueue/pkg/resources.FlavorResource](http://sigs.k8s.io/kueue/pkg/resources.FlavorResource)]"
"usageError": "json: unsupported type: resources.FlavorResourceQuantities"
```

here are the lines, corresponding to v0.10.0
```
cache/snapshot.go:64
cache/snapshot.go:73
preemption/preemption.go:346
scheduler/logging.go:43
```

**What you expected to happen**:
These types should be serialized properly

**How to reproduce it (as minimally and precisely as possible)**:
Run integration tests with higher log verbosity, grep for json: unsupported type

**Anything else we need to know?**:
The scope of this bug includes identifying other types we fail to serialize - the list above is not necessarily exhaustive - and fixing those too

**Environment**:
- Kueue version (use `git describe --tags --dirty --always`): v0.10.0

## Timeline

- 2025-02-03T14:26:18Z · @gabesaba labels: added `kind/bug`
- 2025-02-26T07:25:49Z · @gabesaba referenced in PR [#4295](https://github.com/kubernetes-sigs/kueue/pull/4295)

### 2025-02-26T13:34:09Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4137#issuecomment-2684973096)

/assign

- 2025-02-26T13:34:11Z · @k8s-ci-robot assigned @nasedil

### 2025-02-26T14:30:36Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4137#issuecomment-2685199090)

I've changed verbosity for integration tests in Makefile to '-vv' and ran `make test-integration | grep "unsupported"` but output is empty.  Could it be that I search for logs in a wrong place or run the tests incorrectly?

### 2025-02-26T14:33:17Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4137#issuecomment-2685211560)

Maybe try to adjust log level at the framework level (eg. -3 -> -5): https://github.com/kubernetes-sigs/kueue/blob/f8015cb273f9115c34f9be32b35f7e1308c16459/test/integration/framework/framework.go#L72

### 2025-02-26T16:50:28Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4137#issuecomment-2685631167)

Thanks @mimowo that worked.

I can see only "resources.FlavorResourceQuantities" and "sets.Set[sigs.k8s.io/kueue/pkg/resources.FlavorResource]" appear in logs.  In code I see there is no serialization for any types.

For "sets.Set[sigs.k8s.io/kueue/pkg/resources.FlavorResource]" to be serializebale the type `k8s.io/apimachinery/pkg/util/sets.Set` should be serializable, from the upstream repository: https://github.com/kubernetes/apimachinery/blob/master/pkg/util/sets/set.go

I've created an issue there to sync: https://github.com/kubernetes/apimachinery/issues/187

### 2025-02-26T16:52:38Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4137#issuecomment-2685637776)

Ok, but until done upstream we can probably just convert the set to slice easily.

EDIT: I other words I think we can just have the String function on our type which will do the custom serialization. I think logger checks on the object if its type implements the custom String.

### 2025-02-26T17:45:13Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4137#issuecomment-2685771731)

For example, here is a place where it's logged:
https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/preemption/preemption.go#L362 — here it unsuccessfully tries to serialize `preemptionCtx.frsNeedPreemption`

And here is how the `preemptionCtx.frsNeedPreemption` defined:
https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/preemption/preemption.go#L73

Do you suggest passing to logger something like `preemptionCtx.getFrsNeedPreemptionString()` which converts `preemptionCtx.frsNeedPreemption` to a serializable format?

> Ok, but until done upstream we can probably just convert the set to slice easily.
> 
> EDIT: I other words I think we can just have the String function on our type which will do the custom serialization. I think logger checks on the object if its type implements the custom String.

### 2025-02-26T17:56:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4137#issuecomment-2685795910)

> Do you suggest passing to logger something like preemptionCtx.getFrsNeedPreemptionString() which converts preemptionCtx.frsNeedPreemption to a serializable format?

No, I was thinking to wrap the set into a type with "String" function, something like:

type sets.Set[resources.FlavorResource] FlavorResourceSet

func (s *FlavorResourceSet) String() string {
  return "xyz"
}

would this work? I haven't tried, so it might not actually work, dunno.

- 2025-02-26T17:56:56Z · @nasedil referenced in kubernetes/kubernetes issue [#130452](https://github.com/kubernetes/kubernetes/issues/130452)

### 2025-02-26T18:10:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4137#issuecomment-2685827392)

> Thanks [@mimowo](https://github.com/mimowo) that worked.
> 
> I can see only "resources.FlavorResourceQuantities" and "sets.Set[sigs.k8s.io/kueue/pkg/resources.FlavorResource]" appear in logs. In code I see there is no serialization for any types.
> 
> For "sets.Set[sigs.k8s.io/kueue/pkg/resources.FlavorResource]" to be serializebale the type `k8s.io/apimachinery/pkg/util/sets.Set` should be serializable, from the upstream repository: https://github.com/kubernetes/apimachinery/blob/master/pkg/util/sets/set.go
> 
> I've created an issue there to sync: [kubernetes/apimachinery#187](https://github.com/kubernetes/apimachinery/issues/187)

NOTE: The library issue was migrated to https://github.com/kubernetes/kubernetes/issues/130452

- 2025-02-26T19:17:18Z · @nasedil referenced in PR [#4420](https://github.com/kubernetes-sigs/kueue/pull/4420)
- 2025-03-02T19:30:54Z · @ayushpatil2122 referenced in kubernetes/kubernetes PR [#130528](https://github.com/kubernetes/kubernetes/pull/130528)
- 2025-03-04T13:07:44Z · @k8s-ci-robot closed this (completed)
