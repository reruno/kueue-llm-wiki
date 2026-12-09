---
kind: issue
number: 4878
title: "Release v0.11.3"
url: "https://github.com/kubernetes-sigs/kueue/issues/4878"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-07T09:19:22Z
updated: 2025-04-07T14:45:41Z
closed: 2025-04-07T14:45:41Z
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

# Issue #4878: Release v0.11.3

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
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/4879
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
- [ ] Submit a PR against [k8s.io](https://github.com/kubernetes/k8s.io) to
      [promote the container images and Helm Chart](https://github.com/kubernetes/k8s.io/tree/main/registry.k8s.io#image-promoter)
      to production: https://github.com/kubernetes/k8s.io/pull/7967
  - [x] Update `registry.k8s.io/images/k8s-staging-kueue/images.yaml`.
- [x] Wait for the PR to be merged and verify that the image `registry.k8s.io/kueue/kueue:$VERSION` is available.
- [x] Publish the draft release prepared at the [GitHub releases page](https://github.com/kubernetes-sigs/kueue/releases).
      Link: https://github.com/kubernetes-sigs/kueue/releases/tag/v0.11.3
- [x] Run the [openvex action](https://github.com/kubernetes-sigs/kueue/actions/workflows/openvex.yaml) to generate openvex data. The action will add the file to the release artifacts.
- [x] Run the [SBOM action](https://github.com/kubernetes-sigs/kueue/actions/workflows/sbom.yaml) to generate the SBOM and add it to the release.
- [x] Update the `main` branch :
  - [x] Update `RELEASE_VERSION` in `Makefile` and run `make prepare-release-branch`
  - [x] Release notes in the `CHANGELOG`
  - [x] `SECURITY-INSIGHTS.yaml` values by running `make update-security-insights GIT_TAG=$VERSION`
  - [x] Submit a pull request with the changes: https://github.com/kubernetes-sigs/kueue/pull/4891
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
Changes since `v0.11.2`:

## Urgent Upgrade Notes 

### (No, really, you MUST read this before you upgrade)

- Fix the bug which annotated the Topology CRD as v1beta1 (along with the v1alpha1 version). This resulted in errors when Kueue was installed via Helm, for example, to list the topologies.
  
  The LocalQueue type for the status.flavors[].topology is changed from Topology to TopologyInfo, so if you import Kueue as code in your controller, you may need to adjust the code. (#4873, @mbobrovskyi)
 
## Changes by Kind

### Bug or Regression

- Fix RBAC configuration for the Topology API to allow reading and editing by the service accounts using the Kueue Batch Admin role. (#4864, @KPostOffice)
```

## Timeline

- 2025-04-07T09:19:22Z · @mimowo assigned @mimowo
- 2025-04-07T09:19:22Z · @mimowo assigned @tenzen-y

### 2025-04-07T09:36:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4878#issuecomment-2782706204)

lgtm

### 2025-04-07T09:38:13Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4878#issuecomment-2782712271)

Releasing v0.11.3 in order to minimize the chance the users would upgrade to 0.11.x (x<=2), because there is an API problem for the Topology API. See discussion in https://github.com/kubernetes-sigs/kueue/pull/4866 for more details.

- 2025-04-07T09:43:29Z · @mimowo referenced in PR [#4879](https://github.com/kubernetes-sigs/kueue/pull/4879)

### 2025-04-07T10:12:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4878#issuecomment-2782807801)

LGTM for release note

- 2025-04-07T13:33:46Z · @mimowo referenced in kubernetes/k8s.io PR [#7967](https://github.com/kubernetes/k8s.io/pull/7967)
- 2025-04-07T13:52:33Z · @mimowo referenced in PR [#4891](https://github.com/kubernetes-sigs/kueue/pull/4891)

### 2025-04-07T14:02:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4878#issuecomment-2783455293)

```
> docker run -it registry.k8s.io/kueue/kueue:v0.11.3
{"level":"info","ts":"2025-04-07T14:01:57.989726133Z","logger":"setup","caller":"kueue/main.go:464","msg":"Successfully loaded configuration","config":"apiVersion: config.kueue.x-k8s.io/v1beta1\nclientConnection:\n  burst: 30\n  qps: 20\nhealth:\n  healthProbeBindAddress: :8081\nintegrations:\n  frameworks:\n  - batch/job\ninternalCertManagement:\n  enable: true\n  webhookSecretName: kueue-webhook-server-cert\n  webhookServiceName: kueue-webhook-service\nkind: Configuration\nleaderElection:\n  leaderElect: true\n  leaseDuration: 15s\n  renewDeadline: 10s\n  resourceLock: leases\n  resourceName: c1f6bfd2.kueue.x-k8s.io\n  resourceNamespace: \"\"\n  retryPeriod: 2s\nmanageJobsWithoutQueueName: false\nmanagedJobsNamespaceSelector:\n  matchExpressions:\n  - key: kubernetes.io/metadata.name\n    operator: NotIn\n    values:\n    - kube-system\n    - kueue-system\nmetrics:\n  bindAddress: :8443\nmultiKueue:\n  gcInterval: 1m0s\n  origin: multikueue\n  workerLostTimeout: 15m0s\nnamespace: kueue-system\nqueueVisibility:\n  clusterQueues:\n    maxCount: 10\n  updateIntervalSeconds: 5\nwebhook:\n  port: 9443\n"}
{"level":"info","ts":"2025-04-07T14:01:57.992240353Z","logger":"setup","caller":"kueue/main.go:146","msg":"Initializing","gitVersion":"v0.11.3","gitCommit":"7413e8d9366d11123d78898c427d84ef149e3c12"}
```
```
> helm template oci://registry.k8s.io/kueue/charts/kueue --version 0.11.3 | grep registry.k8s.io
Pulled: registry.k8s.io/kueue/charts/kueue:0.11.3
        image: "registry.k8s.io/kueue/kueue:v0.11.3"
```

- 2025-04-07T14:45:41Z · @mimowo closed this (completed)
