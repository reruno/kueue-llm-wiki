---
kind: issue
number: 8440
title: "[LWS] E2E tests for Rollout Strategy"
url: "https://github.com/kubernetes-sigs/kueue/issues/8440"
state: closed
state_reason: completed
author: "anahas-redhat"
author_association: MEMBER
created: 2026-01-05T20:00:42Z
updated: 2026-04-09T17:09:09Z
closed: 2026-04-09T17:09:08Z
labels: ["lifecycle/stale", "kind/cleanup"]
milestone: null
assignees: []
participants: ["anahas-redhat", "Edwinhr716", "kannon92", "mimowo"]
mentioned: ["ardaguclu", "edwinhr716", "kannon92", "kerthcet", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #8440: [LWS] E2E tests for Rollout Strategy

## Description

**What would you like to be cleaned**: I'd like to ask if E2E tests for Rollout Update can be added for LeaderWorkerSet.
I'm asking this because, by checking LeaderWorkerSet test suite - test/e2e/singlecluster/leaderworkerset_test.go - I was not able to find tests related to that.

**Why is this needed**: It's being described as a feature/concept of LWS [here](https://lws.sigs.k8s.io/docs/concepts/rollout-strategy/). I have manually checked this with [Kueue Operator ](https://github.com/openshift/kueue-operator)and, it seems to be working fine. 

Thank you.
cc @kannon92

## Timeline

- 2026-01-05T20:00:44Z · @anahas-redhat labels: added `kind/cleanup`

### 2026-01-05T20:13:59Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-3711939434)

How do you expect this feature to interact with Kueue?

### 2026-01-05T20:26:45Z · @anahas-redhat commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-3711973144)

My expectation was, when updating an LWS template in a Kueue-managed namespace, Kueue must smoothly handle the maxSurge replicas created during the rollout. Despite the sequential update (due to MaxUnavailable feature gate), the process of spinning up new pods/replicas and terminating old ones should be transparent. This includes Kueue successfully applying its labels and managing the pod lifecycle without interrupting the LWS update flow.

### 2026-01-05T20:34:28Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-3711996300)

I don't have an issue with adding a e2e test for this. Just know that MaxUnavailable may not be set on the kind clusters we run these e2e on.

### 2026-01-05T22:06:59Z · @anahas-redhat commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-3712251148)

@kannon92 yes, I was not planning to use MaxUnavailable even if we were testing only on OCP, because it's a Feature Gate (not available by default). 
So, that's why I mentioned the updates would be sequencial for now.

However, do you think this test adds some kind of value? If not, we can leave it for now.

### 2026-01-07T10:32:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-3718248956)

I'm ok with adding the tests, but I'm wondering what is not covered by this existing test: https://github.com/kubernetes-sigs/kueue/blob/72d70ff68a0cfb2cbe2a99d468e82215efcaaf82/test/e2e/singlecluster/leaderworkerset_test.go#L616-L625 which triggers replica replacements due to update of the image.

### 2026-01-08T22:34:12Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-3726121133)

@mimowo 

I think the idea is that LWS has a field called rolloutStrategy and the ask is to include a e2e test in kueue to reflect the interaction of this feature with Kueue.

The existing tests you mention do not change rolloutStrategy for LWS.

Now I don't necessary know if Kueue has to care about this.

@Edwinhr716 @kerthcet @ardaguclu 

workload reference:
```
apiVersion: leaderworkerset.x-k8s.io/v1
kind: LeaderWorkerSet
metadata:
  name: leaderworkerset-rollout
spec:
  rolloutStrategy:
    type: RollingUpdate
    rollingUpdateConfiguration:
      maxUnavailable: 2
      maxSurge: 2
  replicas: 4
  leaderWorkerTemplate:
    size: 4
    workerTemplate:
      spec:
        containers:
        - name: nginx
          image: nginxinc/nginx-unprivileged:1.27
          resources:
            limits:
              cpu: "100m"
            requests:
              cpu: "50m"
          ports:
          - containerPort: 8080
   ```

### 2026-01-09T03:49:53Z · @Edwinhr716 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-3726971916)

FYI maxUnavailable is enabled by default on clusters 1.35+ since it was graduated to Beta

### 2026-01-09T14:35:10Z · @anahas-redhat commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-3729163980)

@Edwinhr716  as of now, there are no OCP versions that support Kubernetes 1.35+. Since our goal is to validate this against OCP versions supported by Kueue as well, we wouldn't be able to count with this feature gate enabled in this moment.

Do you think this is a problem? Or, can we go ahead and try to implement this test?s?

### 2026-01-09T14:38:12Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-3729175525)

For upstream our e2e tests are based on Kind so I don't think there is any reason to consider OCP here.

I'm not actually sure if we have 1.35 yet running in Kueue CI.

### 2026-01-09T15:37:09Z · @anahas-redhat commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-3729425465)

Thanks for the response, Kevin.

I’m raising this because, for the Kueue Operator downstream, we execute tests on OCP. I know that OCP is not really a concern for upstream but, the MaxUnavailableStatefulSet feature gate creates a compatibility gap for our CI.

Specifically:

- MaxUnavailableStatefulSet is introduced in Kubernetes 1.35.
- OCP 4.21 will likely be based on Kubernetes 1.34, meaning this feature won't be available in our current downstream environments.
- If we automate E2E tests relying on this gate, they will pass in Kind (upstream) but fail in OCP (downstream).

What would be the recommendation in this case? I was thinking of not using this feature gate for now. The downside is that we won't be able to execute updates in parallel, but it ensures the suite remains portable. 
Alternatively, we could hold these specific test cases until OCP catches up to 1.35.

- 2026-01-26T17:11:12Z · @kannon92 referenced in issue [#8769](https://github.com/kubernetes-sigs/kueue/issues/8769)
- 2026-04-09T16:24:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-4215788132)
- 2026-04-09T16:24:26Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-09T17:09:02Z · @anahas-redhat commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-4216075642)

/close

- 2026-04-09T17:09:08Z · @k8s-ci-robot closed this (completed)
- 2026-04-09T17:09:09Z · @k8s-ci-robot (bot): @anahas-redhat: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8440#issuecomment-4216076225)
- 2026-10-30T12:55:45Z · @anahas-redhat referenced in kubernetes/org issue [#6773](https://github.com/kubernetes/org/issues/6773)
