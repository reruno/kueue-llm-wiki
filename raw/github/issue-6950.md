---
kind: issue
number: 6950
title: "[flaky test] should update workload TopologyAssignment after a node recovers"
url: "https://github.com/kubernetes-sigs/kueue/issues/6950"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-23T07:40:51Z
updated: 2025-09-23T14:00:30Z
closed: 2025-09-23T14:00:30Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["pajakd"]
participants: ["mimowo", "pajakd"]
mentioned: ["pajakd", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6953]
reactions: 0
comments: 3
---

# Issue #6950: [flaky test] should update workload TopologyAssignment after a node recovers

## Description

**What happened**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1970379300045590528

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:

```
TopologyAwareScheduling Suite: [It] Topology Aware Scheduling when Single TAS Resource Flavor when Nodes are created before test with the hostname being the lowest level should update workload TopologyAssignment after a node recovers expand_less	14s
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/tas/tas_test.go:1224 with:
Expected object to be comparable, diff:   &v1beta1.TopologyAssignment{
  	Levels: {"kubernetes.io/hostname"},
  	Domains: []v1beta1.TopologyDomainAssignment{
  		{
- 			Values: []string{"x2"},
+ 			Values: []string{"x1"},
  			Count:  1,
  		},
  		{
- 			Values: []string{"x3"},
+ 			Values: []string{"x2"},
  			Count:  1,
  		},
  	},
  }
 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/tas/tas_test.go:1224 with:
Expected object to be comparable, diff:   &v1beta1.TopologyAssignment{
  	Levels: {"kubernetes.io/hostname"},
  	Domains: []v1beta1.TopologyDomainAssignment{
  		{
- 			Values: []string{"x2"},
+ 			Values: []string{"x1"},
  			Count:  1,
  		},
  		{
- 			Values: []string{"x3"},
+ 			Values: []string{"x2"},
  			Count:  1,
  		},
  	},
  }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/tas/tas_test.go:1234 @ 09/23/25 07:07:07.751
}
```

## Timeline

- 2025-09-23T07:40:53Z · @mimowo labels: added `kind/bug`

### 2025-09-23T07:41:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6950#issuecomment-3322791963)

cc @PBundyra @pajakd seems like Node Hot Swap related flake?

### 2025-09-23T07:41:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6950#issuecomment-3322792282)

/kind flake

- 2025-09-23T07:41:21Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-09-23T08:25:37Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6950#issuecomment-3322924054)

/assign

- 2025-09-23T08:25:40Z · @k8s-ci-robot assigned @pajakd
- 2025-09-23T09:01:31Z · @pajakd referenced in PR [#6953](https://github.com/kubernetes-sigs/kueue/pull/6953)
- 2025-09-23T14:00:30Z · @k8s-ci-robot closed this (completed)
