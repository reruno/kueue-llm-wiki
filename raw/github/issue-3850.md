---
kind: issue
number: 3850
title: "More comprehensive securityContext settings in helm chart"
url: "https://github.com/kubernetes-sigs/kueue/issues/3850"
state: closed
state_reason: completed
author: rptaylor
author_association: CONTRIBUTOR
created: 2024-12-13T23:29:47Z
updated: 2025-01-15T13:30:34Z
closed: 2025-01-15T13:30:34Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "rptaylor", "tenzen-y"]
mentioned: ["dgrove-oss", "kannon92", "mbobrovskyi", "mimowo", "mwielgus", "mwysokin", "rptaylor", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3925]
reactions: 0
comments: 13
---

# Issue #3850: More comprehensive securityContext settings in helm chart

## Description

In https://github.com/kubernetes-sigs/kueue/issues/874 ,  customizable securityContexts were added for the pod, and the manager container, but not the kube-rbac-proxy container.

Consequently it is not possible to make the kueue chart abide by Pod Security Standards and it can not be installed on a cluster that enforces them.
Rather than introducing more customizability for another container, it should just define the minimal securityContext that it requires. What does kube-rbac-proxy container do? Will it work with dropping all capabilities by default, RuntimeDefault seccompprofile, allowPrivilegeEscalation: false ?

I can make a PR but the security requirements needed for the application to run properly must be defined (e.g. by someone who knows the code base and what the application does).

## Timeline

- 2024-12-13T23:29:47Z · @rptaylor labels: added `kind/feature`

### 2024-12-13T23:35:09Z · @rptaylor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2542548914)

It looks like this component will be removed: https://github.com/kubernetes-sigs/kueue/pull/3760

### 2024-12-14T14:28:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2543133210)

I think adding this would be useful.

@mbobrovskyi and @mimowo i don’t think the rbac proxy will go into 0.10 so should we implement some support for this?

### 2024-12-16T06:05:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2544680717)

Actually, maybe I should prioritize that PR. I would prefer to invest effort into the container that is going away soon-ish

### 2024-12-16T13:31:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2545642890)

@rptaylor @kannon92 the change https://github.com/kubernetes-sigs/kueue/pull/3760 was a little bit too big to include for 0.10, but it solves the concern of the container long-term for 0.11. So I would suggest we close the issue. 

For the short-term work-around I think you could patch the Kueue deployment for 0.10 setting the appropriate security context - TBH I'm not sure what is the optimal setting here.

### 2024-12-16T13:44:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2545670067)

Sounds good to me.

@rptaylor kueue does not manage the proxy image so we aren’t sure the impacts of the security settings. If you find out what works please feel free to add a doc update or update this thread with your findings.

### 2024-12-16T19:07:24Z · @rptaylor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2546419920)

Thanks for finishing that PR! Do you know when v0.11 will be released?

### 2024-12-17T09:07:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2547876611)

Generally Kueue is aiming for releases every 2-3 months. So, the next we are planning for Feb 2025, but it might slip to March.

cc @mwysokin @mwielgus

### 2024-12-17T19:56:58Z · @rptaylor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2549484623)

Actually this also pertains to the manager container. If PSS is enforced on a cluster, these additional settings are required to install kueue, and can be set with .Values.controllerManager.manager.podSecurityContext and/or .Values.controllerManager.manager.containerSecurityContext thanks to https://github.com/kubernetes-sigs/kueue/pull/878/

```
          capabilities:
            drop:
            - ALL
          seccompProfile:
            type: RuntimeDefault
```

But if it can be confirmed that the manager container doesn't need any capabilities or special seccomp profile, wouldn't it be better to make kueue more secure by default and reduce the extra steps needed to use PSS?

### 2024-12-18T07:50:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2550593424)

> But if it can be confirmed that the manager container doesn't need any capabilities or special seccomp profile

I would be surprised if kueue manager requires a special seccomp profile

> wouldn't it be better to make kueue more secure by default and reduce the extra steps needed to use PSS?

I'm open to the possibility, but can you explain more precisely what you mean?  What are the steps you want to reduce and how? changing the default? 

If this continues to work on kind, gke, openshift etc. ootb, and we keep it configurable for some more restrictive environments, then I'm good to try. cc @dgrove-oss

### 2024-12-19T00:00:22Z · @rptaylor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2552495187)

@mimowo Yes, if it is confirmed that kueue does not require any special capabilities or seccomp profile, then I would propose to drop all capabilities and set RuntimeDefault by default, as in https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2549484623

### 2024-12-19T10:17:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2553329741)

I see, I did a sanity check on GKE and it worked fine with the snippet proposed in https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2549484623.

So, I'm good to move forward with that, but we need to be careful about current installations, so maybe we should consider an opt-out configuration parameter in help, wdyt @tenzen-y ? @rptaylor do you see some risks, where would you be coming from? 

Feel free to post a PR.

### 2025-01-03T19:00:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2569682665)

> So, I'm good to move forward with that, but we need to be careful about current installations, so maybe we should consider an opt-out configuration parameter in help, wdyt @tenzen-y ? @rptaylor do you see some risks, where would you be coming from?

I'm ok with setting those securityContexts by default in kustomize manifests and Helm chart.
IIUC, these securityContexts do not have any impact on the Kueue behavior, right?

- 2025-01-03T20:32:08Z · @rptaylor referenced in PR [#3925](https://github.com/kubernetes-sigs/kueue/pull/3925)

### 2025-01-03T20:46:53Z · @rptaylor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3850#issuecomment-2569795356)

> IIUC, these securityContexts do not have any impact on the Kueue behavior, right?

That is a question for kueue developers. Presumably kueue does not rely on any [capabilities](https://www.man7.org/linux/man-pages/man7/capabilities.7.html) ? Moreover, kueue already runs as NonRoot by default, and has allowPrivilegeEscalation false, so I believe it can not have any capabilities beyond the default granted by the container runtime. That being said, each container runtime may grant different default capabilities, so this results in inconsistent behaviour. For reproducible behaviour any required capabilities should be explicitly defined, and all others should be dropped.

As for the seccompProfile, as long as kueue doesn't do any syscalls to the kernel, this should also be fine.

Here is the PR: https://github.com/kubernetes-sigs/kueue/pull/3925

- 2025-01-11T02:01:46Z · @kannon92 referenced in issue [#3958](https://github.com/kubernetes-sigs/kueue/issues/3958)
- 2025-01-15T13:30:34Z · @k8s-ci-robot closed this (completed)
- 2025-03-17T12:37:06Z · @andreyvelich referenced in kubeflow/katib PR [#2528](https://github.com/kubeflow/katib/pull/2528)
