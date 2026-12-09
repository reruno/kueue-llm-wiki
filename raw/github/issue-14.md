---
kind: issue
number: 14
title: "Need to improve the readability of the log"
url: "https://github.com/kubernetes-sigs/kueue/issues/14"
state: closed
state_reason: completed
author: denkensk
author_association: MEMBER
created: 2022-02-18T08:40:34Z
updated: 2022-11-28T17:00:10Z
closed: 2022-11-28T17:00:10Z
labels: ["help wanted", "priority/important-soon", "lifecycle/stale", "priority/backlog", "kind/cleanup"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez", "denkensk", "kannon92"]
mentioned: ["ahg-g", "alculquicondor", "kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [448]
reactions: 0
comments: 26
---

# Issue #14: Need to improve the readability of the log

## Description

```bash 
1.6451684909657109e+09	INFO	controller-runtime.metrics	Metrics server is starting to listen	{"addr": "127.0.0.1:8080"}
1.6451684909663508e+09	INFO	setup	starting manager
1.6451684909665146e+09	INFO	Starting server	{"kind": "health probe", "addr": "[::]:8081"}
1.645168490966593e+09	INFO	Starting server	{"path": "/metrics", "kind": "metrics", "addr": "127.0.0.1:8080"}
I0218 07:14:51.066639       1 leaderelection.go:248] attempting to acquire leader lease kueue-system/c1f6bfd2.gke-internal.googlesource.com...
I0218 07:15:07.705977       1 leaderelection.go:258] successfully acquired lease kueue-system/c1f6bfd2.gke-internal.googlesource.com
1.6451685077060497e+09	DEBUG	events	Normal	{"object": {"kind":"ConfigMap","namespace":"kueue-system","name":"c1f6bfd2.gke-internal.googlesource.com","uid":"e70e4b9b-54f4-4782-a904-e57d3001c8e6","apiVersion":"v1","resourceVersion":"264201"}, "reason": "LeaderElection", "message": "kueue-controller-manager-7ff7b759bf-nszmb_05445f7f-a871-4a4c-83c1-af075b850e49 became leader"}
1.6451685077061899e+09	DEBUG	events	Normal	{"object": {"kind":"Lease","namespace":"kueue-system","name":"c1f6bfd2.gke-internal.googlesource.com","uid":"72b48bf0-20e0-42a4-823b-2a6edcb3288a","apiVersion":"coordination.k8s.io/v1","resourceVersion":"264202"}, "reason": "LeaderElection", "message": "kueue-controller-manager-7ff7b759bf-nszmb_05445f7f-a871-4a4c-83c1-af075b850e49 became leader"}
1.6451685077062488e+09	INFO	controller.queue	Starting EventSource	{"reconciler group": "kueue.x-k8s.io", "reconciler kind": "Queue", "source": "kind source: *v1alpha1.Queue"}
1.645168507706281e+09	INFO	controller.queue	Starting Controller	{"reconciler group": "kueue.x-k8s.io", "reconciler kind": "Queue"}
1.6451685077062566e+09	INFO	controller.queuedworkload	Starting EventSource	{"reconciler group": "kueue.x-k8s.io", "reconciler kind": "QueuedWorkload", "source": "kind source: *v1alpha1.QueuedWorkload"}
1.6451685077063015e+09	INFO	controller.queuedworkload	Starting Controller	{"reconciler group": "kueue.x-k8s.io", "reconciler kind": "QueuedWorkload"}
1.6451685077062776e+09	INFO	controller.capacity	Starting EventSource	{"reconciler group": "kueue.x-k8s.io", "reconciler kind": "Capacity", "source": "kind source: *v1alpha1.Capacity"}
1.6451685077063189e+09	INFO	controller.capacity	Starting Controller	{"reconciler group": "kueue.x-k8s.io", "reconciler kind": "Capacity"}
1.6451685077064047e+09	INFO	controller.job	Starting EventSource	{"reconciler group": "batch", "reconciler kind": "Job", "source": "kind source: *v1.Job"}
1.6451685077064307e+09	INFO	controller.job	Starting EventSource	{"reconciler group": "batch", "reconciler kind": "Job", "source": "kind source: *v1alpha1.QueuedWorkload"}
1.6451685077064393e+09	INFO	controller.job	Starting Controller	{"reconciler group": "batch", "reconciler kind": "Job"}
1.6451685078075259e+09	INFO	controller.queuedworkload	Starting workers	{"reconciler group": "kueue.x-k8s.io", "reconciler kind": "QueuedWorkload", "worker count": 1}
1.6451685078075113e+09	INFO	controller.capacity	Starting workers	{"reconciler group": "kueue.x-k8s.io", "reconciler kind": "Capacity", "worker count": 1}
1.645168507807566e+09	INFO	controller.queue	Starting workers	{"reconciler group": "kueue.x-k8s.io", "reconciler kind": "Queue", "worker count": 1}
1.6451685078076618e+09	INFO	controller.job	Starting workers	{"reconciler group": "batch", "reconciler kind": "Job", "worker count": 1}
1.645168507807886e+09	LEVEL(-2)	job-reconciler	Job reconcile event	{"job": {"name":"ingress-nginx-admission-create","namespace":"kube-system"}}
1.645168507808418e+09	LEVEL(-2)	job-reconciler	Job reconcile event	{"job": {"name":"ingress-nginx-admission-patch","namespace":"kube-system"}}
1.6451685078085716e+09	LEVEL(-2)	job-reconciler	Job reconcile event	{"job": {"name":"kube-eventer-init-v1.6-a92aba6-aliyun","namespace":"kube-system"}}
1.6451706903900485e+09	LEVEL(-2)	capacity-reconciler	Capacity create event	{"capacity": {"name":"cluster-total"}}
1.6451706904384277e+09	LEVEL(-2)	queue-reconciler	Queue create event	{"queue": {"name":"main","namespace":"default"}}
1.6451707150770907e+09	LEVEL(-2)	job-reconciler	Job reconcile event	{"job": {"name":"sample-job-jjbq2","namespace":"default"}}
1.6451707150895817e+09	LEVEL(-2)	queued-workload-reconciler	QueuedWorkload create event	{"queuedWorkload": {"name":"sample-job-jjbq2","namespace":"default"}, "queue": "main", "status": "pending"}
1.645170715089716e+09	LEVEL(-2)	scheduler	Workload assumed in the cache	{"queuedWorkload": {"name":"sample-job-jjbq2","namespace":"default"}, "capacity": "cluster-total"}
1.6451707150901928e+09	LEVEL(-2)	job-reconciler	Job reconcile event	{"job": {"name":"sample-job-jjbq2","namespace":"default"}}
1.6451707150984285e+09	LEVEL(-2)	scheduler	Successfully assigned capacity and resource flavors to workload	{"queuedWorkload": {"name":"sample-job-jjbq2","namespace":"default"}, "capacity": "cluster-total"}
1.6451707150985863e+09	LEVEL(-2)	queued-workload-reconciler	QueuedWorkload update event	{"queuedWorkload": {"name":"sample-job-jjbq2","namespace":"default"}, "queue": "main", "capacity": "cluster-total", "status": "assigned", "prevStatus": "pending", "prevCapacity": ""}
1.6451707150986767e+09	LEVEL(-2)	job-reconciler	Job reconcile event	{"job": {"name":"sample-job-jjbq2","namespace":"default"}}
```

We can chose to switch to klog/v2.

## Timeline

### 2022-02-18T08:40:54Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1044146580)

/cc @ahg-g @alculquicondor

### 2022-02-18T08:41:57Z · @denkensk commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1044147796)

/kind cleanup

- 2022-02-18T13:52:28Z · @ahg-g labels: added `priority/important-soon`

### 2022-02-18T14:08:27Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1044584511)

much agree, klog is soo much better

### 2022-02-18T14:11:46Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1044589071)

/assign

- 2022-02-18T14:11:47Z · @k8s-ci-robot assigned @ArangoGutierrez

### 2022-02-18T14:38:15Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1044626032)

Let's reach to some level of agreement before we jump into implementing :)

If this is juts about format, I believe there are different zap configurations we can use. This is actually my first time using zap, so I'm not really sure what's possible.

While klog format might be better, the framework doesn't currently support contextual logging, which simplifies building structured logging a lot.
But this is changing soon https://github.com/kubernetes/enhancements/tree/master/keps/sig-instrumentation/3077-contextual-logging

In the meantime, if we stick with logr for now, I think it will be easier to switch to klog (v3?) once it supports contextual logging.

### 2022-02-18T15:15:14Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1044684062)

let's defer this to klog/v3 but keep circling back here. I am a klog fan for sure

### 2022-02-18T15:16:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1044686509)

is there a better format we can use for zap?

### 2022-02-21T22:41:06Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1047275550)

This is why I don't like logr
```bash
1.6454820377420967e+09  ERROR   job-reconciler  Unsuspending job        {"job": {"name":"sample-job","namespace":"default"}, "error": "Operation cannot be fulfilled on jobs.batch \"sample-jo
b\": the object has been modified; please apply your changes to the latest version and try again"}                                                                                            sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Reconcile                 
        /go/pkg/mod/sigs.k8s.io/controller-runtime@v0.11.0/pkg/internal/controller/controller.go:114                                
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).reconcileHandler          
        /go/pkg/mod/sigs.k8s.io/controller-runtime@v0.11.0/pkg/internal/controller/controller.go:311
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).processNextWorkItem       
        /go/pkg/mod/sigs.k8s.io/controller-runtime@v0.11.0/pkg/internal/controller/controller.go:266
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Start.func2.2             
        /go/pkg/mod/sigs.k8s.io/controller-runtime@v0.11.0/pkg/internal/controller/controller.go:227
1.6454820377421455e+09  ERROR   controller.job  Reconciler error        {"reconciler group": "batch", "reconciler kind": "Job", "name": "sample-job", "namespace": "default", "error": "Operat
ion cannot be fulfilled on jobs.batch \"sample-job\": the object has been modified; please apply your changes to the latest version and try again"}
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).processNextWorkItem       
        /go/pkg/mod/sigs.k8s.io/controller-runtime@v0.11.0/pkg/internal/controller/controller.go:266
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Start.func2.2             
        /go/pkg/mod/sigs.k8s.io/controller-runtime@v0.11.0/pkg/internal/controller/controller.go:227
```
had the similar erro/logs on NFD when using logr, and got rid by moving to klog/v2

### 2022-02-22T15:15:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1047899474)

Can you try to migrate to https://github.com/kubernetes/klog/tree/main/klogr?

- 2022-02-24T16:47:39Z · @denkensk referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)

### 2022-02-24T16:58:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1050061354)

I'm fine waiting for v3 or replacing zapper with klogr.

I don't want to loose contextual logging.

### 2022-03-16T13:44:22Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1069147055)

> I'm fine waiting for v3 or replacing zapper with klogr.
> 
> I don't want to loose contextual logging.

Since we are on a hold here
/unassign

- 2022-03-16T13:45:00Z · @ArangoGutierrez unassigned @ArangoGutierrez

### 2022-03-16T14:08:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1069170443)

You could always give klogr a try

### 2022-04-05T15:40:17Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1088886837)

/kind cleanup

- 2022-04-05T15:40:18Z · @k8s-ci-robot labels: added `kind/cleanup`

### 2022-04-13T13:44:19Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1098069043)

What is the status of this?

### 2022-04-13T14:07:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1098096447)

I disabled the dev mode for the binary, so the output is all structured now:

```
{"level":"Level(-2)","ts":1649793642.0015297,"logger":"controller.clusterqueue","msg":"Reconciling ClusterQueue","reconciler group":"kueue.x-k8s.io","reconciler kind":"ClusterQueue","name":"cluster-total","namespace":"","clusterQueue":{"name":"cluster-total"}}
```

It looks like klog made progress towards contextual logging https://github.com/kubernetes/klog/blob/main/contextual.go

Let me ask what's the status of it.

### 2022-04-13T14:19:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1098109419)

Documentation is up here:

https://github.com/kubernetes/community/blob/master/contributors/devel/sig-instrumentation/migration-to-structured-logging.md

Kueue using it will help it mature.

/help

- 2022-04-13T14:19:15Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1098109451)
- 2022-04-13T14:19:15Z · @k8s-ci-robot labels: added `help wanted`
- 2022-07-12T14:23:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1181824736)
- 2022-07-12T14:23:16Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-07-12T14:32:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1181836238)

