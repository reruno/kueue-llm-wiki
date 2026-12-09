---
kind: issue
number: 8969
title: "Allow configuring KueueViz backend/frontend resource requests and limits"
url: "https://github.com/kubernetes-sigs/kueue/issues/8969"
state: closed
state_reason: completed
author: "david-gang"
author_association: CONTRIBUTOR
created: 2026-02-03T18:44:46Z
updated: 2026-02-04T13:18:35Z
closed: 2026-02-04T13:18:35Z
labels: []
milestone: null
assignees: []
participants: ["david-gang", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8978]
reactions: 0
comments: 4
---

# Issue #8969: Allow configuring KueueViz backend/frontend resource requests and limits

## Description

The KueueViz backend/frontend deployments have hardcoded resource limits. The backend OOMKills with the default 512Mi in larger clusters.

  Please expose resources in the helm values similar to how controllerManager.manager.resources is already configurable:

```
  kueueViz:
    backend:
      resources:
        requests:
          memory: 512Mi
        limits:
          memory: 1Gi
    frontend:
      resources: {}
```

## Timeline

### 2026-02-03T19:06:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8969#issuecomment-3843125573)

This looks quite reasonable and useful, would you like to submit a PR?

### 2026-02-03T19:15:34Z · @david-gang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8969#issuecomment-3843169983)

Yes, I'd be happy to submit a PR when I have some free time.
                                                                                                                                                                                             
  By the way, while testing KueueViz I ran into a couple of other issues that are currently blocking us from using it:

  1. Ingress can't be disabled (#7659) - We use GKE Gateway API, and the unconditionally-created Ingress resources trigger NEG creation with readiness gates on our pods. Is there a
  workaround, or is a fix planned?
  2. No authentication (#5993) - This makes external exposure risky for us.

  For now we're sticking with Grafana + kubectl, but would love to use KueueViz once these are addressed. Just wanted to mention in case there are workarounds I'm missing or if these are on
   the near-term roadmap.

### 2026-02-03T19:39:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8969#issuecomment-3843276288)

> Ingress can't be disabled (https://github.com/kubernetes-sigs/kueue/issues/7659) - We use GKE Gateway API, and the unconditionally-created Ingress resources trigger NEG creation with readiness gates on our pods. Is there a
workaround, or is a fix planned?

It is not planned, but a contribution is welcome for sure.

> No authentication (https://github.com/kubernetes-sigs/kueue/issues/5993) - This makes external exposure risky for us.

IIUC you are happy with the status quo? Yeah, I think if we provide unauthorized access it would need to be a dedicated configuration, not default.

- 2026-02-03T19:40:23Z · @mimowo referenced in issue [#7659](https://github.com/kubernetes-sigs/kueue/issues/7659)

### 2026-02-03T19:49:14Z · @david-gang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8969#issuecomment-3843317685)

> > Ingress can't be disabled ([#7659](https://github.com/kubernetes-sigs/kueue/issues/7659)) - We use GKE Gateway API, and the unconditionally-created Ingress resources trigger NEG creation with readiness gates on our pods. Is there a
> > workaround, or is a fix planned?
> 
> It is not planned, but a contribution is welcome for sure.
> 
> > No authentication ([#5993](https://github.com/kubernetes-sigs/kueue/issues/5993)) - This makes external exposure risky for us.
> 
> IIUC you are happy with the status quo? Yeah, I think if we provide unauthorized access it would need to be a dedicated configuration, not default.

Sorry, I wasn't clear on #5993 - it's the opposite. The current KueueViz has no authentication, which makes it risky to expose externally. We would need auth to be added before we can
  safely use it.

- 2026-02-03T19:58:37Z · @mimowo referenced in issue [#5993](https://github.com/kubernetes-sigs/kueue/issues/5993)
- 2026-02-04T10:25:45Z · @david-gang referenced in PR [#8978](https://github.com/kubernetes-sigs/kueue/pull/8978)
- 2026-02-04T13:18:36Z · @k8s-ci-robot closed this (completed)
