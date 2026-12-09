---
kind: issue
number: 2226
title: "Visibility API & pprof endpoint are both 8082"
url: "https://github.com/kubernetes-sigs/kueue/issues/2226"
state: closed
state_reason: completed
author: amy
author_association: MEMBER
created: 2024-05-17T21:00:32Z
updated: 2024-05-20T07:41:28Z
closed: 2024-05-20T07:41:28Z
labels: ["kind/bug"]
milestone: null
assignees: ["amy"]
participants: ["amy"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2228]
reactions: 0
comments: 1
---

# Issue #2226: Visibility API & pprof endpoint are both 8082

## Description

**What happened**:
It looks like the recommended config for both pprof and visibility api use port 8082. The version I encountered this was `v0.6.2`. This causes the error `{"level":"error","ts":"2024-05-17T20:12:46.493819819Z","logger":"visibility-server","caller":"visibility/server.go:52","msg":"Unable to apply VisibilityServerOptions","error":"failed to create listener: failed to listen on 0.0.0.0:8082: listen tcp 0.0.0.0:8082: bind: address already in use","stacktrace":"sigs.k8s.io/kueue/pkg/visibility.CreateAndStartVisibilityServer\n\t/workspace/pkg/visibility/server.go:52"}
`
Should update the config to change either pprof or visibility port. 

Also see: https://github.com/kubernetes-sigs/kueue/issues/2205#issuecomment-2118319404

## Timeline

- 2024-05-17T21:00:32Z · @amy labels: added `kind/bug`

### 2024-05-17T21:07:14Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2226#issuecomment-2118384813)

/assign

I'll change references for pprof 8082 to 8083?

- 2024-05-17T21:07:16Z · @k8s-ci-robot assigned @amy
- 2024-05-17T21:18:21Z · @amy referenced in PR [#2228](https://github.com/kubernetes-sigs/kueue/pull/2228)
- 2024-05-20T07:27:18Z · @tenzen-y referenced in issue [#2231](https://github.com/kubernetes-sigs/kueue/issues/2231)
- 2024-05-20T07:41:28Z · @k8s-ci-robot closed this (completed)
- 2025-07-24T02:44:28Z · @amy referenced in kubernetes/org issue [#5727](https://github.com/kubernetes/org/issues/5727)
