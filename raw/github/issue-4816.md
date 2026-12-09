---
kind: issue
number: 4816
title: "Release v0.10.4"
url: "https://github.com/kubernetes-sigs/kueue/issues/4816"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-28T12:47:47Z
updated: 2025-03-28T18:19:38Z
closed: 2025-03-28T18:18:37Z
labels: []
milestone: null
assignees: ["mimowo", "tenzen-y"]
participants: ["mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #4816: Release v0.10.4

## Description

#### Release Checklist

- [x] [OWNERS](https://github.com/kubernetes-sigs/kueue/blob/main/OWNERS) must LGTM the release proposal.
  At least two for minor or major releases. At least one for a patch release.
- [x] Verify that the changelog in this issue and the CHANGELOG folder is up-to-date
  - [x] Use https://github.com/kubernetes/release/tree/master/cmd/release-notes to gather notes.
    Example: `release-notes --org kubernetes-sigs --repo kueue --branch release-0.3 --start-sha 4a0ebe7a3c5f2775cdf5fc7d60c23225660f8702 --end-sha a51cf138afe65677f5f5c97f8f8b1bc4887f73d2 --dependencies=false --required-author=""`
- [ ] For major or minor releases (v$MAJ.$MIN.0), create a new release branch.
  - [ ] An OWNER creates a vanilla release branch with
        `git branch release-$MAJ.$MIN main`
  - [ ] An OWNER pushes the new release branch with
        `git push upstream release-$MAJ.$MIN`
- [ ] Update the release branch:
  - [x] Update `RELEASE_BRANCH` and `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Update the `CHANGELOG`
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/4825
- [x] An OWNER creates a signed tag running
     `git tag -s $VERSION`
      and inserts the changelog into the tag description.
      To perform this step, you need [a PGP key registered on github](https://docs.github.com/en/authentication/managing-commit-signature-verification/checking-for-existing-gpg-keys).
- [x] An OWNER pushes the tag with
      `git push upstream $VERSION`
  - Triggers prow to build and publish a staging container image
      `us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:$VERSION`
- [x] An OWNER [prepares a draft release](https://github.com/kubernetes-sigs/kueue/releases)
  - [x] Create the draft release poiting out to the created tag.
  - [x] Write the change log into the draft release.
  - [x] Run
      `make artifacts IMAGE_REGISTRY=registry.k8s.io/kueue GIT_TAG=$VERSION`
      to generate the artifacts in the `artifacts` folder.
  - [x] Upload the files in the `artifacts` folder to the draft release - either
      via UI or `gh release --repo kubernetes-sigs/kueue upload $VERSION artifacts/*`.
- [x] Submit a PR against [k8s.io](https://github.com/kubernetes/k8s.io) to
      [promote the container images and Helm Chart](https://github.com/kubernetes/k8s.io/tree/main/registry.k8s.io#image-promoter)
      to production: https://github.com/kubernetes/k8s.io/pull/7948
  - [x] Update `registry.k8s.io/images/k8s-staging-kueue/images.yaml`.
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [GitHub releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.10.4
- [x] Run the [openvex action](https://github.com/kubernetes-sigs/kueue/actions/workflows/openvex.yaml) to generate openvex data. The action will add the file to the release artifacts.
- [x] Run the [SBOM action](https://github.com/kubernetes-sigs/kueue/actions/workflows/sbom.yaml) to generate the SBOM and add it to the release.
- [ ] Update the `main` branch :
  - [ ] Update `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Release notes in the `CHANGELOG`
  - [ ] `SECURITY-INSIGHTS.yaml` values by running `make update-security-insights GIT_TAG=$VERSION`
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/4828
  - [x] Cherry-pick the pull request onto the `website` branch
- [ ] For major or minor releases, merge the `main` branch into the `website` branch to publish the updated documentation.
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`.   
- [ ] For a major or minor release, prepare the repo for the next version:
  - [ ] Create an unannotated _devel_ tag in the
        `main` branch, on the first commit that gets merged after the release
         branch has been created (presumably the README update commit above), and, push the tag:
        `DEVEL=v$MAJ.$(($MIN+1)).0-devel; git tag $DEVEL main && git push upstream $DEVEL`
        This ensures that the devel builds on the `main` branch will have a meaningful version number.
  - [ ] Create a milestone for the next minor release and update prow to set it automatically for new PRs:
        
  - [ ] Create the presubmits and the periodic jobs for the next patch release:
        
  - [ ] Drop CI Jobs for testing the out-of-support branch:
        

#### Changelog

```markdown
Changes since `v0.10.3`:

## Changes by Kind

### Bug or Regression

- Fix bug which resulted in under-utilization of the resources in a Cohort.
  Now, when a ClusterQueue is configured with `preemption.reclaimWithinCohort: Any`,
  its resources can be lent out more freely, as we are certain that we can reclaim
  them later. Please see PR #4813 for detailed description of scenario. (#4823, @gabesaba)
- Revert making ClusterQueue.Preemption.BorrowWithinCohort as no-op when used with FairSharing, by reverting
  https://github.com/kubernetes-sigs/kueue/pull/4165, which was done to prevent infinite-preemption loops as
  described in https://github.com/kubernetes-sigs/kueue/issues/3779. However, it causes issues with upgrading for
  users who use that combination. This configuration remains deprecated and can be removed without any notice
  in future releases, so please consider alternatives. (#4819, @mimowo)
```

## Timeline

- 2025-03-28T12:47:47Z · @mimowo assigned @mimowo
- 2025-03-28T12:47:48Z · @mimowo assigned @tenzen-y

### 2025-03-28T13:34:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4816#issuecomment-2761384525)

+1

### 2025-03-28T16:53:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4816#issuecomment-2761917659)

FYI I have manually updated the release note for #4819 as the release-notes script was somehow reporting the note for the original PR, not the revert.

### 2025-03-28T16:55:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4816#issuecomment-2761920670)

> FYI I have manually updated the release note for [#4819](https://github.com/kubernetes-sigs/kueue/pull/4819) as the release-notes script was somehow reporting the note for the original PR, not the revert.

I have checked the same situation in my local as well. It might be better to investigate the way to avoid this unexpected release note in a follow-up

- 2025-03-28T17:00:10Z · @mimowo referenced in PR [#4825](https://github.com/kubernetes-sigs/kueue/pull/4825)
- 2025-03-28T17:36:59Z · @mimowo referenced in kubernetes/k8s.io PR [#7948](https://github.com/kubernetes/k8s.io/pull/7948)

### 2025-03-28T17:51:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4816#issuecomment-2762049369)

> I have checked the same situation in my local as well. It might be better to investigate the way to avoid this unexpected release note in a follow-up

Makes sense, I opened: https://github.com/kubernetes/release/issues/3966

### 2025-03-28T17:57:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4816#issuecomment-2762063563)

It is out, image:

```
> docker run -it registry.k8s.io/kueue/kueue:v0.10.4
Unable to find image 'registry.k8s.io/kueue/kueue:v0.10.4' locally
v0.10.4: Pulling from kueue/kueue
Digest: sha256:b0f482ccb93175eebb3f620b84ae109f4ea1f961fb899f23743a774ba6dcc8f5
Status: Downloaded newer image for registry.k8s.io/kueue/kueue:v0.10.4
{"level":"info","ts":"2025-03-28T17:55:49.735812362Z","logger":"setup","caller":"kueue/main.go:423","msg":"Successfully loaded configuration","config":"apiVersion: config.kueue.x-k8s.io/v1beta1\nclientConnection:\n  burst: 30\n  qps: 20\nhealth:\n  healthProbeBindAddress: :8081\nintegrations:\n  frameworks:\n  - batch/job\n  podOptions:\n    namespaceSelector:\n      matchExpressions:\n      - key: kubernetes.io/metadata.name\n        operator: NotIn\n        values:\n        - kube-system\n        - kueue-system\n    podSelector: {}\ninternalCertManagement:\n  enable: true\n  webhookSecretName: kueue-webhook-server-cert\n  webhookServiceName: kueue-webhook-service\nkind: Configuration\nleaderElection:\n  leaderElect: true\n  leaseDuration: 15s\n  renewDeadline: 10s\n  resourceLock: leases\n  resourceName: c1f6bfd2.kueue.x-k8s.io\n  resourceNamespace: \"\"\n  retryPeriod: 2s\nmanageJobsWithoutQueueName: false\nmanagedJobsNamespaceSelector:\n  matchExpressions:\n  - key: kubernetes.io/metadata.name\n    operator: NotIn\n    values:\n    - kube-system\n    - kueue-system\nmetrics:\n  bindAddress: :8080\nmultiKueue:\n  gcInterval: 1m0s\n  origin: multikueue\n  workerLostTimeout: 15m0s\nnamespace: kueue-system\nqueueVisibility:\n  clusterQueues:\n    maxCount: 10\n  updateIntervalSeconds: 5\nwebhook:\n  port: 9443\n"}
{"level":"info","ts":"2025-03-28T17:55:49.735993562Z","logger":"setup","caller":"kueue/main.go:141","msg":"Initializing","gitVersion":"v0.10.4","gitCommit":"7989ff1628e083fe93c5da57d235403227172132"}
```
charts:
```
> helm template oci://registry.k8s.io/kueue/charts/kueue --version 0.10.4 | grep registry.k8s.io/kueue/kueue:v0.10.4
        image: "registry.k8s.io/kueue/kueue:v0.10.4"
```

- 2025-03-28T18:06:29Z · @mimowo referenced in PR [#4828](https://github.com/kubernetes-sigs/kueue/pull/4828)

### 2025-03-28T18:18:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4816#issuecomment-2762108982)

/close

- 2025-03-28T18:18:37Z · @k8s-ci-robot closed this (completed)
- 2025-03-28T18:18:38Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4816#issuecomment-2762109184)
