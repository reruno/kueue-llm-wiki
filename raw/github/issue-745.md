---
kind: issue
number: 745
title: "Add helm-chart-releaser workflow"
url: "https://github.com/kubernetes-sigs/kueue/issues/745"
state: closed
state_reason: completed
author: "Gekko0114"
author_association: MEMBER
created: 2023-05-04T23:47:55Z
updated: 2023-07-07T13:27:06Z
closed: 2023-07-07T13:27:06Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "Borrelhapje", "Gekko0114", "rptaylor", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [956]
reactions: 0
comments: 14
---

# Issue #745: Add helm-chart-releaser workflow

## Description

**What would you like to be added**:
A Helm-chart-releaser workflow
**Why is this needed**:
We want to automatically create a Helm chart when releasing a new version of Kueue.

**Completion requirements**:
Add helm-chart-releaser and verify it works correctly.
This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

Related to https://github.com/kubernetes-sigs/kueue/pull/664, https://github.com/kubernetes-sigs/kueue/pull/744

## Timeline

- 2023-05-04T23:47:55Z · @Gekko0114 labels: added `kind/feature`

### 2023-05-04T23:53:33Z · @Gekko0114 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1535537426)

When I have free time, I will work on it.
However, if anyone else is interested in this issue, they are welcome to take it on.

### 2023-05-05T12:16:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1536173390)

Do we need this? Can't we include the artifacts in the same release as the yamls? Like this 
![image](https://user-images.githubusercontent.com/1299064/236455312-f03b872d-8067-446e-913e-2e43883cdb1f.png)

### 2023-05-06T05:27:17Z · @Gekko0114 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1537055818)

I see. I agree with you.
Since artifacts already include helm charts, we don't need to do additional tasks for this.
Maybe we need to update helm chart's README.md file.

### 2023-06-21T21:37:39Z · @rptaylor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1601717302)

How could publishing the helm chart as an asset file in the github release would work?
In order to install from a traditional (https) Helm repo there has to also be an index.yaml file, and the repo should include all the releases in one place. Actually you can do this with github-pages by just copying the chart directory into place, running `helm package  chartdir/` to create the tarballs and update index.yaml, and then push.

For publishing charts in the OCI format I think there still has to be an index.yaml file, and in any case the URL must be of the form `oci://registry/namespace/chart-name`

### 2023-06-22T12:10:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1602527201)

We have a site in https://kueue.sigs.k8s.io

Are you saying that we could publish the index in `https://kueue.sigs.k8s.io/index.yaml`?

### 2023-06-22T19:10:37Z · @rptaylor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1603183595)

> Are you saying that we could publish the index in `https://kueue.sigs.k8s.io/index.yaml`?

The index and the tarballs, sure. Probably it should be more like https://kueue.sigs.k8s.io/helm/repo/index.yaml  or something like that but yeah.  My very simple and basic way of publishing a repo that hardly anyone uses with github pages is:

https://rptaylor.github.io/kapel/

https://github.com/rptaylor/kapel/tree/gh-pages

You might want something that can automatically publish charts via git actions or something but I don't know about that github stuff, I mostly use gitlab.

### 2023-06-22T19:26:06Z · @rptaylor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1603200383)

Probably https://github.com/marketplace/actions/helm-chart-releaser  would be useful?
Or with the new OCI format of Helm charts you can store them in a OCI registry , like container images.

### 2023-06-22T20:25:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1603270058)

We don't use github pages, so they wouldn't work for us.

But we can probably copy the files into the /site assets somehow.

### 2023-06-22T20:29:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1603274178)

we could also use our registry `registry.k8s.io/kueue/`, maybe using cloudbuild https://github.com/kubernetes-sigs/kueue/blob/main/cloudbuild.yaml

In any case, I'm happy to review a PR along these lines.

- 2023-07-04T15:34:59Z · @alculquicondor referenced in issue [#946](https://github.com/kubernetes-sigs/kueue/issues/946)

### 2023-07-04T17:34:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1620569854)

I think we should go the path of OCI and publish in registry.k8s.io. I'm asking sig-release on Slack whether there is a documented process for this. But I suspect we might be able to follow the general process for images https://github.com/kubernetes/k8s.io/tree/main/registry.k8s.io

### 2023-07-05T07:02:41Z · @Borrelhapje commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1621151097)

I've noted that the release of a helm chart usually happens more often than a new release of the actual application, especially when the chart is quite new. Helm supports this using the Chart.Version (for the chart itself) and Chart.AppVersion (often used as a default image tag).

You could consider a workflow that allows releasing the chart by itself, without releasing a new version of the Kueue image.

### 2023-07-05T10:14:52Z · @Gekko0114 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1621460447)

I am not familiar with helm chart's normal release process, 
so it would be great if you create good release process 😀

### 2023-07-07T09:08:35Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1625102718)

/assign

- 2023-07-07T09:08:36Z · @k8s-ci-robot assigned @trasc
- 2023-07-07T09:11:50Z · @trasc referenced in PR [#956](https://github.com/kubernetes-sigs/kueue/pull/956)

### 2023-07-07T09:16:13Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/745#issuecomment-1625112688)

#956 adds the generation of the helm package along with the rest of the artifacts.
For now this should be sufficient since helm should be able to  install a chart (.tgz) by it's absolute path or URL.

Ye can look into adding a repo (index.yaml) in the website that points to the release artifact url, but we need to host the chart there first.

- 2023-07-07T13:27:07Z · @k8s-ci-robot closed this (completed)
