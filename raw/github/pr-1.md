---
kind: pr
number: 1
title: "Add more details and links related to the project"
url: "https://github.com/kubernetes-sigs/kueue/pull/1"
state: merged
draft: false
author: "ahg-g"
author_association: MEMBER
created: 2022-02-16T19:35:03Z
updated: 2022-02-16T19:58:45Z
closed: 2022-02-16T19:58:45Z
merged: 2022-02-16T19:58:44Z
merged_by: "k8s-ci-robot"
base: main
head: "ahg-update-docs"
head_sha: "0b25f41a6a8110c858680b43701ae29b61060d72"
merge_commit: "84e161d975dac090368dc36589a2bae4c3085f99"
labels: ["lgtm", "approved", "cncf-cla: yes", "size/S"]
milestone: null
assignees: ["alculquicondor"]
requested_reviewers: []
participants: ["ahg-g", "alculquicondor"]
mentioned: ["alculquicondor"]
closes: []
review_threads: 1
unresolved_threads: 1
changed_files: 1
additions: 11
deletions: 3
comments: 2
---

# PR #1: Add more details and links related to the project

## Description

@alculquicondor

## Changed files (1, +11/-3)

- `README.md` (+11/-3)

## Timeline

- 2022-02-16T19:35:15Z · @k8s-ci-robot requested a review from @alculquicondor
- 2022-02-16T19:35:16Z · @k8s-ci-robot (bot): [APPROVALNOTIFIER] This PR is **APPROVED** This pull-request has been approved by: *ahg-g* The full list of commands accepted by this bot can be found [here](https://go.k8s.io/bot-commands?repo=kubernetes-sigs%2Fkueue). The pull request pr… · [link](https://github.com/kubernetes-sigs/kueue/pull/1#issuecomment-1042090328)
- 2022-02-16T19:35:16Z · @k8s-ci-robot labels: added `approved`, `cncf-cla: yes`, `size/S`
- 2022-02-16T19:51:55Z · @ahg-g force-pushed the head branch
- 2022-02-16T19:53:22Z · @ahg-g force-pushed the head branch
- 2022-02-16T19:54:26Z · @ahg-g force-pushed the head branch

### 2022-02-16T19:57:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/pull/1#issuecomment-1042108156)

/lgtm

- 2022-02-16T19:57:12Z · @k8s-ci-robot assigned @alculquicondor
- 2022-02-16T19:57:12Z · @k8s-ci-robot labels: added `lgtm`
- 2022-02-16T19:58:45Z · @k8s-ci-robot merged this
- 2022-02-16T19:58:45Z · @k8s-ci-robot closed this
- 2022-09-30T16:54:02Z · @kirk-glenn referenced in issue [#406](https://github.com/kubernetes-sigs/kueue/issues/406)
- 2024-04-22T10:46:19Z · @bh-tt referenced in issue [#2029](https://github.com/kubernetes-sigs/kueue/issues/2029)
- 2025-02-07T14:53:26Z · @mimowo referenced in issue [#4168](https://github.com/kubernetes-sigs/kueue/issues/4168)
- 2025-07-14T23:09:16Z · @gu-san referenced in issue [#5979](https://github.com/kubernetes-sigs/kueue/issues/5979)
- 2025-11-14T21:02:22Z · @olekzabl referenced in PR [#7419](https://github.com/kubernetes-sigs/kueue/pull/7419)
- 2026-04-28T16:44:22Z · @islewis referenced in issue [#9992](https://github.com/kubernetes-sigs/kueue/issues/9992)
- 2026-04-30T21:26:27Z · @ns-sundar referenced in issue [#10124](https://github.com/kubernetes-sigs/kueue/issues/10124)
- 2026-06-24T22:04:18Z · @olekzabl referenced in issue [#12485](https://github.com/kubernetes-sigs/kueue/issues/12485)
- 2026-08-07T12:34:48Z · @Nilsachy referenced in PR [#13797](https://github.com/kubernetes-sigs/kueue/pull/13797)
- 2026-09-22T08:26:15Z · @hahahaheihei referenced in PR [#14610](https://github.com/kubernetes-sigs/kueue/pull/14610)
- 2026-10-28T11:32:54Z · @kshalot referenced in PR [#17679](https://github.com/kubernetes-sigs/kueue/pull/17679)
- 2026-12-08T10:57:55Z · @ekam-walia referenced in issue [#20702](https://github.com/kubernetes-sigs/kueue/issues/20702)
- 2026-12-18T13:14:10Z · @kenilghetia referenced in PR [#21089](https://github.com/kubernetes-sigs/kueue/pull/21089)
- 2026-12-31T05:24:57Z · @mihirlele referenced in issue [#21746](https://github.com/kubernetes-sigs/kueue/issues/21746)
- 2026-12-31T05:29:08Z · @mihirlele referenced in PR [#21747](https://github.com/kubernetes-sigs/kueue/pull/21747)

## Review threads (1, 1 unresolved)

### `README.md:7` · unresolved · outdated · [link](https://github.com/kubernetes-sigs/kueue/pull/1#discussion_r808389907)

```diff
@@ -1,15 +1,23 @@
 # Kueue
 
-Kubernetes-native Job Queueing
+Kueue is a set of APIs and controller for job queueing. It is a job-level manager that decides when 
+a job should start (as in pods can be created) and when it should stop (as in active pods should be 
+deleted). The main design principle for Kueue is to avoid duplicating existing functionality: autoscaling, 
+pod-to-node scheduling, job lifecycle management and advanced admission control are the responsibility of 
+existing k8s components, namely cluster-autoscaler, kube-scheduler, kube-controller-manager and Gatekeeper, 
```

- 2022-02-16T19:39:41Z · @alculquicondor · [link](https://github.com/kubernetes-sigs/kueue/pull/1#discussion_r808389907):

  let's not imply that gatekeeper is a k8s component.

- 2022-02-16T19:52:11Z · @ahg-g · [link](https://github.com/kubernetes-sigs/kueue/pull/1#discussion_r808399872):

  done.
