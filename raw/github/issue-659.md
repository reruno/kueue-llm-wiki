---
kind: issue
number: 659
title: "Release v0.3.0"
url: "https://github.com/kubernetes-sigs/kueue/issues/659"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-03-23T19:37:02Z
updated: 2023-04-06T21:35:05Z
closed: 2023-04-06T21:35:04Z
labels: []
milestone: null
assignees: ["alculquicondor", "denkensk", "ArangoGutierrez", "ahg-g"]
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez", "denkensk"]
mentioned: ["arangogutierrez", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 10
comments: 8
---

# Issue #659: Release v0.3.0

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
      Submit a PR against the release branch: #683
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
      to production: https://github.com/kubernetes/k8s.io/pull/5103
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [Github releases page](https://github.com/kubernetes-sigs/kueue/releases).
- [x] Add a link to the tagged release in this issue: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.3.0
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`
- [x] Add a link to the release announcement in this issue: https://groups.google.com/a/kubernetes.io/g/wg-batch/c/Ui7G1ahg9W8
- [x] For a major or minor release, update `README.md` and `docs/setup/install.md`
      in `main` branch: https://github.com/kubernetes-sigs/kueue/pull/685
- [x] For a major or minor release, create an unannotated _devel_ tag in the
      `main` branch, on the first commit that gets merged after the release
       branch has been created (presumably the README update commit above), and, push the tag:
      `DEVEL=v0.$(($MAJ+1)).0-devel; git tag $DEVEL main && git push $DEVEL`
      This ensures that the devel builds on the `main` branch will have a meaningful version number.
- [x] Close this issue

#### Changelog

https://github.com/kubernetes-sigs/kueue/blob/main/CHANGELOG/CHANGELOG-0.3.md#v030

## Timeline

- 2023-03-23T19:37:03Z · @alculquicondor assigned @alculquicondor
- 2023-03-23T19:37:03Z · @alculquicondor assigned @denkensk
- 2023-03-23T19:37:03Z · @alculquicondor assigned @ArangoGutierrez
- 2023-03-23T19:37:04Z · @alculquicondor assigned @ahg-g

### 2023-03-23T19:37:32Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/659#issuecomment-1481786366)

only awaiting on #654

- 2023-03-30T12:22:28Z · @alculquicondor referenced in GoogleCloudPlatform/kubernetes-engine-samples PR [#536](https://github.com/GoogleCloudPlatform/kubernetes-engine-samples/pull/536)
- 2023-04-03T20:13:26Z · @rbarberop referenced in GoogleCloudPlatform/kubernetes-engine-samples PR [#534](https://github.com/GoogleCloudPlatform/kubernetes-engine-samples/pull/534)
- 2023-04-05T15:35:30Z · @ArangoGutierrez referenced in PR [#675](https://github.com/kubernetes-sigs/kueue/pull/675)

### 2023-04-06T13:54:57Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/659#issuecomment-1499102930)

LGTM

### 2023-04-06T18:18:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/659#issuecomment-1499448087)

Now awaiting for #681, but otherwise ready to roll!

### 2023-04-06T18:22:25Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/659#issuecomment-1499452951)

Wonderful! A very exciting milestone :)

### 2023-04-06T18:30:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/659#issuecomment-1499461281)

cc @kerthcet @ArangoGutierrez

- 2023-04-06T19:50:51Z · @alculquicondor referenced in PR [#683](https://github.com/kubernetes-sigs/kueue/pull/683)

### 2023-04-06T20:20:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/659#issuecomment-1499574128)

Image is building in the bot

- 2023-04-06T21:18:37Z · @alculquicondor referenced in PR [#685](https://github.com/kubernetes-sigs/kueue/pull/685)

### 2023-04-06T21:35:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/659#issuecomment-1499655803)

https://github.com/kubernetes-sigs/kueue/releases/tag/v0.3.0 :partying_face: 

/close

- 2023-04-06T21:35:04Z · @k8s-ci-robot closed this (completed)
- 2023-04-06T21:35:05Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/659#issuecomment-1499655880)
