---
kind: issue
number: 1368
title: "Release v0.5.1"
url: "https://github.com/kubernetes-sigs/kueue/issues/1368"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-11-27T10:51:32Z
updated: 2023-11-29T15:40:19Z
closed: 2023-11-29T01:27:49Z
labels: []
milestone: null
assignees: ["alculquicondor", "tenzen-y"]
participants: ["alculquicondor", "tenzen-y"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #1368: Release v0.5.1

## Description

#### Release Checklist

- [x] [OWNERS](https://github.com/kubernetes-sigs/kueue/blob/main/OWNERS) must LGTM the release proposal.
  At least two for minor or major releases. At least one for a patch release.
- [x] Verify that the changelog in this issue and the CHANGELOG folder is up-to-date
  - [x] Use https://github.com/kubernetes/release/tree/master/cmd/release-notes to gather notes.
    Example: `release-notes --org kubernetes-sigs --repo kueue --branch release-0.3 --start-sha 4a0ebe7a3c5f2775cdf5fc7d60c23225660f8702 --end-sha a51cf138afe65677f5f5c97f8f8b1bc4887f73d2`
- [x] For major or minor releases (v$MAJ.$MIN.0), create a new release branch.
  - [x] an OWNER creates a vanilla release branch with
        `git branch release-$MAJ.$MIN main`
  - [x] An OWNER pushes the new release branch with
        `git push release-$MAJ.$MIN`
- [x] Update `README.md`, `CHANGELOG`, `charts/kueue/Chart.yaml` (`appVersion`) and `charts/kueue/values.yaml` (`controllerManager.manager.image.tag`) in the release branch: #1374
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
      to production: https://github.com/kubernetes/k8s.io/pull/6131
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [Github releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.5.1
- [x] For major or minor releases, merge the `main` branch into the `website` branch to publish the updated documentation.
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`. Link: https://groups.google.com/a/kubernetes.io/g/wg-batch/c/1hholD9XBa0
- [x] Update `README.md`, `CHANGELOG`, `site/config.toml`, `charts/kueue/Chart.yaml` (`appVersion`) and `charts/kueue/values.yaml` (`controllerManager.manager.image.tag`) in `main` branch: https://github.com/kubernetes-sigs/kueue/pull/1375
- [x] For a major or minor release, prepare the repo for the next version:
  - [x] create an unannotated _devel_ tag in the
        `main` branch, on the first commit that gets merged after the release
         branch has been created (presumably the README update commit above), and, push the tag:
        `DEVEL=v0.$(($MAJ+1)).0-devel; git tag $DEVEL main && git push $DEVEL`
        This ensures that the devel builds on the `main` branch will have a meaningful version number.
  - [x] Create a milestone for the next minor release and update prow to set it automatically for new PRs:
        

#### Changelog

```markdown
Changes since `v0.5.0`:

### Bug or Regression

- Fix client-go libraries bug that can not operate clusterScoped resources like ClusterQueue and ResourceFlavor. (#1294, @tenzen-y)
- Fixed fungiblity policy `whenCanPreempt: Preempt`. The admission should happen in the flavor for which preemptions were issued. (#1332, @alculquicondor)
- Fix a bug that plain pods managed by kueue will remain a terminating condition forever. (#1342, @tenzen-y)
- Fix fungibility policy `Preempt` where it was not able to utilize the next flavor if preemption was not possible. (#1366, @alculquicondor, @KunWuLuan)
```

## Timeline

- 2023-11-27T10:51:32Z · @tenzen-y assigned @alculquicondor
- 2023-11-27T10:51:33Z · @tenzen-y assigned @tenzen-y

### 2023-11-27T10:51:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1368#issuecomment-1827596540)

cc: @alculquicondor

### 2023-11-27T11:01:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1368#issuecomment-1827611522)

We need to wait to cut a patch release until https://github.com/kubernetes-sigs/kueue/pull/1366 is merged.

### 2023-11-28T15:23:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1368#issuecomment-1830066793)

/assign

- 2023-11-28T18:12:57Z · @alculquicondor referenced in PR [#1374](https://github.com/kubernetes-sigs/kueue/pull/1374)
- 2023-11-28T19:28:56Z · @alculquicondor referenced in kubernetes/k8s.io PR [#6131](https://github.com/kubernetes/k8s.io/pull/6131)
- 2023-11-28T20:08:36Z · @alculquicondor referenced in PR [#1375](https://github.com/kubernetes-sigs/kueue/pull/1375)

### 2023-11-29T01:27:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1368#issuecomment-1831046712)

Thanks @alculquicondor!
/close

- 2023-11-29T01:27:49Z · @k8s-ci-robot closed this (completed)
- 2023-11-29T01:27:50Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1368#issuecomment-1831046776)

### 2023-11-29T15:40:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1368#issuecomment-1832157657)

/close
