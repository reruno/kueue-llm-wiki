---
kind: issue
number: 1539
title: "Release v0.5.2"
url: "https://github.com/kubernetes-sigs/kueue/issues/1539"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-01-02T19:51:13Z
updated: 2024-01-18T22:50:53Z
closed: 2024-01-18T22:50:51Z
labels: []
milestone: null
assignees: ["alculquicondor", "ahg-g", "tenzen-y"]
participants: ["ahg-g", "alculquicondor", "tenzen-y"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #1539: Release v0.5.2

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
- [x] Update `README.md`, `CHANGELOG`, `charts/kueue/Chart.yaml` (`appVersion`) and `charts/kueue/values.yaml` (`controllerManager.manager.image.tag`) in the release branch: #1610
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
      updating `registry.k8s.io/images/k8s-staging-kueue/images.yaml` to
      [promote the container images](https://github.com/kubernetes/k8s.io/tree/main/k8s.gcr.io#image-promoter)
      to production: https://github.com/kubernetes/k8s.io/pull/6292
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [Github releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: 
- [x] Run the [openvex action](https://github.com/kubernetes-sigs/kueue/actions/workflows/openvex.yaml) to generate openvex data. The action will add the file to the release artifacts.
- [x] For major or minor releases, merge the `main` branch into the `website` branch to publish the updated documentation.
- [x] Send an announcement email to `sig-scheduling@kubernetes.io` and `wg-batch@kubernetes.io` with the subject `[ANNOUNCE] kueue $VERSION is released`.   
- [x] Update the below files with respective values in `main` branch : 
  - Latest version in `README.md`
  - Release notes in the `CHANGELOG`
  - `version` in `site/config.toml`
  - `appVersion` in `charts/kueue/Chart.yaml` 
  - `last-updated`, `last-reviewed`, `commit-hash`, `project-release`, and `distribution-points` in `SECURITY-INSIGHTS.yaml`
- [x] For a major or minor release, prepare the repo for the next version:
  - [x] create an unannotated _devel_ tag in the
        `main` branch, on the first commit that gets merged after the release
         branch has been created (presumably the README update commit above), and, push the tag:
        `DEVEL=v0.$(($MAJ+1)).0-devel; git tag $DEVEL main && git push $DEVEL`
        This ensures that the devel builds on the `main` branch will have a meaningful version number.
  - [x] Create a milestone for the next minor release and update prow to set it automatically for new PRs:
        

#### Changelog

```markdown
Changes since `v0.5.1`:

### Bug or Regression

- Add Missing RBAC on integration finalizers sub-resources (#1486, @astefanutti)
- Added event for QuotaReserved and fixed event for Admitted to trigger when admission checks complete (#1436, @trasc)
- Avoid recreating a Workload for a finished Job and finalize a job when the workload is declared finished. (#1572, @alculquicondor)
- Fix a bug in the pod integration where a Workload can be left with a finalizer when a pod is not found. (#1524, @achernevskii)
- Remove finalizer from Workloads that are orphaned (have no owners). (#1523, @achernevskii, @woehrl01, @trasc)
- Add Mutating WebhookConfigurations for the AdmissionCheck, RayJob, and JobSet to helm charts (#1570, @B1F030)
- Add Validating/Mutating WebhookConfigurations for the KubeflowJobs like PyTorchJob (#1462, @tenzen-y)
- Add events for transitions of the provisioning AdmissionCheck (#1394, @stuton)
- Support for retry of provisioning request. (#1595, @mimowo)
- Webhooks are served in non-leading replicas (#1511, @astefanutti)
```

## Timeline

- 2024-01-02T19:51:13Z · @tenzen-y assigned @alculquicondor
- 2024-01-02T19:51:14Z · @tenzen-y assigned @ahg-g
- 2024-01-02T19:51:14Z · @tenzen-y assigned @tenzen-y

### 2024-01-02T19:51:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1539#issuecomment-1874475769)

cc @alculquicondor

### 2024-01-04T09:11:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1539#issuecomment-1876750382)

We're waiting for https://github.com/kubernetes-sigs/kueue/pull/1523.

### 2024-01-11T13:34:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1539#issuecomment-1887175852)

Also, we're waiting for #1567.

### 2024-01-15T16:31:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1539#issuecomment-1892480695)

All waiting PRs were done.

### 2024-01-15T18:58:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1539#issuecomment-1892650674)

I want to add #1585

### 2024-01-16T04:59:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1539#issuecomment-1893072829)

> I want to add #1585

It makes sense.

### 2024-01-18T18:42:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1539#issuecomment-1899020998)

All required PRs are completed.

### 2024-01-18T19:16:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1539#issuecomment-1899065562)

I updated the release-note.

### 2024-01-18T19:25:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1539#issuecomment-1899077358)

Release notes LGTM

- 2024-01-18T20:25:43Z · @tenzen-y referenced in kubernetes/k8s.io PR [#6292](https://github.com/kubernetes/k8s.io/pull/6292)
- 2024-01-18T20:54:43Z · @tenzen-y referenced in PR [#1613](https://github.com/kubernetes-sigs/kueue/pull/1613)

### 2024-01-18T22:50:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1539#issuecomment-1899344662)

/close

- 2024-01-18T22:50:52Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1539#issuecomment-1899344725)
- 2024-01-18T22:50:52Z · @k8s-ci-robot closed this (completed)
