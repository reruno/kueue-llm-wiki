---
kind: issue
number: 3740
title: "set nodeSelector for kueue-controller-manager via helm chart"
url: "https://github.com/kubernetes-sigs/kueue/issues/3740"
state: closed
state_reason: not_planned
author: "tan-wei-xin-alez"
author_association: NONE
created: 2024-12-04T17:12:48Z
updated: 2025-09-10T08:05:49Z
closed: 2025-05-03T18:20:54Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["tan-wei-xin-alez"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #3740: set nodeSelector for kueue-controller-manager via helm chart

## Description

**What would you like to be added**:
There does not seem to be a way to set the `nodeSelector` for the `controllerManager` in [charts/kueue/values.yaml](https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/values.yaml)

I've also looked in [charts/kueue/templates/manager/manager.yaml](https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/templates/manager/manager.yaml) and it's not there either

Right now, I'm doing something like the following in terraform, but it seems like an anti-pattern to patch deployments or anything else after Helm has created them since it also monitors the lifecycle and state of the resources it creates (we don't want to end up with a drift in configuration which can sometimes lead to nasty situations like inability to upgrade the chart later)
```
// limit pods belonging to the following deployments to system nodes
//  - kueue-controller-manager
resource "terraform_data" "patch_kueue_deployments" {
  count = var.enable_kueue ? 1 : 0

  triggers_replace = [
    helm_release.kueue[0].version,
    helm_release.kueue[0].metadata[0].revision,
  ]

  provisioner "local-exec" {
    command = <<-EOT
      kubectl patch deployment kueue-controller-manager --namespace ${helm_release.kueue[0].namespace} --patch '{"spec": {"template": {"spec": {"nodeSelector": {"Type": "system"}}}}}'
    EOT
  }

  depends_on = [
    helm_release.kueue
  ]
}
```

**Why is this needed**:
We scale up some very expensive nodes on our k8s cluster for a certain amount of time and sometimes, the pod belonging to the `kueue-controller-manager` deployment ends up in one of them and no one notices before we get billed a few hundred to a few thousand dollars more because the autoscaler could not scale it down.

So we would like to limit the deployment to specific nodes that do no cost as much.

**Completion requirements**:
If there is an alternative way to set `nodeSelector` for the `controllerManager` in terraform that does not create a drift in configuration over time (so preferably using Helm), then I am all ears.

Otherwise, I'd be willing to open a PR to implement the necessary change myself.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-04T17:12:48Z · @tan-wei-xin-alez labels: added `kind/feature`
- 2025-03-04T17:41:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3740#issuecomment-2698440151)
- 2025-03-04T17:41:17Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-04-03T17:44:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3740#issuecomment-2776514306)
- 2025-04-03T17:44:21Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-05-03T18:20:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3740#issuecomment-2848745711)
- 2025-05-03T18:20:54Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3740#issuecomment-2848745737)
- 2025-05-03T18:20:54Z · @k8s-ci-robot closed this (not_planned)

### 2025-09-10T08:05:49Z · @tan-wei-xin-alez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3740#issuecomment-3273806763)

should be possible now that [helm: support for specifying nodeSelector and tolerations for all Kueue components
](https://github.com/kubernetes-sigs/kueue/pull/5820) has been merged
