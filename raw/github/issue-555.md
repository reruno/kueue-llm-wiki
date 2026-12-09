---
kind: issue
number: 555
title: "Provide client-go libraries"
url: "https://github.com/kubernetes-sigs/kueue/issues/555"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-02-06T16:51:40Z
updated: 2023-06-16T15:12:23Z
closed: 2023-06-16T15:12:23Z
labels: ["kind/feature"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "maaft", "tenzen-y"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [789]
reactions: 0
comments: 13
---

# Issue #555: Provide client-go libraries

## Description

**What would you like to be added**:
Auto-generate and provide the client-go codes.

**Why is this needed**:
It is useful for the CustomJob operator of implementation based on client-go (e.g., MPIJob).

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-02-06T16:51:40Z · @tenzen-y labels: added `kind/feature`

### 2023-02-06T16:51:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1419401845)

@alculquicondor WDYT?

### 2023-02-06T16:56:09Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1419407818)

yes, it's useful, but let's wait after #532

### 2023-02-06T16:57:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1419409846)

> yes, it's useful, but let's wait after #532

I agree.

### 2023-02-07T08:15:26Z · @maaft commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1420365211)

In the meantime, are there any examples on how to query/create queues and jobs via `client-go`? 

I want to provide a "simple" frontend GraphQL API for my cluster-users to start and stop jobs.

### 2023-02-07T08:34:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1420387123)

> In the meantime, are there any examples on how to query/create queues and jobs via `client-go`?
> 
> I want to provide a "simple" frontend GraphQL API for my cluster-users to start and stop jobs.

Maybe, you can use a client of controller-runtime.

### 2023-02-07T09:23:56Z · @maaft commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1420452424)

Could you please elaborate a bit on required steps or provide links? That would be greatly appreciated!

I'm fairly new to writing controllers / interacting with k8s through non-kubectl ways.

**Edit**: Got it working. For anyone wondering, here's how you would list all workloads:
```golang

import (
	"context"
	"flag"
	"fmt"
	"path/filepath"

	"k8s.io/apimachinery/pkg/runtime"
	"k8s.io/client-go/tools/clientcmd"
	"k8s.io/client-go/util/homedir"
	"sigs.k8s.io/controller-runtime/pkg/client"
	kueue "sigs.k8s.io/kueue/apis/kueue/v1alpha2"
)

func main() {
	var kubeconfig *string
	if home := homedir.HomeDir(); home != "" {
		kubeconfig = flag.String("kubeconfig", filepath.Join(home, ".kube", "config"), "(optional) absolute path to the kubeconfig file")
	} else {
		kubeconfig = flag.String("kubeconfig", "", "absolute path to the kubeconfig file")
	}
	flag.Parse()

	// use the current context in kubeconfig
	config, err := clientcmd.BuildConfigFromFlags("", *kubeconfig)
	if err != nil {
		panic(err.Error())
	}

	scheme := runtime.NewScheme()

	err = kueue.SchemeBuilder.AddToScheme(scheme)

	if err != nil {
		panic(err.Error())
	}

	cclient, err := client.New(config, client.Options{
		Scheme: scheme,
	})

	if err != nil {
		panic(err.Error())
	}

	workloads := &kueue.WorkloadList{}

	err = cclient.List(context.TODO(), workloads)

	if err != nil {
		panic(err.Error())
	}

	for _, w := range workloads.Items {
		fmt.Println(w)
	}

}
```

### 2023-02-07T13:35:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1420786106)

The documentation for controller runtime can be found here: https://book.kubebuilder.io/cronjob-tutorial/controller-implementation.html

Although you seem to be in the right path already. You can simplify to:

```golang
err = kueue.AddToScheme(scheme)
```

If you have some time, it would be greatly useful to have instructions in this folder https://github.com/kubernetes-sigs/kueue/tree/main/docs/tasks

- 2023-05-08T13:55:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1538400548)
- 2023-05-08T13:55:04Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-05-08T13:55:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1538401928)

/remove-lifecycle stale

- 2023-05-08T13:56:00Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2023-05-08T15:14:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1538537804)

/help

- 2023-05-08T15:14:07Z · @k8s-ci-robot labels: added `help wanted`
- 2023-05-08T15:14:26Z · @alculquicondor changed the title from "Provide client-go codes"

### 2023-05-21T12:24:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1556166970)

/assign

- 2023-05-21T12:24:50Z · @k8s-ci-robot assigned @tenzen-y

### 2023-05-21T15:01:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1556201308)

/help cancel

### 2023-05-21T15:02:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/555#issuecomment-1556201552)

/remove-help

- 2023-05-21T15:02:31Z · @k8s-ci-robot labels: removed `help wanted`
- 2023-05-21T15:03:20Z · @tenzen-y referenced in PR [#789](https://github.com/kubernetes-sigs/kueue/pull/789)
- 2023-06-16T15:12:23Z · @k8s-ci-robot closed this (completed)
