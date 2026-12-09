---
kind: issue
number: 4996
title: "Release v0.11.4"
url: "https://github.com/kubernetes-sigs/kueue/issues/4996"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-16T08:31:54Z
updated: 2025-04-24T21:09:06Z
closed: 2025-04-24T21:09:04Z
labels: []
milestone: null
assignees: ["mimowo", "tenzen-y"]
participants: ["mimowo", "tenzen-y"]
mentioned: ["dgrove-oss", "kannon92", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #4996: Release v0.11.4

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
  - [x] Submit a pull request with the changes:
      - [x] https://github.com/kubernetes-sigs/kueue/pull/5090
      - [x] https://github.com/kubernetes-sigs/kueue/pull/5094
      - [x] https://github.com/kubernetes-sigs/kueue/pull/5095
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
      to production: https://github.com/kubernetes/k8s.io/pull/8034
  - [x] Update `registry.k8s.io/images/k8s-staging-kueue/images.yaml`.
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [GitHub releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.11.4
- [x] Run the [openvex action](https://github.com/kubernetes-sigs/kueue/actions/workflows/openvex.yaml) to generate openvex data. The action will add the file to the release artifacts.
- [x] Run the [SBOM action](https://github.com/kubernetes-sigs/kueue/actions/workflows/sbom.yaml) to generate the SBOM and add it to the release.
- [x] Update the `main` branch :
  - [x] Update `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Release notes in the `CHANGELOG`
  - [x] `SECURITY-INSIGHTS.yaml` values by running `make update-security-insights GIT_TAG=$VERSION`
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/5112
  - [x] Cherry-pick the pull request onto the `website` branch
- [x] For major or minor releases, merge the `main` branch into the `website` branch to publish the updated documentation.
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`.   https://groups.google.com/a/kubernetes.io/g/wg-batch/c/ED_MzPin1Mw/m/ShupNEszDwAJ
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
Changes since `v0.11.3`:

## Changes by Kind

### Bug or Regression

- TAS: Add support for Node Selectors. (#4989, @mwysokin)
- Allow one to disable cohorts via a HiearachialCohort feature gate (#4913, @sohankunkerkar)
- Fix LocalQueue's status message to reference LocalQueue, rather than ClusterQueue, when its status is Ready (#4956, @PBundyra)
- Fix a bug which caused Kueue's Scheduler to build invalid SSA patch in some scenarios when  using
  admission checks. This patch would be rejected with the following error message: 
  Workload.kueue.x-k8s.io "job-xxxxxx" is invalid: [admissionChecks[0].lastTransitionTime: Required value (#5086, @alexeldeib)
- Fix bug where Cohorts with FairWeight set to 0 could have workloads running within Nominal Quota preempted (#4980, @gabesaba)
- Fix bug where update to Cohort.FairSharing didn't trigger a reconcile. This bug resulted in the new weight not being used until the Cohort was modified in another way. (#4965, @gabesaba)
- Fix bug which prevented using LeaderWorkerSet with manageJobsWithoutQueueName enabled. In particular, Kueue would create redundant workloads for each Pod, resulting in worker Pods suspended, while the leader Pods could bypass quota checks. (#4936, @mbobrovskyi)
- Helm: Fix the default configuration for the metrics service. (#4905, @kannon92)
- Fix the support for pod groups in MutliKueue. (#4909, @mszadkow)
- Fixed a bug that caused Kueue to create redundant workloads for each Job when manageJobsWithoutQueueName was enabled, JobSet integration was disabled, and AppWrapper was used for JobSet. (#4924, @mbobrovskyi)
- Fixed a bug that prevented Kueue from retaining the LeaderWorkerSet workload in deactivation status.
  Fixed a bug that prevented Kueue from automatically deleting the workload when the LeaderWorkerSet was deleted. (#5015, @mbobrovskyi)
- Fixed bug that allow to create Topology without levels. (#5016, @mbobrovskyi)
- Helm: fix ServiceMonitor selecting the wrong service. This previously led to missing Kueue metrics, even with `enablePrometheus` set to `true`. (#5082, @j-vizcaino)
- TAS: Fix bug where scheduling panics when the workload using TopologyAwareScheduling has container request value specified as zero. (#4973, @qti-haeyoon)
```

## Timeline

- 2025-04-16T08:31:55Z · @mimowo assigned @mimowo
- 2025-04-16T08:31:55Z · @mimowo assigned @tenzen-y

### 2025-04-16T08:36:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4996#issuecomment-2808825280)

+1

### 2025-04-16T11:32:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4996#issuecomment-2809294570)

cc @mwysokin @mwielgus  @dgrove-oss @kannon92
We are aiming with @tenzen-y for the release on April 23.

- 2025-04-16T12:26:27Z · @mimowo referenced in kubernetes/release PR [#3971](https://github.com/kubernetes/release/pull/3971)
- 2025-04-24T15:01:00Z · @tenzen-y referenced in PR [#5090](https://github.com/kubernetes-sigs/kueue/pull/5090)
- 2025-04-24T15:45:55Z · @tenzen-y referenced in PR [#5094](https://github.com/kubernetes-sigs/kueue/pull/5094)
- 2025-04-24T16:36:41Z · @tenzen-y referenced in kubernetes/k8s.io PR [#8034](https://github.com/kubernetes/k8s.io/pull/8034)
- 2025-04-24T16:50:33Z · @mimowo referenced in PR [#5097](https://github.com/kubernetes-sigs/kueue/pull/5097)
- 2025-04-24T18:22:22Z · @tenzen-y referenced in PR [#5105](https://github.com/kubernetes-sigs/kueue/pull/5105)

### 2025-04-24T20:00:51Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4996#issuecomment-2828725074)

```shell
$ docker run -it registry.k8s.io/kueue/kueue:v0.11.4
Unable to find image 'registry.k8s.io/kueue/kueue:v0.11.4' locally
v0.11.4: Pulling from kueue/kueue
Digest: sha256:d9e487ade75db13f367e1a071bef4ff5fa608c7ea696e8f60836af8af22b89a9
Status: Downloaded newer image for registry.k8s.io/kueue/kueue:v0.11.4

...

{"level":"info","ts":"2025-04-24T19:59:17.979025755Z","logger":"setup","caller":"kueue/main.go:146","msg":"Initializing","gitVersion":"v0.11.4","gitCommit":"74a9dfc91cc1caf7a0ddb283e2972cd49de32e02"}
```

```shell
$ helm template oci://registry.k8s.io/kueue/charts/kueue --version 0.11.4 | grep registry.k8s.io
Pulled: registry.k8s.io/kueue/charts/kueue:0.11.4
Digest: sha256:0c58ed6e88716c90da94dce0351694b8788552421c63f0c30739ed5bc8bb659c
        image: "registry.k8s.io/kueue/kueue:v0.11.4"
```

### 2025-04-24T21:09:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4996#issuecomment-2828864983)

Completed, thank you for all!
/close

- 2025-04-24T21:09:04Z · @k8s-ci-robot closed this (completed)
- 2025-04-24T21:09:05Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4996#issuecomment-2828865188)
