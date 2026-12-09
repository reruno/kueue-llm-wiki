---
kind: issue
number: 6413
title: "Release v0.12.7"
url: "https://github.com/kubernetes-sigs/kueue/issues/6413"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-04T09:20:40Z
updated: 2025-08-11T14:36:16Z
closed: 2025-08-11T14:36:15Z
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

# Issue #6413: Release v0.12.7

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
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/6527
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
      to production: https://github.com/kubernetes/k8s.io/pull/8391
  - [x] Update `registry.k8s.io/images/k8s-staging-kueue/images.yaml`.
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [GitHub releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.12.7
- [x] Run the [openvex action](https://github.com/kubernetes-sigs/kueue/actions/workflows/openvex.yaml) to generate openvex data. The action will add the file to the release artifacts.
- [x] Run the [SBOM action](https://github.com/kubernetes-sigs/kueue/actions/workflows/sbom.yaml) to generate the SBOM and add it to the release.
- [x] Update the `main` branch :
  - [ ] Update `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Release notes in the `CHANGELOG`
  - [ ] `SECURITY-INSIGHTS.yaml` values by running `make update-security-insights GIT_TAG=$VERSION`
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/6529
  - [x] Cherry-pick the pull request onto the `website` branch
- [x] For major or minor releases, merge the `main` branch into the `website` branch to publish the updated documentation.
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`.   https://groups.google.com/u/1/a/kubernetes.io/g/wg-batch/c/W1XcZ--kMwA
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
Changes since `v0.12.6`:

## Changes by Kind

### Bug or Regression

- Fix support for PodGroup integration used by external controllers, which determine the 
  the target LocalQueue and the group size only later. In that case the hash would not be 
  computed resulting in downstream issues for ProvisioningRequest.
  
  Now such an external controller can indicate the control over the PodGroup by adding
  the `kueue.x-k8s.io/pod-suspending-parent` annotation, and later patch the Pods by setting
  other metadata, like the kueue.x-k8s.io/queue-name label to initiate scheduling of the PodGroup. (#6463, @pawloch00)
- TAS: fix the bug that Kueue is crashing when PodSet has size 0, eg. no workers in LeaderWorkerSet instance. (#6524, @mimowo)
```

## Timeline

- 2025-08-04T09:20:40Z · @mimowo assigned @mimowo
- 2025-08-04T09:20:41Z · @mimowo assigned @tenzen-y
- 2025-08-04T12:32:41Z · @mbobrovskyi referenced in PR [#6423](https://github.com/kubernetes-sigs/kueue/pull/6423)
- 2025-08-04T12:35:18Z · @mbobrovskyi referenced in PR [#6425](https://github.com/kubernetes-sigs/kueue/pull/6425)
- 2025-08-04T12:38:15Z · @mbobrovskyi referenced in PR [#6426](https://github.com/kubernetes-sigs/kueue/pull/6426)
- 2025-08-06T08:28:21Z · @mbobrovskyi referenced in PR [#6479](https://github.com/kubernetes-sigs/kueue/pull/6479)

### 2025-08-11T12:10:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6413#issuecomment-3174499309)

LGTM

- 2025-08-11T13:03:18Z · @tenzen-y referenced in PR [#6527](https://github.com/kubernetes-sigs/kueue/pull/6527)
- 2025-08-11T13:14:34Z · @tenzen-y referenced in kubernetes/k8s.io PR [#8391](https://github.com/kubernetes/k8s.io/pull/8391)
- 2025-08-11T13:21:24Z · @tenzen-y referenced in PR [#6529](https://github.com/kubernetes-sigs/kueue/pull/6529)

### 2025-08-11T14:04:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6413#issuecomment-3174996175)

I verified the promoted images:

```shell
$ helm template oci://registry.k8s.io/kueue/charts/kueue --set enableKueueViz=true --version 0.12.7 | grep registry.k8s.io
Pulled: registry.k8s.io/kueue/charts/kueue:0.12.7
Digest: sha256:6092b5a6fb5a21f4b56b0ad3901dc33da070291c598384f47c899c92868ab680
          image: 'registry.k8s.io/kueue/kueueviz-backend:v0.12.7'
          image: 'registry.k8s.io/kueue/kueueviz-frontend:v0.12.7'
        image: "registry.k8s.io/kueue/kueue:v0.12.7"

$ docker run --pull=always -it registry.k8s.io/kueue/kueue:v0.12.7
v0.12.7: Pulling from kueue/kueue
...
Digest: sha256:bcdee5cd41586fe9aa8516f663cef82718018f620c289fbd92c4ed38708c085e
Status: Downloaded newer image for registry.k8s.io/kueue/kueue:v0.12.7
...
{"level":"info","ts":"2025-08-11T14:02:48.130664918Z","logger":"setup","caller":"kueue/main.go:146","msg":"Initializing","gitVersion":"v0.12.7","gitCommit":"3324ba465ded9b03a2b857ed9421da8cbc016930"}

$ docker run --pull=always -it registry.k8s.io/kueue/kueueviz-backend:v0.12.7
v0.12.7: Pulling from kueue/kueueviz-backend
...
Digest: sha256:df1fcc488a05c5e8d773f7117c35847ced2a7f82c4285d76041dc80dc27c0b91
Status: Downloaded newer image for registry.k8s.io/kueue/kueueviz-backend:v0.12.7

$ docker run --pull=always -it registry.k8s.io/kueue/kueueviz-frontend:v0.12.7
v0.12.7: Pulling from kueue/kueueviz-frontend
...
Digest: sha256:51a3465084def1c3cd2b5cb823b4967f1f6163d3c114f0c64a71c8c240270bcc
Status: Downloaded newer image for registry.k8s.io/kueue/kueueviz-frontend:v0.12.7
```

### 2025-08-11T14:36:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6413#issuecomment-3175154231)

Closing
as finished. Thank you to everyone!

/close

- 2025-08-11T14:36:15Z · @k8s-ci-robot closed this (completed)
- 2025-08-11T14:36:16Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6413#issuecomment-3175154734)
