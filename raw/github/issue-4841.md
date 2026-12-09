---
kind: issue
number: 4841
title: "Enable to get metrics via HTTP"
url: "https://github.com/kubernetes-sigs/kueue/issues/4841"
state: closed
state_reason: not_planned
author: highpon
author_association: MEMBER
created: 2025-03-31T16:07:20Z
updated: 2025-09-08T19:49:57Z
closed: 2025-09-08T19:49:56Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["highpon"]
participants: ["atosatto", "highpon", "jenniferlai43", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["kannon92", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 7
comments: 14
---

# Issue #4841: Enable to get metrics via HTTP

## Description

**What would you like to be added**:
Add an option to allow metrics to be retrieved via HTTP

**Why is this needed**:
We want to retrieve metrics without HTTPS or TLS authentication.
In a closed network, it may be better not to have them.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-03-31T16:07:21Z · @highpon labels: added `kind/feature`

### 2025-03-31T16:07:29Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-2766709126)

/assign

- 2025-03-31T16:07:31Z · @k8s-ci-robot assigned @highpon
- 2025-03-31T16:18:08Z · @highpon referenced in PR [#4843](https://github.com/kubernetes-sigs/kueue/pull/4843)

### 2025-03-31T16:26:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-2766757390)

we offer metrics via https using internal certs, ootb. can you describe what is the use case for plain http? Is it improving startup time?

### 2025-03-31T16:46:23Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-2766805596)

@mimowo 
Thanks for your reply!

> we offer metrics via https using internal certs, ootb. can you describe what is the use case for plain http? Is it improving startup time?

I did not intend to speed up the startup time.

I proposed this feature because I believe that Kueue users can obtain metrics in a simple configuration by supporting the ability to obtain metrics via HTTP, assuming an environment that does not require authentication, authorization, or encryption.

### 2025-03-31T16:54:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-2766823334)

thabks for your reply. I see, TLS is not needed in many internal networks, but wondering what is the benefit to the end users since TLS using internal certs is the default. 

Maybe even if this wasn't the original motivation it is still good for users as it reduces the amount of resources needed to generate the certs and thus the start up time.

We actually discussed this before with @tenzen-y and @kannon92 and we thought we don't need to support plain http, but I'm ok to revisit it.

### 2025-03-31T17:26:37Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-2766898629)

Reading this, we are saying that it is okay to disable this because there are admins who don't want any kind of protections on their metrics endpoints?

This seems to be a security vulnerability imo and we should very clearly mark that this is not recommended. 

Right now, we require that people that access the metrics endpoint must have access to the serviceAccount. But if you want to relax this, then you could say anyone can view metrics of Kueue.

### 2025-04-01T02:45:45Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-2767912653)

@kannon92 
Thanks for your reply!

Surely the documentation should clearly state that it should not be recommended.
I believe that if the documentation describes the risks of enabling the option, there will be no cases of misuse by users who want to connect with TLS enabled.

However, I think there are security risks involved.
I assume that the Kueue Configuration API is used to enable/disable this functionality.
The Kueue Configuration API is managed using ConfigMap, and I think the relative risk is higher because if you can even manipulate ConfigMap, you can expose metrics information without certificate authentication/authorization.

### 2025-04-01T10:18:48Z · @atosatto commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-2768884984)

> Right now, we require that people that access the metrics endpoint must have access to the serviceAccount. But if you want to relax this, then you could say anyone can view metrics of Kueue.

I am currently running Kueue with `internalCertManagement.enabled = false` to provide Kueue with custom certificates for the webhooks. The current implementation of secured metrics is enabling AuthN/AuthZ via tokenreviews and subjectaccessreviews in addition to HTTPs. I think this is amazing for most of the users however it lacks some flexibility that might be required by others.

I think it would be nice to relax this constraint and allow users to configure mTLS to secure metrics scraping without adding the dependency on the Kubernetes API or allow users to meet these bespoke authN/authZ requirements via a sidecar. For example `node-exporter` allows to enable mTLS via 

```yaml
tls_server_config:
  # Certificate and key files for server to use to authenticate to client.
  cert_file: "/etc/node_exporter/server.crt"
  key_file: "/etc/node_exporter/server.key"
  # Enforce mutual TLS.
  # For more detail on clientAuth options: https://golang.org/pkg/crypto/tls/#ClientAuthType
  client_auth_type: "RequireAndVerifyClientCert"
  # CA certificate for client certificate authentication to the server.
  client_ca_file: "/etc/node_exporter/root_ca.crt"
```

### 2025-04-11T18:03:18Z · @jenniferlai43 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-2797670805)

I am running into the same issue, and it would be really difficult to set up certs for our internal metrics scraper (as a workaround) - let me know how I can help to get this into the next release!

### 2025-04-11T18:06:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-2797686129)

Ideally someone adds a small KEP and implements the solution. Seeing the interest Im ok to move it forward with appropriate warning message. cc @tenzen-y

### 2025-04-11T18:22:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-2797722339)

> Ideally someone adds a small KEP and implements the solution. Seeing the interest Im ok to move it forward with appropriate warning message. cc [@tenzen-y](https://github.com/tenzen-y)

+1 on a small KEP. Especially, we want to clarify the assuming use cases and solutions (whether or not we should disable it by default or enable it by default)

- 2025-07-10T18:45:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-3058560966)
- 2025-07-10T18:45:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-08-09T19:39:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-3172057267)
- 2025-08-09T19:39:06Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-09-08T19:49:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-3267716880)
- 2025-09-08T19:49:56Z · @k8s-ci-robot closed this (not_planned)
- 2025-09-08T19:49:57Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4841#issuecomment-3267717166)
- 2026-06-15T00:57:18Z · @kevin85421 referenced in PR [#11264](https://github.com/kubernetes-sigs/kueue/pull/11264)
- 2026-09-23T01:21:10Z · @ankushbbbr referenced in issue [#16029](https://github.com/kubernetes-sigs/kueue/issues/16029)
- 2026-10-02T02:36:58Z · @sohankunkerkar referenced in PR [#16035](https://github.com/kubernetes-sigs/kueue/pull/16035)
- 2026-10-02T05:26:40Z · @ankushbbbr referenced in PR [#16535](https://github.com/kubernetes-sigs/kueue/pull/16535)
- 2026-10-19T17:41:08Z · @AaronLiChen referenced in issue [#17432](https://github.com/kubernetes-sigs/kueue/issues/17432)