/help
to migrate to klog's contextual logging.

### 2022-07-12T14:32:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1181836691)

/remove-lifecycle stale
/priority backlog

- 2022-07-12T14:32:49Z · @k8s-ci-robot labels: added `priority/backlog`; removed `lifecycle/stale`

### 2022-08-09T21:49:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1209928400)

I just realized that kubernetes uses zap to do json output through klog.

klog's contextual logging implements the logr.Logger interface. So it doesn't look like we benefit much migrating to klog, given that controller-runtime already expects a Logger.

However, there are some logs for which we are receiving the wrong call reference. I'll see if there is something we can do https://github.com/kubernetes-sigs/controller-runtime/issues/1737

### 2022-08-10T22:18:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1211341143)

I managed to fix it, but we'll have to leave this until there's a controller-runtime release kubernetes-sigs/controller-runtime#1975

### 2022-08-11T21:07:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1212493258)

/help cancel

- 2022-11-09T21:33:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1309403406)
- 2022-11-09T21:33:57Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-11-10T13:08:59Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1310257881)

/lifecycle stale

We should be able to upgrade controller-runtime to have the fix

/help

### 2022-11-25T19:55:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/14#issuecomment-1327842346)

I'll take a look at this. /assign @kannon92

- 2022-11-25T21:07:53Z · @kannon92 referenced in PR [#448](https://github.com/kubernetes-sigs/kueue/pull/448)
- 2022-11-28T17:00:10Z · @k8s-ci-robot closed this (completed)
