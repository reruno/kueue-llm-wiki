---
kind: issue
number: 70
title: "Make the GPU a prime citizen in kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/70"
state: closed
state_reason: completed
author: zvonkok
author_association: MEMBER
created: 2022-02-25T09:55:13Z
updated: 2022-02-25T15:00:26Z
closed: 2022-02-25T14:59:53Z
labels: []
milestone: null
assignees: []
participants: ["alculquicondor", "denkensk", "zvonkok"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 3
---

# Issue #70: Make the GPU a prime citizen in kueue

## Description

Hello fellow HPC and batch enthusiasts, I have read your public doc with much interest and I have seen that the GPU is mentioned a couple of times. To make kueue and GPUs a success story I think we need to align the requirements that kueue needs for scheduling with our k8s stack which should expose the right information that you need to make the right scheduling decisions. 

There are dedicated GPUs, MIG slices, vGPU either time shared or MIG backed, those are all features that need to be taken into consideration. Going further if we're doing multi-node with MPI and such, we need to think also about network topologies and node interconnects. You may rather use nodes that have GPUDirect enabled than nodes that have "only" a GPU with a slow ethernet connection. 

I am one of the tech-leads for accelerator enablement on Kubernetes at NVIDIA and I am happy to help to move this forward.

## Timeline

### 2022-02-25T11:11:22Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/70#issuecomment-1050760833)

Thanks. We are glad that you are interested in this project.  I'm also doing some work on managing and scheduling accelerator (like GPU/MIG/vGPU/NPU) in Kubernetes. These are very import in Batch System. I'm looking forward to working together in the future to move Kueue forward.

> Going further if we're doing multi-node with MPI and such, we need to think also about network topologies and node interconnects.

Kueue is currently not node-aware. I'm not sure it's possible to do some things like topologies and node interconnects. This feels more like the work to do in the scheduler. Can you share more details of your idea? Thanks

### 2022-02-25T14:59:42Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/70#issuecomment-1050927588)

Correct, this feature request fits more in kube-scheduler and kubelet.

The perfect venue to discuss these ideas is the wg-batch https://github.com/kubernetes/community/tree/master/wg-batch

Hopefully we will set up a meeting today.

In the meantime, better open an issue in github.com/kubernetes/kubernetes

/close

- 2022-02-25T14:59:53Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/70#issuecomment-1050927716)
- 2022-02-25T14:59:53Z · @k8s-ci-robot closed this (completed)
- 2026-11-24T00:05:26Z · @olekzabl referenced in PR [#19413](https://github.com/kubernetes-sigs/kueue/pull/19413)
- 2026-11-24T08:40:36Z · @olekzabl referenced in PR [#19415](https://github.com/kubernetes-sigs/kueue/pull/19415)
