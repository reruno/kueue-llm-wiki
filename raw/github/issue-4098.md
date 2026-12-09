---
kind: issue
number: 4098
title: "Documentation specifies Kubeflow jobs, but not SparkApplication"
url: "https://github.com/kubernetes-sigs/kueue/issues/4098"
state: closed
state_reason: completed
author: danc
author_association: NONE
created: 2025-01-29T16:57:11Z
updated: 2025-08-07T13:20:02Z
closed: 2025-08-07T13:20:02Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: []
participants: ["danc", "everpeace", "kannon92"]
mentioned: ["everpeace"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #4098: Documentation specifies Kubeflow jobs, but not SparkApplication

## Description

Could doc clarify if [Kubeflow SparkApplications](https://www.kubeflow.org/docs/components/spark-operator/user-guide/writing-sparkapplication/) are supported by kueue ?

I'm currently able to submit Jobs to kueue, but SparkApplications appear not to be passing via the LocalQueue (maybe some info missing)
Example failing yaml. (SparkApplication succeeds, but is not managed by Queue) : 

```
apiVersion: "sparkoperator.k8s.io/v1beta2"
kind: SparkApplication
metadata:
  generateName: spark-pi-ingestion-
  namespace: mining
  labels:
    app: spark
    kueue.x-k8s.io/queue-name: lq-spark
spec:
  timeToLiveSeconds: 60
  type: Scala
  mode: cluster
  image: "apache/spark:3.4.1"
  imagePullPolicy: IfNotPresent
  mainClass: org.apache.spark.examples.SparkPi
  mainApplicationFile: "local:///opt/spark/examples/jars/spark-examples_2.12-3.4.1.jar"
  arguments:
    - "10"
  sparkVersion: "3.4.1"
  restartPolicy:
    type: Never
  driver:
    cores: 1
    coreLimit: "1200m"
    memory: "512m"
    labels:
      version: 3.4.1
      app: spark
    serviceAccount: logpickr-api
  executor:
    cores: 1
    instances: 1
    memory: "512m"
    labels:
      version: 3.4.1
      app: spark
```

## Timeline

### 2025-01-30T10:04:27Z · @everpeace commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4098#issuecomment-2624040257)

> Could doc clarify if [Kubeflow SparkApplications](https://www.kubeflow.org/docs/components/spark-operator/user-guide/writing-sparkapplication/) are supported by kueue ?

I think [Tasks / Run Workloads / Kubeflow Jobs](https://kueue.sigs.k8s.io/docs/tasks/run/) page clearly states so (the list does not contain Kubeflow Spark Operator(`SparkApplication`)).

And, [Tasks / Developer Tools / Integrate a custom Job with Kueue](https://kueue.sigs.k8s.io/docs/tasks/dev/integrate_a_custom_job/) also clearly instructs how to support custom jobs in Kueue.

By the way, Kueue community already aware the spark issue and already have grand design how to support spark workloards in Kueue: #1656

### 2025-01-30T11:30:28Z · @danc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4098#issuecomment-2624238012)

Thanks for the confirmation, shared links, and grand design perspective.

### 2025-01-31T15:59:08Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4098#issuecomment-2627685171)

It seems clear to me but you could add that the list of kubeflow jobs in that list are the ones that we support in-tree for Kueue.

Maybe adding something like:
 The following list are the supported frameworks for Kueue and Kubeflow.

You could add it [here](https://github.com/kubernetes-sigs/kueue/blob/main/site/content/en/docs/tasks/run/kubeflow/_index.md).

### 2025-01-31T16:28:02Z · @danc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4098#issuecomment-2627749809)

I see some other works in progress : https://github.com/kubernetes-sigs/kueue/pull/4032

### 2025-04-09T12:05:03Z · @everpeace commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4098#issuecomment-2789475280)

As you notieced, https://github.com/kubernetes-sigs/kueue/pull/4032 was closed because it does not follow the design doc(https://github.com/kubernetes-sigs/kueue/issues/1656) which is already written.

But, another PR that follows the design doc has been already opened: https://github.com/kubernetes-sigs/kueue/pull/4102 (in review)

- 2025-07-08T12:21:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4098#issuecomment-3048714555)
- 2025-07-08T12:21:48Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-08-07T13:17:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4098#issuecomment-3164166495)
- 2025-08-07T13:17:03Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-08-07T13:19:57Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4098#issuecomment-3164178364)

I don't think we need to keep this open.

I agree with @everpeace that the list of supported workloads is clear enough.

/close

- 2025-08-07T13:20:02Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4098#issuecomment-3164178668)
- 2025-08-07T13:20:02Z · @k8s-ci-robot closed this (completed)
