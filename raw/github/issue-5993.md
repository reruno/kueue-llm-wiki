---
kind: issue
number: 5993
title: "KueueViz without authorized at all"
url: "https://github.com/kubernetes-sigs/kueue/issues/5993"
state: closed
state_reason: completed
author: samzong
author_association: MEMBER
created: 2025-07-16T07:10:55Z
updated: 2026-03-06T16:44:22Z
closed: 2026-03-06T16:44:22Z
labels: ["kind/feature", "area/dashboard"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "samzong", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8971, 9684]
reactions: 0
comments: 9
---

# Issue #5993: KueueViz without authorized at all

## Description

**What would you like to be added**:

Kubeviz current without add authorized by api call to get kueue resource.

suppport need add it?

**Why is this needed**:

If we want open the dashboard for more user, we may need to consider security.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-16T07:10:56Z · @samzong labels: added `kind/feature`

### 2025-07-17T06:42:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5993#issuecomment-3082780945)

/area dashboard

- 2025-07-17T06:42:31Z · @k8s-ci-robot labels: added `area/dashboard`

### 2025-07-18T10:10:30Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5993#issuecomment-3088905821)

/retitle KueueViz without authorized at all

- 2025-07-18T10:10:32Z · @k8s-ci-robot changed the title from "KubeViz without authorized at all"
- 2025-10-16T10:17:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5993#issuecomment-3410174302)
- 2025-10-16T10:17:06Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-16T10:22:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5993#issuecomment-3410190736)

/remove-lifecycle stale

- 2025-10-16T10:22:18Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-14T11:10:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5993#issuecomment-3749035932)
- 2026-01-14T11:10:46Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-03T19:15:35Z · @david-gang referenced in issue [#8969](https://github.com/kubernetes-sigs/kueue/issues/8969)

### 2026-02-03T19:57:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5993#issuecomment-3843357591)

/remove-lifecycle stale

- 2026-02-03T19:58:02Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-02-03T19:58:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5993#issuecomment-3843360181)

This is mentioned as important also by another user: https://github.com/kubernetes-sigs/kueue/issues/8969#issuecomment-3843317685

It would be great if we can find a contributor

### 2026-02-04T00:50:06Z · @samzong commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5993#issuecomment-3844618497)

Hi @mimowo, This is my created! I think I can go on make auth support for KueueViz. 

Write some proposal:

#### Summary

Add optional **Bearer Token** auth to KueueViz backend using k8s SA tokens validated via the **TokenReview API**. This follows the same auth model as **[Kubernetes Dashboard](https://github.com/kubernetes/dashboard/blob/master/docs/user/access-control/README.md)**. (in frontend add login view like Kubernetes Dashboard)

#### Proposed Design

```bash
User → [Token] → KueueViz Backend → [TokenReview API] → K8s API Server
↓
Authenticated? → Yes → Serve request
→ No  → 401 Unauthorized
```

**Key decisions:**

| Aspect | Proposal |
|--------|----------|
| Auth Method | ServiceAccount tokens |
| Validation | Kubernetes TokenReview API |
| Default | **Disabled** (backward compatible) |
| Config | `KUEUEVIZ_AUTH_ENABLED=true` env var |
| WebSocket Auth | query param (`?token=xxx`) or Sec-WebSocket-Protocol |

**Backend changes:**
- New `middleware/auth.go` with `TokenAuthMiddleware`
- Requires `kubernetes.Interface` to call TokenReview API
- Extract token from `Authorization: Bearer <token>` header or `?token=` query param

**Helm values adds:**
```yaml
kueueViz:
  backend:
    auth:
      enabled: false  # opt-in
```

#### some question

- Is **Bearer Token + TokenReview API** the right approach?
- Should auth be a feature gate or just env var? I'm proposing env var, becauese KueueViz is a optional.
- WebSocket token handling - query param (?token=xxx) is simple but exposes token in logs. Should I implement Sec-WebSocket-Protocol based auth instead? (maybe new PR to enhanced)

- 2026-02-04T01:28:56Z · @samzong referenced in PR [#8971](https://github.com/kubernetes-sigs/kueue/pull/8971)

### 2026-02-24T09:46:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5993#issuecomment-3950409380)

> Is Bearer Token + TokenReview API the right approach?

IIUC this is the standard native mechanism, so it sounds reasonable. If there are alternatives we could compare pros & cons.

> Should auth be a feature gate or just env var? I'm proposing env var, becauese KueueViz is a optional.

Yeah, we would need to have feature gates for KueueViz and so env sounds reasonable.

> WebSocket token handling - query param (?token=xxx) is simple but exposes token in logs. 

Good question, I think we could avoid logging the token still inside the backend, for example by some string replacement TOKEN -> "xyz". wdyt?

> Should I implement Sec-WebSocket-Protocol based auth instead? (maybe new PR to enhanced)

Is is also Token-based, or another approach?

- 2026-03-05T09:09:11Z · @samzong referenced in PR [#9684](https://github.com/kubernetes-sigs/kueue/pull/9684)
- 2026-03-06T16:44:22Z · @k8s-ci-robot closed this (completed)
