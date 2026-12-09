---
kind: issue
number: 6770
title: "Release v0.13.4"
url: "https://github.com/kubernetes-sigs/kueue/issues/6770"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-09T12:54:34Z
updated: 2025-09-15T05:34:58Z
closed: 2025-09-15T05:34:58Z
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
comments: 4
---

# Issue #6770: Release v0.13.4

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
- [x] Update the release branch:
  - [x] Update `RELEASE_BRANCH` and `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Update the `CHANGELOG`
  - [x] Submit a pull request with the changes: #6807 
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
      to production: https://github.com/kubernetes/k8s.io/pull/8502
  - [x] Update `registry.k8s.io/images/k8s-staging-kueue/images.yaml`.
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [GitHub releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.13.4
- [x] Run the [openvex action](https://github.com/kubernetes-sigs/kueue/actions/workflows/openvex.yaml) to generate openvex data. The action will add the file to the release artifacts.
- [x] Run the [SBOM action](https://github.com/kubernetes-sigs/kueue/actions/workflows/sbom.yaml) to generate the SBOM and add it to the release.
- [ ] Update the `main` branch :
  - [x] Update `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Release notes in the `CHANGELOG`
  - [x] `SECURITY-INSIGHTS.yaml` values by running `make update-security-insights GIT_TAG=$VERSION`
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/6808
  - [x] Cherry-pick the pull request onto the `website` branch
- [ ] For major or minor releases, merge the `main` branch into the `website` branch to publish the updated documentation.
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`.   https://groups.google.com/u/1/a/kubernetes.io/g/wg-batch/c/_NriWvkbEdk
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
Changes since `v0.13.3`:

## Changes by Kind

### Feature

- TAS: Implicit mode schedules consecutive indexes as close as possible (rank-ordering). (#6706, @PBundyra)

### Bug or Regression

- AFS: Fixed kueue-controller-manager crash when enabled AdmissionFairSharing feature gate without AdmissionFairSharing config. (#6671, @mbobrovskyi)
- FS: Fix the algorithm bug for identifying preemption candidates, as it could return a different
  set of preemption target workloads (pseudo random) in consecutive attempts in tie-break scenarios,
  resulting in excessive preemptions. (#6784, @PBundyra)
- Fix the validation messages when attempting to remove the queue-name label from a Deployment or StatefulSet. (#6717, @Panlq)
- Helm: Fixed a bug preventing Kueue from starting after installing via Helm with a release name other than "kueue" (#6801, @mbobrovskyi)

```

## Timeline

- 2025-09-09T12:54:35Z · @mimowo assigned @mimowo
- 2025-09-09T12:54:35Z · @mimowo assigned @tenzen-y

### 2025-09-12T14:56:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6770#issuecomment-3285614505)

+1

- 2025-09-12T15:12:22Z · @mimowo referenced in PR [#6807](https://github.com/kubernetes-sigs/kueue/pull/6807)
- 2025-09-12T15:13:05Z · @mimowo referenced in PR [#6808](https://github.com/kubernetes-sigs/kueue/pull/6808)
- 2025-09-12T16:56:32Z · @mimowo referenced in kubernetes/k8s.io PR [#8502](https://github.com/kubernetes/k8s.io/pull/8502)

### 2025-09-12T17:14:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6770#issuecomment-3286184139)

sanity checks:

```
❯ helm template oci://registry.k8s.io/kueue/charts/kueue --set enableKueueViz=true --version 0.13.4 | grep registry.k8s.io
Pulled: registry.k8s.io/kueue/charts/kueue:0.13.4
Digest: sha256:058d87dd694f4cd381e3c9e0da0e3c1996b5ac0f33d2aca52e2af6ee839ea2df
          image: 'registry.k8s.io/kueue/kueueviz-backend:v0.13.4'
          image: 'registry.k8s.io/kueue/kueueviz-frontend:v0.13.4'
        image: "registry.k8s.io/kueue/kueue:v0.13.4"

❯ docker run --pull=always -it registry.k8s.io/kueue/kueue:v0.13.4
v0.13.4: Pulling from kueue/kueue
Digest: sha256:3b37ef8ae1855065fbbe3fffe0b8860434557668cd8cae43c9040f1b561b0c9d
Status: Image is up to date for registry.k8s.io/kueue/kueue:v0.13.4
{"level":"info","ts":"2025-09-12T17:13:11.885631553Z","logger":"setup","caller":"kueue/main.go:482","msg":"Successfully loaded configuration","config":"apiVersion: config.kueue.x-k8s.io/v1beta1\nclientConnection:\n  burst: 30\n  qps: 20\nhealth:\n  healthProbeBindAddress: :8081\nintegrations:\n  frameworks:\n  - batch/job\ninternalCertManagement:\n  enable: true\n  webhookSecretName: kueue-webhook-server-cert\n  webhookServiceName: kueue-webhook-service\nkind: Configuration\nleaderElection:\n  leaderElect: true\n  leaseDuration: 15s\n  renewDeadline: 10s\n  resourceLock: leases\n  resourceName: c1f6bfd2.kueue.x-k8s.io\n  resourceNamespace: \"\"\n  retryPeriod: 2s\nmanageJobsWithoutQueueName: false\nmanagedJobsNamespaceSelector:\n  matchExpressions:\n  - key: kubernetes.io/metadata.name\n    operator: NotIn\n    values:\n    - kube-system\n    - kueue-system\nmetrics:\n  bindAddress: :8443\nmultiKueue:\n  dispatcherName: kueue.x-k8s.io/multikueue-dispatcher-all-at-once\n  gcInterval: 1m0s\n  origin: multikueue\n  workerLostTimeout: 15m0s\nnamespace: kueue-system\nqueueVisibility:\n  clusterQueues:\n    maxCount: 10\n  updateIntervalSeconds: 5\nwaitForPodsReady: {}\nwebhook:\n  certDir: /tmp/k8s-webhook-server/serving-certs\n  port: 9443\n"}
{"level":"info","ts":"2025-09-12T17:13:11.885808973Z","logger":"setup","caller":"kueue/main.go:147","msg":"Initializing","gitVersion":"v0.13.4","gitCommit":"07ffcfc19fe9c83698a160df1b523b379f45db97","buildDate":"2025-09-12T16:45:04Z"}

❯ docker run --pull=always -it registry.k8s.io/kueue/kueueviz-backend:v0.13.4
v0.13.4: Pulling from kueue/kueueviz-backend
Digest: sha256:5789538f3d438cd4c99694de7fc575410f8d2de130509900af67f11cb57333de
Status: Image is up to date for registry.k8s.io/kueue/kueueviz-backend:v0.13.4
2025/09/12 17:13:42 Starting pprof server on localhost:6060

❯ docker run --pull=always -it registry.k8s.io/kueue/kueueviz-frontend:v0.13.4
v0.13.4: Pulling from kueue/kueueviz-frontend
Digest: sha256:15f58399ca615173087de02c5d2d67fc1eebe03c1133497e9db952408837ab21

```

### 2025-09-15T05:34:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6770#issuecomment-3290555726)

Closing as finished.

/close

- 2025-09-15T05:34:58Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6770#issuecomment-3290555985)
- 2025-09-15T05:34:58Z · @k8s-ci-robot closed this (completed)
