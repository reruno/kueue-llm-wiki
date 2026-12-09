---
kind: issue
number: 5885
title: "Release v0.11.8"
url: "https://github.com/kubernetes-sigs/kueue/issues/5885"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-07T07:41:44Z
updated: 2025-07-09T16:39:23Z
closed: 2025-07-09T16:39:22Z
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

# Issue #5885: Release v0.11.8

## Description

#### Release Checklist

- [x] [OWNERS](https://github.com/kubernetes-sigs/kueue/blob/main/OWNERS) must LGTM the release proposal.
  At least two for minor or major releases. At least one for a patch release.
- [ ] Verify that the changelog in this issue and the CHANGELOG folder is up-to-date
  - [ ] Use https://github.com/kubernetes/release/tree/master/cmd/release-notes to gather notes.
    Example: `release-notes --org kubernetes-sigs --repo kueue --branch release-0.3 --start-sha 4a0ebe7a3c5f2775cdf5fc7d60c23225660f8702 --end-sha a51cf138afe65677f5f5c97f8f8b1bc4887f73d2 --dependencies=false --required-author=""`
- [ ] For major or minor releases (v$MAJ.$MIN.0), create a new release branch.
  - [ ] An OWNER creates a vanilla release branch with
        `git branch release-$MAJ.$MIN main`
  - [ ] An OWNER pushes the new release branch with
        `git push upstream release-$MAJ.$MIN`
- [x] Update the release branch:
  - [x] Update `RELEASE_BRANCH` and `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Update the `CHANGELOG`
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/5912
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
      to production: https://github.com/kubernetes/k8s.io/pull/8283
  - [x] Update `registry.k8s.io/images/k8s-staging-kueue/images.yaml`.
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [GitHub releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.11.8
- [x] Run the [openvex action](https://github.com/kubernetes-sigs/kueue/actions/workflows/openvex.yaml) to generate openvex data. The action will add the file to the release artifacts.
- [x] Run the [SBOM action](https://github.com/kubernetes-sigs/kueue/actions/workflows/sbom.yaml) to generate the SBOM and add it to the release.
- [ ] Update the `main` branch :
  - [ ] Update `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Release notes in the `CHANGELOG`
  - [ ] `SECURITY-INSIGHTS.yaml` values by running `make update-security-insights GIT_TAG=$VERSION`
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/5913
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
Changes since `v0.11.7`:

## Changes by Kind

### Feature

- Helm: Add an option to configure Kueue's mutation webhook with "reinvocationPolicy" (#5785, @mbobrovskyi)

### Bug or Regression

- Fix a bug where the GroupKindConcurrency in Kueue Config is not propagated to the controllers (#5830, @tenzen-y)
- TAS: Fix a bug that Kueue unintentionally gives up a workload scheduling in LeastFreeCapacity if there is at least one unmatched domain. (#5805, @PBundyra)
- TAS: Fix the bug when Kueue crashes if the preemption target, due to quota, is using a node which is already deleted. (#5844, @mimowo)
```

## Timeline

- 2025-07-07T07:41:44Z · @mimowo assigned @mimowo
- 2025-07-07T07:41:44Z · @mimowo assigned @tenzen-y

### 2025-07-08T15:02:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5885#issuecomment-3049314158)

+1

- 2025-07-09T14:12:59Z · @tenzen-y referenced in PR [#5912](https://github.com/kubernetes-sigs/kueue/pull/5912)
- 2025-07-09T14:17:35Z · @tenzen-y referenced in kubernetes/k8s.io PR [#8283](https://github.com/kubernetes/k8s.io/pull/8283)
- 2025-07-09T14:21:08Z · @tenzen-y referenced in PR [#5913](https://github.com/kubernetes-sigs/kueue/pull/5913)

### 2025-07-09T15:50:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5885#issuecomment-3053155461)

I confirmed the promoted image.

```shell
$ docker run --rm registry.k8s.io/kueue/kueue:v0.11.8
Unable to find image 'registry.k8s.io/kueue/kueue:v0.11.8' locally
v0.11.8: Pulling from kueue/kueue
ee4ae02771ef: Pull complete 
Digest: sha256:d264f695ad01dbdc5e239987de6643da6e6598b1e77190bfc7ba0d06d4181164
Status: Downloaded newer image for registry.k8s.io/kueue/kueue:v0.11.8
...
{"level":"info","ts":"2025-07-09T15:48:33.290002884Z","logger":"setup","caller":"kueue/main.go:146","msg":"Initializing","gitVersion":"v0.11.8","gitCommit":"849f056c1849126bdef29d734235f0d35999b18b"}

$ helm template oci://registry.k8s.io/kueue/charts/kueue --version 0.11.8 | grep registry.k8s.io
Pulled: registry.k8s.io/kueue/charts/kueue:0.11.8
Digest: sha256:04198cb02e4dfd140ebbfeab6c7386482f11ac0acc04337e4754ba1626c50808
        image: "registry.k8s.io/kueue/kueue:v0.11.8"
```

### 2025-07-09T16:39:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5885#issuecomment-3053314976)

Done.
/close

- 2025-07-09T16:39:22Z · @k8s-ci-robot closed this (completed)
- 2025-07-09T16:39:23Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5885#issuecomment-3053315263)
