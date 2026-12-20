---
kind: issue
number: 4141
title: "Kueue mutation admission webhook should intercept specific resource instance only"
url: "https://github.com/kubernetes-sigs/kueue/issues/4141"
state: closed
state_reason: not_planned
author: "ambersun1234"
author_association: NONE
created: 2025-02-03T17:38:12Z
updated: 2025-07-13T01:07:44Z
closed: 2025-07-13T01:07:43Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["ambersun1234", "kannon92", "Smuger"]
mentioned: ["kannon92", "mimowo", "smuger", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #4141: Kueue mutation admission webhook should intercept specific resource instance only

## Description

**What would you like to be added**:
I would like to add a label to determine whether a resource instance should be intercept by Kueue's [MutatingAdmissionWebhook](https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/#mutatingadmissionwebhook)

> reference: [webhook.yaml](https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/templates/webhook/webhook.yaml#L426C3-L445C22)

```yaml
- admissionReviewVersions:
    - v1
  clientConfig:
    service:
      name: '{{ include "kueue.fullname" . }}-webhook-service'
      namespace: '{{ .Release.Namespace }}'
      path: /validate-batch-v1-job
  failurePolicy: Fail
  name: vjob.kb.io
  objectSelector:  # <- this
    matchLabels:
      foo: bar
  rules:
    - apiGroups:
        - batch
      apiVersions:
        - v1
      operations:
        - CREATE
        - UPDATE
      resources:
        - jobs
  sideEffects: None
```

**Why is this needed**:
Currently Kueue's [MutatingAdmissionWebhook](https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/#mutatingadmissionwebhook) select **all the job from all namespaces**\
Kueue shouldn't intercept resource instance that is not intended to be managed by Kueue

In our case, when Kueue is installing(or bootstraping), there's a job(Minio provisioning) running at the same time\
since Kueue's mutating webhook select all job, the Minio provisioning job will be intercept, but I don't want it to be intercept by Kueue 

At the same moment, Kueue's webhook isn't ready, so it'll fail

But the actual root cause is incorrect setup of mutating webhook, leading webhook to intercept the unrelated resource instance

here's the simplified reproduce step(to simulate the above issue we had)
```shell
$ helm install kueue oci://us-central1-docker.pkg.dev/k8s-staging-images/charts/kueue --version="v0.10.1" --create-namespace --namespace=kueue-system && kubectl create job my-job --image=busybox
Pulled: us-central1-docker.pkg.dev/k8s-staging-images/charts/kueue:v0.10.1
Digest: sha256:68658378dc673d3142d8dba222739c1ae2d3ef6742876f0249d599d0634b94da
NAME: kueue
LAST DEPLOYED: Tue Feb  4 01:00:12 2025
NAMESPACE: kueue-system
STATUS: deployed
REVISION: 1
TEST SUITE: None
error: failed to create job: Internal error occurred: failed calling webhook "mjob.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-batch-v1-job?timeout=10s": no endpoints available for service "kueue-webhook-service"
```

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-03T17:38:12Z · @ambersun1234 labels: added `kind/feature`
- 2025-02-03T17:38:28Z · @ambersun1234 changed the title from "Kueue mutation admission webhook should intercept specific resource instance"

### 2025-02-03T18:03:12Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-2631702574)

Interesting! I was actually thinking of starting a discussion about this for Kueue for this but mostly for pod integration.

For pod integration, I am leaning towards a namespace labeling approach so that webhooks could only apply if a namespace is labeled. And I would prefer to flip the Kueue webhooks to be opt-in at the namespace level rather than exclude only a small subset of a cluster.

I did not really think that this would be necessary for Jobs but I can see why this may block other operators that may rely on one-time jobs.

### 2025-02-03T18:08:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-2631714444)

So just to be clear, you have `manageJobsWithoutQueueName: false` and you are mainly running this due to the webhooks having issues with starting up.

### 2025-02-03T18:33:57Z · @ambersun1234 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-2631765244)

I just have the default setting of Kueue(i.e. `manageJobsWithoutQueueName: false`)\
also the Minio provisioning job is created by helm subchart, I didn't modify it

- 2025-02-03T19:17:49Z · @varshaprasad96 referenced in issue [#4120](https://github.com/kubernetes-sigs/kueue/issues/4120)
- 2025-02-05T13:40:25Z · @ambersun1234 referenced in PR [#4152](https://github.com/kubernetes-sigs/kueue/pull/4152)

### 2025-02-05T16:19:46Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-2637398933)

So since you don't use `manageJobsWithoutQueueName` could you just look at label for queues in the job?

- 2025-05-06T17:20:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-2855362547)
- 2025-05-06T17:20:18Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-13T18:21:56Z · @Smuger commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-2877537125)

@kannon92 
Not sure if this is the same issue but going from: **v0.10.5** to **v0.11.4** my Kubernetes CronJob that has nothing to do with Kueue is now trying to reach out to Kueue's webhook.

cronjob status
```
Warning  FailedCreate      9m47s (x38 over 114m)  cronjob-controller  Error creating job: Internal error occurred: failed calling webhook "mjob.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-batch-v1-job?timeout=10s": context deadline exceeded
``` 

This is the cronjob I'm trying to run
```
apiVersion: batch/v1
kind: CronJob
metadata:
  name: gpu-quota-metric-job
spec:
  schedule: "*/5 * * * *"  # Every 5 minutes
  jobTemplate:
    spec:
      ttlSecondsAfterFinished: 60
      template:
        spec:
          serviceAccountName: gpu-quota-reporter
          containers:
            - name: reporter
              image: <MY-IMAGE>
              resources:
                requests:
                  cpu: 100m
                  memory: 128Mi
                limits:
                  cpu: 200m
                  memory: 256Mi
          restartPolicy: OnFailure
```

### 2025-05-13T18:39:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-2877586593)

@Smuger is kueue down on your cluster?

What configuration do you have for Kueue?

We didn't really address this for jobs.

cc @mimowo @tenzen-y

### 2025-05-13T18:49:47Z · @Smuger commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-2877607601)

Hi @kannon92 

I have v0.11.4 installed and services appear to be running:

```
NAMESPACE      NAME                                               TYPE        CLUSTER-IP       EXTERNAL-IP   PORT(S)             AGE
kueue-system   kueue-controller-manager-metrics-service           ClusterIP   34.118.230.162   <none>        8443/TCP            104m
kueue-system   kueue-visibility-server                            ClusterIP   34.118.229.97    <none>        443/TCP             104m
kueue-system   kueue-webhook-service                              ClusterIP   34.118.235.194   <none>        443/TCP             104m
```

```
NAME                                        READY   STATUS    RESTARTS   AGE
kueue-controller-manager-5975cbd886-pwphp   1/1     Running   0          64m
```

This is my whole config:

```
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: AdmissionCheck
metadata:
  name: dws-prov
spec:
  controllerName: kueue.x-k8s.io/provisioning-request
  parameters:
    apiGroup: kueue.x-k8s.io
    kind: ProvisioningRequestConfig
    name: dws-config
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "prod-dws-a100-40gb-4x-cluster-queue"
spec:
  namespaceSelector: {} 
  resourceGroups:
  - coveredResources: ["cpu", "memory", "nvidia.com/gpu"]
    flavors:
    - name: "dws-a100-40gb-4x"
      resources:
      - name: "cpu"
        nominalQuota: 10000  # Infinite quota.
      - name: "memory"
        nominalQuota: 10000Gi # Infinite quota.
      - name: "nvidia.com/gpu"
        nominalQuota: 188
  admissionChecks:
  - dws-prov
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  namespace: "default"
  name: "prod-dws-a100-40gb-4x-local-queue"
spec:
  clusterQueue: "prod-dws-a100-40gb-4x-cluster-queue"
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ProvisioningRequestConfig
metadata:
  name: dws-config
spec:
  provisioningClassName: queued-provisioning.gke.io
  managedResources:
  - nvidia.com/gpu
  retryStrategy:
    backoffLimitCount: 15
    backoffBaseSeconds: 60
    backoffMaxSeconds: 604800
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "dws-a100-40gb-4x"
```

logs from Kueue Controller Manager
```
E0513 18:49:03.106264       1 reflector.go:166] "Unhandled Error" err="sigs.k8s.io/controller-runtime/pkg/cache/internal/informers.go:108: Failed to watch *v1.PartialObjectMetadata: failed to list *v1.PartialObjectMetadata: cronjobs.batch is forbidden: User \"system:serviceaccount:kueue-system:kueue-controller-manager\" cannot list resource \"cronjobs\" in API group \"batch\" at the cluster scope" logger="UnhandledError"
W0513 18:49:50.057711       1 reflector.go:569] sigs.k8s.io/controller-runtime/pkg/cache/internal/informers.go:108: failed to list *v1.PartialObjectMetadata: cronjobs.batch is forbidden: User "system:serviceaccount:kueue-system:kueue-controller-manager" cannot list resource "cronjobs" in API group "batch" at the cluster scope
```

### 2025-05-13T23:38:53Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-2878188786)

Based on those logs, @Smuger I don't think this issue is related.

In fact, this sounds like https://github.com/kubernetes-sigs/kueue/issues/5235.

- 2025-05-13T23:42:34Z · @kannon92 referenced in issue [#5235](https://github.com/kubernetes-sigs/kueue/issues/5235)
- 2025-05-15T16:25:38Z · @kannon92 referenced in issue [#5260](https://github.com/kubernetes-sigs/kueue/issues/5260)
- 2025-06-13T00:16:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-2968550338)
- 2025-06-13T00:16:20Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-13T01:07:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-3066312956)
- 2025-07-13T01:07:43Z · @k8s-ci-robot closed this (not_planned)
- 2025-07-13T01:07:44Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4141#issuecomment-3066313002)
- 2026-11-27T21:12:24Z · @Anvil-Late referenced in PR [#19898](https://github.com/kubernetes-sigs/kueue/pull/19898)
- 2026-12-18T16:32:37Z · @Anvil-Late referenced in PR [#21432](https://github.com/kubernetes-sigs/kueue/pull/21432)
