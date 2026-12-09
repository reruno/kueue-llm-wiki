---
kind: issue
number: 6112
title: "Release v0.12.5"
url: "https://github.com/kubernetes-sigs/kueue/issues/6112"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-21T10:05:25Z
updated: 2025-07-28T17:43:59Z
closed: 2025-07-28T17:43:58Z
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
comments: 5
---

# Issue #6112: Release v0.12.5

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
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/6212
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
      to production: https://github.com/kubernetes/k8s.io/pull/8338
  - [x] Update `registry.k8s.io/images/k8s-staging-kueue/images.yaml`.
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [GitHub releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.12.5
- [x] Run the [openvex action](https://github.com/kubernetes-sigs/kueue/actions/workflows/openvex.yaml) to generate openvex data. The action will add the file to the release artifacts.
- [x] Run the [SBOM action](https://github.com/kubernetes-sigs/kueue/actions/workflows/sbom.yaml) to generate the SBOM and add it to the release.
- [ ] Update the `main` branch :
  - [ ] Update `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [ ] Release notes in the `CHANGELOG`
  - [ ] `SECURITY-INSIGHTS.yaml` values by running `make update-security-insights GIT_TAG=$VERSION`
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/6218
  - [ ] Cherry-pick the pull request onto the `website` branch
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
Changes since `v0.12.4`:

## Changes by Kind

### Bug or Regression

- Emit the Workload event indicating eviction when LocalQueue is stopped (#5994, @amy)
- Fix incorrect workload admission after CQ is deleted in a cohort reducing the amount of available quota. The culprit of the issue was that the cached amount of quota was not updated on CQ deletion. (#6026, @amy)
```

## Timeline

- 2025-07-21T10:05:25Z · @mimowo assigned @mimowo
- 2025-07-21T10:05:25Z · @mimowo assigned @tenzen-y

### 2025-07-21T11:05:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6112#issuecomment-3096229229)

We are aiming for July 25th.

### 2025-07-22T12:27:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6112#issuecomment-3102499880)

LGTM

- 2025-07-28T15:15:37Z · @mimowo referenced in PR [#6212](https://github.com/kubernetes-sigs/kueue/pull/6212)
- 2025-07-28T16:32:44Z · @mimowo referenced in kubernetes/k8s.io PR [#8338](https://github.com/kubernetes/k8s.io/pull/8338)

### 2025-07-28T16:55:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6112#issuecomment-3128145040)

Sanity checks:
```
> docker run --rm --pull=always -it registry.k8s.io/kueue/kueue:v0.12.5
v0.12.5: Pulling from kueue/kueue
Digest: sha256:ce8588be5142ef161a1ee0ed664abb25fc43da630340873119d473f5dc9fcddf
Status: Image is up to date for registry.k8s.io/kueue/kueue:v0.12.5
{"level":"info","ts":"2025-07-28T16:53:02.513750263Z","logger":"setup","caller":"kueue/main.go:468","msg":"Successfully loaded configuration","config":"apiVersion: config.kueue.x-k8s.io/v1beta1\nclientConnection:\n  burst: 30\n  qps: 20\nhealth:\n  healthProbeBindAddress: :8081\nintegrations:\n  frameworks:\n  - batch/job\ninternalCertManagement:\n  enable: true\n  webhookSecretName: kueue-webhook-server-cert\n  webhookServiceName: kueue-webhook-service\nkind: Configuration\nleaderElection:\n  leaderElect: true\n  leaseDuration: 15s\n  renewDeadline: 10s\n  resourceLock: leases\n  resourceName: c1f6bfd2.kueue.x-k8s.io\n  resourceNamespace: \"\"\n  retryPeriod: 2s\nmanageJobsWithoutQueueName: false\nmanagedJobsNamespaceSelector:\n  matchExpressions:\n  - key: kubernetes.io/metadata.name\n    operator: NotIn\n    values:\n    - kube-system\n    - kueue-system\nmetrics:\n  bindAddress: :8443\nmultiKueue:\n  gcInterval: 1m0s\n  origin: multikueue\n  workerLostTimeout: 15m0s\nnamespace: kueue-system\nqueueVisibility:\n  clusterQueues:\n    maxCount: 10\n  updateIntervalSeconds: 5\nwebhook:\n  certDir: /tmp/k8s-webhook-server/serving-certs\n  port: 9443\n"}
{"level":"info","ts":"2025-07-28T16:53:02.513947874Z","logger":"setup","caller":"kueue/main.go:146","msg":"Initializing","gitVersion":"v0.12.5","gitCommit":"b0f136c54c72a1dd8b4ee23073d9c8ff91347a3b"}
```
helm:
```
> helm template oci://registry.k8s.io/kueue/charts/kueue --set enableKueueViz=true --version 0.12.5 | grep registry.k8s.io
Pulled: registry.k8s.io/kueue/charts/kueue:0.12.5
          image: 'registry.k8s.io/kueue/kueueviz-backend:v0.12.5'
          image: 'registry.k8s.io/kueue/kueueviz-frontend:v0.12.5'
        image: "registry.k8s.io/kueue/kueue:v0.12.5"
```
```
> docker run --pull=always -it registry.k8s.io/kueue/kueueviz-backend:v0.12.5
v0.12.5: Pulling from kueue/kueueviz-backend
...
e3134861ac9f: Pull complete 
Digest: sha256:c58c86bf1e5f0e85c3a13a0faa524bd4d5588d7513d133a9fbc8b838e2ddb3a1
Status: Downloaded newer image for registry.k8s.io/kueue/kueueviz-backend:v0.12.5
```
```
> docker run --pull=always -it registry.k8s.io/kueue/kueueviz-frontend:v0.12.5
v0.12.5: Pulling from kueue/kueueviz-frontend
....
Digest: sha256:6fb9398dc1896d24ad3a8b90de0f9cf0bc453f59382a1d48abee06016cb8e274
Status: Downloaded newer image for registry.k8s.io/kueue/kueueviz-frontend:v0.12.5
```

- 2025-07-28T17:05:05Z · @mimowo referenced in PR [#6218](https://github.com/kubernetes-sigs/kueue/pull/6218)

### 2025-07-28T17:43:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6112#issuecomment-3128328446)

/close

- 2025-07-28T17:43:59Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6112#issuecomment-3128328723)
- 2025-07-28T17:43:59Z · @k8s-ci-robot closed this (completed)
