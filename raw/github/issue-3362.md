---
kind: issue
number: 3362
title: "[kjobctl] Provide the name of the executed script in the \"describe slurm\""
url: "https://github.com/kubernetes-sigs/kueue/issues/3362"
state: closed
state_reason: completed
author: "BluValor"
author_association: NONE
created: 2024-10-29T15:38:52Z
updated: 2024-11-18T18:00:55Z
closed: 2024-11-18T18:00:55Z
labels: ["kind/feature"]
milestone: null
assignees: ["Horiodino"]
participants: ["BluValor", "Horiodino", "mbobrovskyi", "mimowo", "mwysokin"]
mentioned: ["bluvalor", "mbobrovskyi", "mwielgus", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3534]
reactions: 0
comments: 7
---

# Issue #3362: [kjobctl] Provide the name of the executed script in the "describe slurm"

## Description

**What would you like to be added**:
Add name of the source file of the script executed when creating a slurm job to the "describe slurm" output.

**Why is this needed**:
"describe slurm" currently prints out the content of the executed script, but not the name of the source file of the script.

**Completion requirements**:
The output of the "describe slurm" command should contain either:
- the name of the source file of the script
- the whole path to the source file of the script (aka the default argument of the "create slurm" command)

## Timeline

- 2024-10-29T15:38:52Z · @BluValor labels: added `kind/feature`
- 2024-10-29T15:41:56Z · @BluValor changed the title from "[kjobctl] Provide the name of the executed script in the slurm describe"

### 2024-10-29T15:47:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3362#issuecomment-2444668766)

Cc @mbobrovskyi

### 2024-10-29T15:47:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3362#issuecomment-2444669238)

Cc @mwysokin

### 2024-11-04T11:28:31Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3362#issuecomment-2454466726)

@BluValor Could you give a bit more details about why you think it's needed or why this would provide an improved UX?

### 2024-11-05T10:21:47Z · @BluValor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3362#issuecomment-2456784128)

The motivation is:
- it makes it easier for the user to identify the work the job does without reading the script itself
- use cases in scripts using the kjob - pulling the name - also for identification purposes

### 2024-11-12T12:32:11Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3362#issuecomment-2470412119)

Currently, we can't display this information because the Slurm builder only generates the script. Since we're using batch/Job for Slurm, I think we can use a label or annotation to provide the script name, like `kjobctl.x-k8s.io/slurm-script-name`.

@mwysokin WDYT?

### 2024-11-12T12:42:17Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3362#issuecomment-2470433772)

/assign

- 2024-11-12T12:42:18Z · @k8s-ci-robot assigned @Horiodino

### 2024-11-12T13:22:58Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3362#issuecomment-2470519957)

SGTM 🖖 but... I'm not sure if `kjobctl.x-k8s.io/slurm-script-name` is the best name for the annotation. I think the best person to make that decision would be @mwielgus.

- 2024-11-14T11:53:25Z · @Horiodino referenced in PR [#3534](https://github.com/kubernetes-sigs/kueue/pull/3534)
- 2024-11-18T18:00:56Z · @k8s-ci-robot closed this (completed)
