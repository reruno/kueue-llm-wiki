---
kind: issue
number: 955
title: "Release v0.4.0"
url: "https://github.com/kubernetes-sigs/kueue/issues/955"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-07-06T14:37:21Z
updated: 2023-07-07T15:15:10Z
closed: 2023-07-07T15:15:08Z
labels: []
milestone: null
assignees: ["alculquicondor", "denkensk", "ArangoGutierrez", "ahg-g"]
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez", "denkensk", "kerthcet", "tenzen-y"]
mentioned: ["kerthcet", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 8
---

# Issue #955: Release v0.4.0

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
- [x] For major or minor releases, update things like README, deployment templates, docs, configuration, test/e2e flags.
      Submit a PR against the release branch: #958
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
      to production: https://github.com/kubernetes/k8s.io/pull/5526
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [Github releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.4.0
- [x] For a major or minor release, merge the documentation from the `website-release-x.y` into `main`.
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`. Link: https://groups.google.com/a/kubernetes.io/g/wg-batch/c/B22sfn6_-mA
- [x] Update `README.md`, `CHANGELOG`, `site/content/en/installation`, `charts/kueue/Chart.yaml` (`appVersion`) and `chats/kueue/values.yaml` (`controllerManager.manager.image.tag`) in `main` branch: #960
- [x] For a major or minor release, create an unannotated _devel_ tag in the
      `main` branch, on the first commit that gets merged after the release
       branch has been created (presumably the README update commit above), and, push the tag:
      `DEVEL=v0.$(($MAJ+1)).0-devel; git tag $DEVEL main && git push $DEVEL`
      This ensures that the devel builds on the `main` branch will have a meaningful version number.

#### Changelog

```markdown
Changes since `v0.3.0`:

### API Change

- Report resource usage in LocalQueue. (#737, @tenzen-y)

### Feature

- Add client-go libraries. (#789, @tenzen-y)
- Add support for Kuberay's RayJobs. (#667, @trasc)
- Add support for dynamic reclaim in the JobSet integration. (#901, @trasc)
- Add support for partial workload admission (#771, @trasc)
- Add the support for dynamic resources reclaim. (#756, @trasc)
- Allow scheduler to admit more jobs when the head job have not reached the PodReady=true status. (#708, @KunWuLuan)
- Allow specifying the manager pod and container security context instead of hardcoded values (#878, @bh-tt)
- Feature gates for alpha/experimental features is introduced to Kueue Project. (#788, @kerthcet)
- Ignoring integrations if crd wasn't installed otherwise all integrations are enabled by default (#883, @stuton)
- Integrate JobSet into kueue (#762, @mcariatm)

### Bug or Regression

- Add permission to update frameworkjob status. (#797, @tenzen-y)
- Fix a bug that updates events for clusterQueues are created endlessly. (#907, @tenzen-y)
- Fix a bug where a child batch/job of an unmanaged parent (doesn't have queue name) was being suspended. (#835, @tenzen-y)
- Fix panic in cluster queue if resources and coveredResources do not have the same length. (#787, @kannon92)
- Fix: Enforce borrowed=0 if ClusterQueue doesn't belong to a cohort. (#759, @tenzen-y)
- Fix: Potential over-admission within cohort when borrowing. (#805, @trasc)
- Fixed preemption to prefer preempting workloads that were more recently admitted. (#843, @stuton)
- Fixed the suspend=true add to the job/mpijob by the default webhook has not taken effect. (#758, @fjding)

### Other (Cleanup or Flake)

- Add validation for child jobs without ownerReference. (#865, @tenzen-y)
```

## Timeline

- 2023-07-06T14:37:21Z · @alculquicondor assigned @alculquicondor
- 2023-07-06T14:37:22Z · @alculquicondor assigned @denkensk
- 2023-07-06T14:37:22Z · @alculquicondor assigned @ArangoGutierrez
- 2023-07-06T14:37:22Z · @alculquicondor assigned @ahg-g

### 2023-07-06T14:38:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/955#issuecomment-1623800231)

cc @tenzen-y @kerthcet

### 2023-07-06T14:40:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/955#issuecomment-1623803247)

LGTM

### 2023-07-06T15:18:09Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/955#issuecomment-1623865414)

Great! 🎉🎉🎉

### 2023-07-07T02:37:51Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/955#issuecomment-1624566362)

Looks good to me!

### 2023-07-07T02:43:48Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/955#issuecomment-1624570855)

LGTM 👍🏻

### 2023-07-07T13:37:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/955#issuecomment-1625428864)

added release notes

- 2023-07-07T13:45:58Z · @trasc referenced in PR [#957](https://github.com/kubernetes-sigs/kueue/pull/957)
- 2023-07-07T13:48:14Z · @trasc referenced in PR [#958](https://github.com/kubernetes-sigs/kueue/pull/958)
- 2023-07-07T14:30:26Z · @trasc referenced in kubernetes/k8s.io PR [#5526](https://github.com/kubernetes/k8s.io/pull/5526)
- 2023-07-07T14:39:40Z · @alculquicondor referenced in PR [#959](https://github.com/kubernetes-sigs/kueue/pull/959)
- 2023-07-07T14:58:52Z · @trasc referenced in PR [#960](https://github.com/kubernetes-sigs/kueue/pull/960)

### 2023-07-07T15:15:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/955#issuecomment-1625565325)

/close

- 2023-07-07T15:15:09Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/955#issuecomment-1625565451)
- 2023-07-07T15:15:09Z · @k8s-ci-robot closed this (completed)
