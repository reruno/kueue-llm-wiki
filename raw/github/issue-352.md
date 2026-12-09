---
kind: issue
number: 352
title: "Release v0.2.1"
url: "https://github.com/kubernetes-sigs/kueue/issues/352"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-08-24T17:16:43Z
updated: 2022-08-26T14:58:46Z
closed: 2022-08-26T14:58:46Z
labels: []
milestone: null
assignees: ["alculquicondor", "denkensk", "ArangoGutierrez", "ahg-g"]
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez", "denkensk", "kerthcet"]
mentioned: ["kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #352: Release v0.2.1

## Description

#### Release Checklist

- [x] All [OWNERS](https://github.com/kubernetes-sigs/kueue/blob/main/OWNERS) must LGTM the release proposal
- [x] Verify that the changelog in this issue is up-to-date
- [x] For major or minor releases (v$MAJ.$MIN.0), create a new release branch.
  - [x] an OWNER creates a vanilla release branch with
        `git branch release-$MAJ.$MIN main`
  - [x] An OWNER pushes the new release branch with
        `git push release-$MAJ.$MIN`
- [x] Update things like README, deployment templates, docs, configuration, test/e2e flags.
      Submit a PR against the release branch: #357
- [x] An OWNER [prepares a draft release](https://github.com/kubernetes-sigs/kueue/releases)
  - [x] Write the change log into the draft release.
  - [x] Run
      `make artifacts IMAGE_REGISTRY=registry.k8s.io/kueue GIT_TAG=$VERSION`
      to generate the artifacts and upload the files in the `artifacts` folder
      to the draft release.
- [x] An OWNER creates a signed tag running
     `git tag -s $VERSION`
      and inserts the changelog into the tag description.
      To perform this step, you need [a PGP key registered on github](https://docs.github.com/en/authentication/managing-commit-signature-verification/checking-for-existing-gpg-keys).
- [x] An OWNER pushes the tag with
      `git push $VERSION`
  - Triggers prow to build and publish a staging container image
      `gcr.io/k8s-staging-kueue/kueue:$VERSION`
- [x] Submit a PR against [k8s.io](https://github.com/kubernetes/k8s.io), 
      updating `k8s.gcr.io/images/k8s-staging-kueue/images.yaml` to
      [promote the container images](https://github.com/kubernetes/k8s.io/tree/main/k8s.gcr.io#image-promoter)
      to production: kubernetes/k8s.io#4142
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [Github releases page](https://github.com/kubernetes-sigs/kueue/releases).
- [x] Add a link to the tagged release in this issue: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.2.0
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`
- [x] Add a link to the release announcement in this issue: https://groups.google.com/a/kubernetes.io/g/wg-batch/c/7Ayju9Lfg2s
- [x] For a major or minor release, update `README.md` and `docs/setup/install.md`
      in `main` branch: #359 >
- [x] For a major or minor release, create an unannotated _devel_ tag in the
      `main` branch, on the first commit that gets merged after the release
       branch has been created (presumably the README update commit above), and, push the tag:
      `DEVEL=v0.$(($MAJ+1)).0-devel; git tag $DEVEL main && git push $DEVEL`
      This ensures that the devel builds on the `main` branch will have a meaningful version number.
- [x] Close this issue

#### Changelog

```md
Changes since `v0.1.0`:

### Features

- Upgrade the API version from v1alpha1 to v1alpha2. v1alpha1 is no longer supported.
  v1alpha2 includes the following changes:
  - Rename Queue to LocalQueue.
  - Remove ResourceFlavor.labels. Use ResourceFlavor.metadata.labels instead.
- Add webhooks to validate and to add defaults to all kueue APIs.
- Add internal cert manager to serve webhooks with TLS.
- Use finalizers to prevent ClusterQueues and ResourceFlavors in use from being
  deleted prematurely.
- Support [codependent resources](/docs/concepts/cluster_queue.md#codepedent-resources)
  by assigning the same flavor to codependent resources in a pod set.
- Support [pod overhead](https://kubernetes.io/docs/concepts/scheduling-eviction/pod-overhead/)
  in Workload pod sets.
- Set requests to limits if requests are not set in a Workload pod set,
  matching [internal defaulting for k8s Pods](https://kubernetes.io/docs/reference/kubernetes-api/workload-resources/pod-v1/#resources).
- Add [prometheus metrics](/docs/reference/metrics.md) to monitor health of
  the system and the status of ClusterQueues.
- Use Server Side Apply for Workload admission to reduce API conflicts.

### Bug fixes

- Fix bug that caused Workloads that don't match the ClusterQueue's
  namespaceSelector to block other Workloads in StrictFIFO ClusterQueues.
- Fix the number of pending workloads in BestEffortFIFO ClusterQueues status.
- Fix a bug in BestEffortFIFO ClusterQueues where a workload might not be
  retried after a transient error.
- Fix requeuing an out-of-date workload when failed to admit it.
- Fix a bug in BestEffortFIFO ClusterQueues where inadmissible workloads
  were not removed from the ClusterQueue when removing the corresponding Queue.
```

## Timeline

- 2022-08-24T17:16:43Z · @alculquicondor assigned @alculquicondor
- 2022-08-24T17:16:44Z · @alculquicondor assigned @denkensk
- 2022-08-24T17:16:44Z · @alculquicondor assigned @ArangoGutierrez
- 2022-08-24T17:16:44Z · @alculquicondor assigned @ahg-g

### 2022-08-24T17:17:20Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1226012094)

Let's start by collecting LGTMs. We are waiting on #351 to merge.

- 2022-08-24T17:17:52Z · @alculquicondor referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)

### 2022-08-24T20:07:43Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1226225770)

/lgtm

### 2022-08-24T21:26:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1226389670)

All PRs are merged now

### 2022-08-24T21:26:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1226390645)

oh, forgot to cc @kerthcet

### 2022-08-24T23:28:00Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1226595638)

Maybe 
- Features:
    1. Support SSA in workload Admission.
    2. Support finalizers to clusterQueue and resourceFlavor
    3. Support internal cert management rather than introducing a third-party one like cert-manger

### 2022-08-24T23:29:26Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1226596488)

Others LGTM.

- 2022-08-25T14:50:59Z · @alculquicondor referenced in PR [#354](https://github.com/kubernetes-sigs/kueue/pull/354)

### 2022-08-25T14:52:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1227369372)

I wasn't sure if those were user-visible enough, but opened a PR nevertheless #354

### 2022-08-25T19:37:59Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1227683790)

Back to ready :)

- 2022-08-25T19:49:54Z · @alculquicondor referenced in PR [#357](https://github.com/kubernetes-sigs/kueue/pull/357)

### 2022-08-25T20:03:08Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1227703908)

/lgtm

- 2022-08-25T20:27:09Z · @alculquicondor referenced in kubernetes/k8s.io PR [#4142](https://github.com/kubernetes/k8s.io/pull/4142)
- 2022-08-25T22:54:10Z · @alculquicondor referenced in kubernetes/k8s.io PR [#4144](https://github.com/kubernetes/k8s.io/pull/4144)
- 2022-08-25T23:49:29Z · @alculquicondor referenced in kubernetes/k8s.io PR [#4147](https://github.com/kubernetes/k8s.io/pull/4147)

### 2022-08-25T23:51:23Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1227864703)

/lgtm

- 2022-08-26T00:02:33Z · @alculquicondor referenced in PR [#358](https://github.com/kubernetes-sigs/kueue/pull/358)
- 2022-08-26T14:39:44Z · @alculquicondor referenced in PR [#359](https://github.com/kubernetes-sigs/kueue/pull/359)
- 2022-08-26T14:41:07Z · @alculquicondor changed the title from "Release v0.2.0"

### 2022-08-26T14:58:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1228602267)

/close
Release steps completed

- 2022-08-26T14:58:46Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/352#issuecomment-1228602451)
- 2022-08-26T14:58:46Z · @k8s-ci-robot closed this (completed)
