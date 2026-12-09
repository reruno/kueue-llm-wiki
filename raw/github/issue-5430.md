---
kind: issue
number: 5430
title: "Inconsistent `certDir` handling between Kueue configuration and cert-manager rotator."
url: "https://github.com/kubernetes-sigs/kueue/issues/5430"
state: closed
state_reason: completed
author: ichekrygin
author_association: MEMBER
created: 2025-05-31T00:38:07Z
updated: 2025-06-04T04:28:39Z
closed: 2025-06-04T04:28:39Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["ichekrygin", "kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5432]
reactions: 0
comments: 1
---

# Issue #5430: Inconsistent `certDir` handling between Kueue configuration and cert-manager rotator.

## Description

Currently, Kueue allows configuring an alternative `webhook.certDir` via the manager configuration.
However, the internal cert-manager rotator still uses the default constant value:
`/tmp/k8s-webhook-server/serving-certs`.

As a result, if `webhook.certDir` is set to a custom value in the configuration, the Kueue manager fails to start successfully. This issue is particularly impactful when running the Kueue manager with webhook support in local mode, where custom certificate paths are often required.

Expected behavior:
When a custom webhook.certDir is configured, the cert-manager rotator should respect and use that same directory, ensuring compatibility and successful startup.

**What happened**:
The Kueue manager failed to start when a custom (non-default) `certDir` was specified.

**What you expected to happen**:
The Kueue manager should start successfully with the provided custom `certDir`.

**How to reproduce it (as minimally and precisely as possible)**:
Start the Kueue manager with a configuration that sets webhook.certDir to a custom path (different from the default `/tmp/k8s-webhook-server/serving-certs`).

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-05-31T00:38:07Z · @ichekrygin labels: added `kind/bug`
- 2025-05-31T00:40:25Z · @ichekrygin changed the title from "Inconsistent certDir handling between Kueue configuration and cert-manager rotator."

### 2025-05-31T17:09:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5430#issuecomment-2925446969)

Thanks for reporting this! Do you want to investigate ways to fix this?

- 2025-06-01T00:40:04Z · @ichekrygin referenced in PR [#5432](https://github.com/kubernetes-sigs/kueue/pull/5432)
- 2025-06-04T04:28:39Z · @k8s-ci-robot closed this (completed)
