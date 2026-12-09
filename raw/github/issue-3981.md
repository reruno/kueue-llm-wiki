---
kind: issue
number: 3981
title: "Release v0.9.3"
url: "https://github.com/kubernetes-sigs/kueue/issues/3981"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-01-16T08:46:52Z
updated: 2025-01-20T13:20:28Z
closed: 2025-01-20T13:20:25Z
labels: []
milestone: null
assignees: ["mimowo", "tenzen-y"]
participants: ["mimowo", "tenzen-y"]
mentioned: ["dgrove-oss", "kannon92", "mwysokin", "tenzen-y", "varshaprasad96"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #3981: Release v0.9.3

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
        `git push release-$MAJ.$MIN`
- [x] Update the release branch:
  - [x] Update `RELEASE_BRANCH` and `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Update the `CHANGELOG`
  - [x] Submit a pull request with the changes: #4010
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
      via UI or `gh release --repo kubernetes-sigs/kueue upload <tag> artifacts/*`.
- [x] Submit a PR against [k8s.io](https://github.com/kubernetes/k8s.io),
      updating `registry.k8s.io/images/k8s-staging-kueue/images.yaml` to
      [promote the container images](https://github.com/kubernetes/k8s.io/tree/main/registry.k8s.io#image-promoter)
      to production: https://github.com/kubernetes/k8s.io/pull/7697
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [GitHub releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.9.3
- [x] Run the [openvex action](https://github.com/kubernetes-sigs/kueue/actions/workflows/openvex.yaml) to generate openvex data. The action will add the file to the release artifacts.
- [x] Update the `main` branch :
  - [x] Update `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Release notes in the `CHANGELOG`
  - [x] `SECURITY-INSIGHTS.yaml` values by running `make update-security-insights GIT_TAG=$VERSION`
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/4020
  - [x] Cherry-pick the pull request onto the `website` branch: https://github.com/kubernetes-sigs/kueue/pull/4022
- [x] Run the [SBOM action](https://github.com/kubernetes-sigs/kueue/actions/workflows/sbom.yaml) to generate the SBOM and add it to the release.
- [ ] For major or minor releases, merge the `main` branch into the `website` branch to publish the updated documentation.
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`.
    - [x] sig-scheduling@kubernetes.io: https://groups.google.com/u/1/g/kubernetes-sig-scheduling/c/d4Y3o5aRySE
    - [x] wg-batch@kubernetes.io: https://groups.google.com/u/1/a/kubernetes.io/g/wg-batch/c/3Z0kgW6ZVL0
- [ ] For a major or minor release, prepare the repo for the next version:
  - [ ] Create an unannotated _devel_ tag in the
        `main` branch, on the first commit that gets merged after the release
         branch has been created (presumably the README update commit above), and, push the tag:
        `DEVEL=v0.$(($MAJ+1)).0-devel; git tag $DEVEL main && git push $DEVEL`
        This ensures that the devel builds on the `main` branch will have a meaningful version number.
  - [ ] Create a milestone for the next minor release and update prow to set it automatically for new PRs:
        
  - [ ] Create the presubmits and the periodic jobs for the next patch release:
        
        

#### Changelog

```markdown
Changes since `v0.9.2`:

## Changes by Kind

### Bug or Regression

- Disable the unnecessary Validating Admission Policy for the visibility server, and drop the associated RBAC permissions to make the server minimal. This also prevents periodic error logging on clusters above Kubernetes 1.29+. (#3977, @varshaprasad96)
- Fix building TAS assignments for workloads with multiple PodSets (eg. JobSet or kubeflow Jobs). The assignment was computed independently for the PodSets which could result in conflicts rendering the pods unschedulable by the kube-scheduler. (#3972, @kerthcet)
- Fix the bug that prevented scaling StatefulSets which aren't managed by Kueue when the "statefulset" integration is enabled. (#3999, @mbobrovskyi)
```

## Timeline

- 2025-01-16T08:46:52Z · @mimowo assigned @mimowo
- 2025-01-16T08:46:52Z · @mimowo assigned @tenzen-y

### 2025-01-16T08:47:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3981#issuecomment-2594902999)

We aim for the release tomorrow along with 0.10.1

### 2025-01-16T08:49:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3981#issuecomment-2594907774)

If possible, I would like to include the cherry-pick for https://github.com/kubernetes-sigs/kueue/pull/3908.

cc @tenzen-y @varshaprasad96 @dgrove-oss @kannon92 @mwysokin

### 2025-01-16T09:47:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3981#issuecomment-2595041656)

LGTM

- 2025-01-20T10:03:50Z · @mimowo changed the title from "Release v0.9.2"
- 2025-01-20T10:10:31Z · @tenzen-y referenced in PR [#4010](https://github.com/kubernetes-sigs/kueue/pull/4010)
- 2025-01-20T10:49:16Z · @tenzen-y referenced in kubernetes/k8s.io PR [#7697](https://github.com/kubernetes/k8s.io/pull/7697)

### 2025-01-20T11:04:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3981#issuecomment-2602118778)

The released image works well.

```shell
$ docker run --rm -it registry.k8s.io/kueue/kueue:v0.9.3
{"level":"info","ts":"2025-01-20T11:04:14.095931465Z","logger":"setup","caller":"kueue/main.go:122","msg":"Initializing","gitVersion":"v0.9.3","gitCommit":"269534b66ad20657c852ee4756721586653b59cc"}
```

- 2025-01-20T11:53:59Z · @tenzen-y referenced in PR [#4020](https://github.com/kubernetes-sigs/kueue/pull/4020)

### 2025-01-20T13:20:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3981#issuecomment-2602412792)

All done.
/close

- 2025-01-20T13:20:26Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3981#issuecomment-2602412977)
- 2025-01-20T13:20:26Z · @k8s-ci-robot closed this (completed)
