---
kind: issue
number: 7187
title: "Release v0.13.6"
url: "https://github.com/kubernetes-sigs/kueue/issues/7187"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-07T09:36:59Z
updated: 2025-10-08T12:43:36Z
closed: 2025-10-08T12:43:35Z
labels: []
milestone: null
assignees: ["mimowo", "tenzen-y"]
participants: ["gabesaba", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #7187: Release v0.13.6

## Description

#### Release Checklist

- [x] [OWNERS](https://github.com/kubernetes-sigs/kueue/blob/main/OWNERS) must LGTM the release proposal.
  At least two for minor or major releases. At least one for a patch release.
- [x] Verify that the changelog in this issue and the CHANGELOG folder is up-to-date
  - [x] Use https://github.com/kubernetes/release/tree/master/cmd/release-notes to gather notes.
    Example: `release-notes --org kubernetes-sigs --repo kueue --branch release-0.3 --start-sha 4a0ebe7a3c5f2775cdf5fc7d60c23225660f8702 --end-sha a51cf138afe65677f5f5c97f8f8b1bc4887f73d2 --dependencies=false --required-author=""`
- [x] For major or minor releases (v$MAJ.$MIN.0), create a new release branch.
  - [x] An OWNER creates a vanilla release branch with
        `git branch release-$MAJ.$MIN main`
  - [x] An OWNER pushes the new release branch with
        `git push upstream release-$MAJ.$MIN`
- [x] Update the release branch:
  - [x] Update `RELEASE_BRANCH` and `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Update the `CHANGELOG`
  - [x] Submit a pull request with the changes: #7206 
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
      to production: 
  - [x] Update `registry.k8s.io/images/k8s-staging-kueue/images.yaml`.
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [GitHub releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: 
- [x] Run the [openvex action](https://github.com/kubernetes-sigs/kueue/actions/workflows/openvex.yaml) to generate openvex data. The action will add the file to the release artifacts.
- [x] Run the [SBOM action](https://github.com/kubernetes-sigs/kueue/actions/workflows/sbom.yaml) to generate the SBOM and add it to the release.
- [x] Update the `main` branch :
  - [ ] Update `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Release notes in the `CHANGELOG`
  - [ ] `SECURITY-INSIGHTS.yaml` values by running `make update-security-insights GIT_TAG=$VERSION`
  - [x] Submit a pull request with the changes: [update CHANGELOG with 0.13.6 #7208](https://github.com/kubernetes-sigs/kueue/pull/7208)
  - [ ] Cherry-pick the pull request onto the `website` branch
- [ ] For major or minor releases, merge the `main` branch into the `website` branch to publish the updated documentation.
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`.   https://groups.google.com/a/kubernetes.io/g/wg-batch/c/ma0qKPtWjyU/m/OB39_v5gBQAJ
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
Changes since `v0.13.5`:

## Changes by Kind

### Bug or Regression

- Fix invalid annotations path being reported in `JobSet` topology validations. (#7190, @kshalot)
- Fix malformed annotations paths being reported for `RayJob` and `RayCluster` head group specs. (#7184, @kshalot)
- With BestEffortFIFO enabled, we will keep attempting to schedule a workload as long as
  it is waiting for preemption targets to complete. This fixes a bugs where an inadmissible
  workload went back to head of queue, in front of the preempting workload, allowing
  preempted workloads to reschedule (#7202, @gabesaba)

```

## Timeline

- 2025-10-07T09:36:59Z · @mimowo assigned @mimowo
- 2025-10-07T09:36:59Z · @mimowo assigned @tenzen-y

### 2025-10-07T12:14:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7187#issuecomment-3376621347)

+1

- 2025-10-08T09:34:47Z · @gabesaba referenced in PR [#7206](https://github.com/kubernetes-sigs/kueue/pull/7206)
- 2025-10-08T11:04:57Z · @gabesaba referenced in kubernetes/k8s.io PR [#8615](https://github.com/kubernetes/k8s.io/pull/8615)

### 2025-10-08T11:26:41Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7187#issuecomment-3381077671)

Confirmed that I was able to pull promoted images

```
helm template oci://registry.k8s.io/kueue/charts/kueue --set enableKueueViz=true --version 0.13.6
Pulled: registry.k8s.io/kueue/charts/kueue:0.13.6
Digest: sha256:e761568dcd5518144b9886b98ad857c3fc40f5638434c0419e8222224cf1261d
          image: 'registry.k8s.io/kueue/kueueviz-backend:v0.13.6'
          image: 'registry.k8s.io/kueue/kueueviz-frontend:v0.13.6'
        image: "registry.k8s.io/kueue/kueue:v0.13.6"

docker run --pull=always -it registry.k8s.io/kueue/kueue:v0.13.6
v0.13.6: Pulling from kueue/kueue
Digest: sha256:850dc38fb4b42a0c8ad3f144c3bec7148a75ffcb0f5319a0ead0ec5a0ff93f41
Status: Image is up to date for registry.k8s.io/kueue/kueue:v0.13.6

docker run --pull=always -it registry.k8s.io/kueue/kueueviz-backend:v0.13.6
v0.13.6: Pulling from kueue/kueueviz-backend
Digest: sha256:57a16ba4183b6176d9e78eedc676dd88616017d0c1dc56b91dcfc9df64f3ec1a
Status: Image is up to date for registry.k8s.io/kueue/kueueviz-backend:v0.13.6

docker run --pull=always -it registry.k8s.io/kueue/kueueviz-frontend:v0.13.6
v0.13.6: Pulling from kueue/kueueviz-frontend
Digest: sha256:250cb5b150af61e6e900223bcd583f1edda0611615015a4b642516f189bb3118
```

- 2025-10-08T11:40:23Z · @gabesaba referenced in PR [#7208](https://github.com/kubernetes-sigs/kueue/pull/7208)

### 2025-10-08T12:43:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7187#issuecomment-3381339005)

DONE
/close

- 2025-10-08T12:43:35Z · @k8s-ci-robot closed this (completed)
- 2025-10-08T12:43:36Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7187#issuecomment-3381339286)
