---
kind: issue
number: 1064
title: "[website] Deduplicate code samples"
url: "https://github.com/kubernetes-sigs/kueue/issues/1064"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-08-16T19:49:56Z
updated: 2023-09-19T13:47:09Z
closed: 2023-09-19T13:47:09Z
labels: ["good first issue", "kind/cleanup"]
milestone: null
assignees: ["EchoGroot"]
participants: ["alculquicondor", "EchoGroot", "FZhg", "tenzen-y"]
mentioned: ["alculquicondor", "echogroot"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1078]
reactions: 0
comments: 8
---

# Issue #1064: [website] Deduplicate code samples

## Description

**What would you like to be cleaned**:

We have a shortcode in the website to include file contents in tutorials.
However, we still have code directly added to the markdown in some files (for example):

https://github.com/kubernetes-sigs/kueue/blob/c7e7df8ec36fcc1e8a2f837af5db075c26567a14/site/content/en/docs/tasks/run_jobs.md?plain=1#L61

Since we will be adding a lot of new files, it might be useful to divide the files in /site/examples in folders, like so:
- admin (for ClusterQueues, LocalQueues, etc).
- jobs
- python (for python code)

**Why is this needed**:

- Avoid copies of the same contents that can become out-of-sync.
- Allow users to download the contents as a file.

## Timeline

- 2023-08-16T19:49:56Z · @alculquicondor labels: added `kind/cleanup`
- 2023-08-16T19:50:07Z · @alculquicondor labels: added `good first issue`

### 2023-08-23T01:43:37Z · @EchoGroot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1064#issuecomment-1689137509)

Hi @alculquicondor , In addition to classifying the files under the /site/examples folder, do I also need to delete the shortcode in markdown? Because these shortcode may forget to update

### 2023-08-23T01:44:15Z · @EchoGroot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1064#issuecomment-1689138018)

/assign

- 2023-08-23T01:44:16Z · @k8s-ci-robot assigned @EchoGroot

### 2023-08-23T01:48:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1064#issuecomment-1689141631)

> do I also need to delete the shortcode in markdown?

@EchoGroot Yes. You can refer to the following sample:

> For the next example, let's start with a cluster with Kueue installed, and first create our queues:
> 
> {{% include "python/sample-job.py" "python" %}}

https://github.com/kubernetes-sigs/kueue/blob/c7e7df8ec36fcc1e8a2f837af5db075c26567a14/site/content/en/docs/tasks/run_python_jobs.md#sample-job

### 2023-08-23T01:52:12Z · @EchoGroot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1064#issuecomment-1689143821)

> > do I also need to delete the shortcode in markdown?
> 
> @EchoGroot Yes. You can refer to the following sample:
> 
> > For the next example, let's start with a cluster with Kueue installed, and first create our queues:
> > {{% include "python/sample-job.py" "python" %}}
> 
> https://github.com/kubernetes-sigs/kueue/blob/c7e7df8ec36fcc1e8a2f837af5db075c26567a14/site/content/en/docs/tasks/run_python_jobs.md#sample-job

thanks, i see

### 2023-08-23T15:03:50Z · @EchoGroot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1064#issuecomment-1690131522)

May I ask how to test whether the display of the webpage is normal? I modified the shortcode in the webpage.

### 2023-08-23T15:06:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1064#issuecomment-1690136300)

> May I ask how to test whether the display of the webpage is normal? I modified the shortcode in the webpage.

@EchoGroot You can verify the page by the creating draft PR like this: https://github.com/kubernetes-sigs/kueue/pull/1063#issuecomment-1681174740

### 2023-08-23T15:17:10Z · @EchoGroot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1064#issuecomment-1690153873)

> > May I ask how to test whether the display of the webpage is normal? I modified the shortcode in the webpage.
> 
> @EchoGroot You can verify the page by the creating draft PR like this: [#1063 (comment)](https://github.com/kubernetes-sigs/kueue/pull/1063#issuecomment-1681174740)

thanks

- 2023-08-24T15:05:53Z · @EchoGroot referenced in PR [#1078](https://github.com/kubernetes-sigs/kueue/pull/1078)

### 2023-09-14T18:33:38Z · @FZhg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1064#issuecomment-1719949132)

> May I ask how to test whether the display of the webpage is normal? I modified the shortcode in the webpage.

If you want to preview the change locally, you need first use the correct node version and hugo version specified in `netlifly.toml` file

 you can run the following cmd in the `site` directory
```bash
npm install
hugo server
```

- 2023-09-19T13:47:09Z · @k8s-ci-robot closed this (completed)
