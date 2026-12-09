---
kind: issue
number: 5458
title: "Release v0.11.6"
url: "https://github.com/kubernetes-sigs/kueue/issues/5458"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-03T07:03:35Z
updated: 2025-06-03T17:34:39Z
closed: 2025-06-03T17:34:38Z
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

# Issue #5458: Release v0.11.6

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
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/5483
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
      to production: https://github.com/kubernetes/k8s.io/pull/8160
  - [x] Update `registry.k8s.io/images/k8s-staging-kueue/images.yaml`.
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [GitHub releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.11.6
- [x] Run the [openvex action](https://github.com/kubernetes-sigs/kueue/actions/workflows/openvex.yaml) to generate openvex data. The action will add the file to the release artifacts.
- [x] Run the [SBOM action](https://github.com/kubernetes-sigs/kueue/actions/workflows/sbom.yaml) to generate the SBOM and add it to the release.
- [x] Update the `main` branch :
  - [ ] Update `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Release notes in the `CHANGELOG`
  - [ ] `SECURITY-INSIGHTS.yaml` values by running `make update-security-insights GIT_TAG=$VERSION`
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/5486
  - [x] Cherry-pick the pull request onto the `website` branch
- [ ] For major or minor releases, merge the `main` branch into the `website` branch to publish the updated documentation.
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`.   https://groups.google.com/u/1/a/kubernetes.io/g/wg-batch/c/XLCJPpIqYFI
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
Changes since `v0.11.5`:

## Changes by Kind

### Bug or Regression

- Fix a bug that would allow a user to bypass localQueueDefaulting. (#5478, @dgrove-oss)
- RBAC permissions for the Cohort API to update & read by admins are now created out of the box. (#5434, @vladikkuzn)
- TAS: Fix a bug that LeastFreeCapacity Algorithm does not respect level ordering (#5468, @tenzen-y)
```

## Timeline

- 2025-06-03T07:03:35Z · @mimowo assigned @mimowo
- 2025-06-03T07:03:35Z · @mimowo assigned @tenzen-y

### 2025-06-03T15:10:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5458#issuecomment-2935863503)

+1

- 2025-06-03T16:07:34Z · @tenzen-y referenced in PR [#5483](https://github.com/kubernetes-sigs/kueue/pull/5483)
- 2025-06-03T16:44:24Z · @tenzen-y referenced in kubernetes/k8s.io PR [#8160](https://github.com/kubernetes/k8s.io/pull/8160)
- 2025-06-03T17:21:13Z · @tenzen-y referenced in PR [#5486](https://github.com/kubernetes-sigs/kueue/pull/5486)

### 2025-06-03T17:25:04Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5458#issuecomment-2936404027)

I verified the released images.

```shell
$ helm template oci://registry.k8s.io/kueue/charts/kueue --version 0.11.6 | grep registry.k8s.io 
Pulled: registry.k8s.io/kueue/charts/kueue:0.11.6
Digest: sha256:97e6c580598f95d71434d67a6a1fb47d66e45fd02deaf5c99934cbf34f50475b
        image: "registry.k8s.io/kueue/kueue:v0.11.6"

$ docker run --pull=always -it registry.k8s.io/kueue/kueue:v0.11.6
v0.11.6: Pulling from kueue/kueue
b174a0c7b99f: Pull complete 
Digest: sha256:af7bd2c19fde17fd24991ec1eb8e8ef18a4f3dbae8a0904ea634b0c24bebc597
Status: Downloaded newer image for registry.k8s.io/kueue/kueue:v0.11.6
...
{"level":"info","ts":"2025-06-03T17:24:44.388833754Z","logger":"setup","caller":"kueue/main.go:146","msg":"Initializing","gitVersion":"v0.11.6","gitCommit":"73bfc9a724249104e8bd82d2bc16d4033585f969"}
```

### 2025-06-03T17:34:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5458#issuecomment-2936434274)

/close

- 2025-06-03T17:34:38Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5458#issuecomment-2936434456)
- 2025-06-03T17:34:38Z · @k8s-ci-robot closed this (completed)
