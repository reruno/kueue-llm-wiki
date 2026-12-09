---
kind: issue
number: 5453
title: "Docker images no longer exist for versions before 0.10.3"
url: "https://github.com/kubernetes-sigs/kueue/issues/5453"
state: closed
state_reason: completed
author: "eric-higgins-ai"
author_association: CONTRIBUTOR
created: 2025-06-03T02:32:42Z
updated: 2025-06-03T03:36:41Z
closed: 2025-06-03T03:36:40Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["eric-higgins-ai"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 1
---

# Issue #5453: Docker images no longer exist for versions before 0.10.3

## Description

**What happened**:
I can no longer pull prebuilt docker images for versions <0.10.3.
```
docker pull us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.10.1
Error response from daemon: manifest for us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.10.1 not found: manifest unknown: Failed to fetch "v0.10.1"

docker pull us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.10.2
Error response from daemon: manifest for us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.10.2 not found: manifest unknown: Failed to fetch "v0.10.2"
```

Pulling using digest doesn't work either, so it seems the image was deleted rather than just untagged (this is the digest for v0.10.2):
```
docker pull us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue@sha256:3cc80f3b1588b3e7cf51634cdb73b43d73185ba7be3c3cbb3a086236b3af8292
Error response from daemon: manifest for us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue@sha256:3cc80f3b1588b3e7cf51634cdb73b43d73185ba7be3c3cbb3a086236b3af8292 not found: manifest unknown: Requested entity was not found.
```

However, pulling v0.10.3 works.

I mostly want to understand why this happened. We're relying on kueue in production so images disappearing can cause outages.

**What you expected to happen**:
Prebuilt docker images exist.

## Timeline

- 2025-06-03T02:32:43Z · @eric-higgins-ai labels: added `kind/bug`
- 2025-06-03T03:01:05Z · @eric-higgins-ai changed the title from "Docker images no longer exist for v0.10.1 and v0.10.2"

### 2025-06-03T03:36:40Z · @eric-higgins-ai commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5453#issuecomment-2933279784)

ah wait I think this is our bad. We were using a version of the helm chart off an unmerged branch, and it seems like y'all have some deployment step that replaces the staging repository with registry.k8s.io when releasing

- 2025-06-03T03:36:40Z · @eric-higgins-ai closed this (completed)
