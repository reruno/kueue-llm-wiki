---
kind: issue
number: 9779
title: "Visibility server returns 500 Internal Server Error when lacking SubjectAccessReview permissions"
url: "https://github.com/kubernetes-sigs/kueue/issues/9779"
state: closed
state_reason: completed
author: "Nilsachy"
author_association: MEMBER
created: 2026-03-10T10:46:57Z
updated: 2026-03-31T15:43:14Z
closed: 2026-03-31T15:43:13Z
labels: ["kind/bug"]
milestone: null
assignees: ["MatteoFari"]
participants: ["kshalot", "MatteoFari", "Nilsachy"]
mentioned: ["matteofari", "nilsachy"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #9779: Visibility server returns 500 Internal Server Error when lacking SubjectAccessReview permissions

## Description

**What happened**:

When the Kueue visibility server is configured with a custom kubeconfig and the associated identity lacks the `system:auth-delegator` ClusterRole (which grants permission to create `SubjectAccessReview` resources), requests to visibility endpoints result in an `Internal Server Error (500)`.

The error message emitted is: 

```
"Internal Server Error: \"/apis/visibility.kueue.x-k8s.io/v1beta2/clusterqueues/test-kubeconfig-cq/pendingworkloads\": subjectaccessreviews.authorization.k8s.io is forbidden: User \"system:serviceaccount:kueue-system:visibility-test-sa\" cannot create resource \"subjectaccessreviews\" in API group \"authorization.k8s.io\" at the cluster scope"
```

**What you expected to happen**:

The visibility server should handle the case where it cannot perform delegated authorization and return a `Forbidden (403)` or `Unauthorized (401)` error to the client, rather than a `500 Internal Server Error`.

**How to reproduce it (as minimally and precisely as possible)**:

1. Start Kueue with the visibility server enabled.
2. Configure the visibility server to use a custom ServiceAccount via a kubeconfig.
3. Ensure the custom ServiceAccount does not have the `system:auth-delegator` ClusterRole.
4. Attempt to access a visibility API endpoint (e.g., `/apis/visibility.kueue.x-k8s.io/v1beta2/clusterqueues/<name>/pendingworkloads`).
5. Observe the 500 error response.

**Anything else we need to know?**:

This behavior was identified during E2E testing of the RBAC identity delegation in the visibility server (see `test/e2e/customconfigs/visibility_kubeconfig_test.go`). Ideally, the authorization delegation logic should be configured to map these "forbidden to check" errors to a 403 response.

## Timeline

- 2026-03-10T10:46:58Z · @Nilsachy labels: added `kind/bug`
- 2026-03-10T11:35:35Z · @Nilsachy referenced in PR [#9619](https://github.com/kubernetes-sigs/kueue/pull/9619)

### 2026-03-23T09:35:20Z · @MatteoFari commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9779#issuecomment-4109223577)

/assign

- 2026-03-23T09:35:24Z · @k8s-ci-robot assigned @MatteoFari
- 2026-03-24T09:40:11Z · @MatteoFari referenced in PR [#10081](https://github.com/kubernetes-sigs/kueue/pull/10081)

### 2026-03-24T16:45:35Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9779#issuecomment-4119777284)

I'll move the discussion into the issue itself because it's not related to the implementation PR.

As I stated [here](https://github.com/kubernetes-sigs/kueue/pull/10081#pullrequestreview-3998052180), 500 looks like the semantically correct error code for this, since it's the server itself that's lacking permissions, not the user making a request.

But this begs the question why we are handling 4 different errors here:
https://github.com/kubernetes-sigs/kueue/blob/6163e91e5a62befbdd421097fe0ec38b37d406e0/test/e2e/customconfigs/visibility_server_test.go#L194-L199

Since we now know we are expecting a 500, can't we just handle `IsInternalError`, maybe with a comment or `ginkgo.By` explaining why we expect that error code?
@Nilsachy @MatteoFari

### 2026-03-25T09:06:35Z · @MatteoFari commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9779#issuecomment-4124904555)

Makes sense.

The e2e setup is already tightened in this PR so the test isolates delegated authorization from delegated authentication.

If others agree, I can remove the wrapper and make the negative case expect only `IsInternalError`, with a short comment explaining that the server itself cannot complete delegated authorization in this case.

### 2026-03-25T09:12:51Z · @Nilsachy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9779#issuecomment-4124937387)

I initially added all the error types to investigate in this bug which one should be thrown to adhere to the semantics. If that's ok with you, we can scope it down to expect only `IsInternalError` (as is the error right now).

### 2026-03-25T09:32:11Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9779#issuecomment-4125055721)

I see. IMO we should stick to the error codes that we are expecting in practice, this way the test might catch some other unrelated errors.

### 2026-03-31T15:43:06Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9779#issuecomment-4163600569)

Since https://github.com/kubernetes-sigs/kueue/pull/10081 is merged and we are in agreement about the scope, I think we can close this.

/close

- 2026-03-31T15:43:13Z · @k8s-ci-robot closed this (completed)
- 2026-03-31T15:43:14Z · @k8s-ci-robot (bot): @kshalot: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9779#issuecomment-4163601428)
