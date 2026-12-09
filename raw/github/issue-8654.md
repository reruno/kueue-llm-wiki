---
kind: issue
number: 8654
title: "Support for Temporary Quota Overrides in ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/8654"
state: open
author: "saza-ku"
author_association: NONE
created: 2026-01-19T10:01:13Z
updated: 2026-11-23T15:14:10Z
closed: null
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["7xuanlu", "Ladicle", "mimowo", "nikhilred2619", "saza-ku", "sohankunkerkar", "tenzen-y", "utam0k", "wafrelka"]
mentioned: ["gabesaba", "mimowo", "mwielgus", "mwysokin", "saza-ku", "sohankunkerkar", "tenzen-y", "utam0k", "wafrelka"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 4
comments: 31
---

# Issue #8654: Support for Temporary Quota Overrides in ClusterQueue

## Description

**What would you like to be added**:

I would like to have a mechanism to temporarily override resource quotas within a ClusterQueue. This feature would allow users to define a specific time window during which the nominal quota, borrowingLimit and lendingLimit are adjusted (increased or decreased).

Specifically, I am envisioning a functionality similar to TemporaryThresholdOverrides in[ kube-throttler](https://github.com/pfnet/kube-throttler?tab=readme-ov-file#temporary-threshold-overrides).

Regarding the design, I am considering two potential approaches:
- Adding a field to ClusterQueue.spec
  - Introduce a field that includes the list of desired quota, start time, and end time.
  - Similar to kube-throttler.
- Introducing a new CRD
  - Create a separate CRD (e.g., TemporaryQuotaOverride) that targets a specific ClusterQueue.

If we adopt a new CRD, the spec would be like this. (This is not an actual proposal, but rather an example of what a proposal might look like.)

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: TemporaryQuotaOverride
metadata:
  name: org-a-2026-01
spec:
  queueName: org-a-queue
  overrides:
  - flavorName: high-performance
    resources:
    - name: cpu
      borrowingLimit: 27
    - name: memory
      borrowingLimit: 241Gi
  begin: 2026-01-01T00:00:00:+9:00
  end: 2026-02-01T00:00:00+09:00
```

**Why is this needed**:
In our cluster, there are frequent requirements to temporarily increase a team's quota. Currently, these operations often require manual updates to the ClusterQueue. To automate this task, we need a native or structured way to handle temporary overrides.

This requirement is already a standard in traditional HPC schedulers. For example, Slurm's [Resource Reservation](https://slurm.schedmd.com/reservations.html) allocates specific resources for a specific set of users during a defined time window. Providing an equivalent native capability might help migrate more workloads from traditional HPC environments to Kubernetes.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

## Timeline

- 2026-01-19T10:01:15Z · @saza-ku labels: added `kind/feature`

### 2026-01-19T10:03:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3767474448)

cc @mwielgus

### 2026-01-19T16:24:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3769198523)

/priority important-longterm

- 2026-01-19T16:24:04Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-01-20T14:54:07Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3773283770)

Interesting use case! thanks for sharing. I have a few questions to better understand the intent:

- What happens when an override expires while workloads are still running? Do they get preempted, or does the change only affect new admissions?

- How does this interact with fair sharing?

- Have you considered whether similar behavior could be achieved using cohort borrowing semantics combined with scheduled GitOps changes?

I’m also curious about the overall design direction here like are you leaning toward an inline ClusterQueue field or introducing a new CRD?

### 2026-01-20T22:42:18Z · @utam0k commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3775295986)

Hi, I'm working on this with him. Thanks for your comment!

> What happens when an override expires while workloads are still running? Do they get preempted, or does the change only affect new admissions?

We haven't fully ironed out the details yet. For our specific use case, either way is fine. That said, since ClusterQueue updates don't trigger preemption as of now, it's probably simplest to just stick with that behavior for the implementation.

> How does this interact with fair sharing?

To be honest, that wasn't really on my radar. The easiest path would be to just make them mutually exclusive, but do you have any better ideas? I don't have much experience with fair sharing, so I'm a bit stuck on the best way to handle it.

> Have you considered whether similar behavior could be achieved using cohort borrowing semantics combined with scheduled GitOps changes?

I actually looked into that first. The problem is that when you're using GitOps, you run into field ownership issues—the system constantly tries to revert any temporary manual tweaks back to the source-of-truth manifest. Managing that drift is pretty tricky.

> I’m also curious about the overall design direction here like are you leaning toward an inline ClusterQueue field or introducing a new CRD?

I'm leaning toward a new CRD, but I'm open to suggestions. I'd like to nail down the exact requirements first and then go with whatever option makes the most sense.

### 2026-01-22T02:25:04Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3782148013)

>We haven't fully ironed out the details yet. For our specific use case, either way is fine. That said, since ClusterQueue updates don't trigger preemption as of now, it's probably simplest to just stick with that behavior for the implementation.

Sticking with current behavior (no preemption on CQ updates) makes sense as a starting point.

>To be honest, that wasn't really on my radar. The easiest path would be to just make them mutually exclusive, but do you have any better ideas? I don't have much experience with fair sharing, so I'm a bit stuck on the best way to handle it.

IIUC, the DRS calculation adapts correctly whether you're overriding `borrowingLimit`, `lendingLimit`, or `nominalQuota`. No need to make them mutually exclusive. One design clarification worth clarifying: what does "temporarily increase quota" mean operationally?

### 2026-01-22T12:07:16Z · @utam0k commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3784049814)

@sohankunkerkar Thanks for the comment.

> what does "temporarily increase quota" mean operationally?

I believe the details should be discussed further in the KEP. Currently, my assumption is that when a `TemporaryQuotaOverride` is created, the actual applied value (the override) will be reflected in the status of the target `ClusterQueue`. Of course, other approaches could be considered if we introduce a new CR.

To give you a use case, imagine a multi-tenant Kubernetes cluster. A tenant might need to temporarily occupy a large amount of resources for a specific period, such as for a paper submission deadline. In this scenario, the tenant admin would create a PR with the `TemporaryQuotaOverride` manifest in a GitOps repository. The cluster admin then approves and merges the PR to apply the changes to production.

### 2026-01-26T03:01:22Z · @saza-ku commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3797709105)

@sohankunkerkar Thanks for your comments!

If this feature seems worth thoroughly discussing, I'd like to propose it as a KEP for more detailed discussion. Or should we first refine the more detailed requirements before proceeding?

### 2026-01-26T05:42:43Z · @saza-ku commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3797976906)

@mwielgus @mimowo
Would it be fine to start drafting a KEP for this proposal? We'd like to formalize the discussion and gather feedback on the design through the KEP process.

### 2026-01-26T08:03:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3798316605)

Thank you for the discussion / proposal. I think this is quite interesting and certainly important. One use-case we know is running "hero". They are run rarely, and it is tricky to set quota in such a way that it fits both small BAU workloads, and the hero workloads.

One idea we've been discussing is that the "hero CQ" can temporarily preempt workloads from other CQs (even if they are below NominalQuota, so temporarily lowering the "Effective Nominal Quota" of other ClusterQueues) when a hero workload is scheduled in the hero CQ.

Wdyt? Is running "hero" workloads your use case too? Or more generally, would such an alternative proposal cover your use-case for introducing the TemporaryQuotaOverrides?

cc @gabesaba @tenzen-y @mwysokin

### 2026-01-27T12:18:12Z · @utam0k commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3804903588)

@mimowo Thanks for your comment. Interesting. I'm not sure about the "hero" you suggested, but what if 100 (or more) tenants need a temporary quota? Will all tenants use the same hero?

### 2026-01-27T15:27:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3805855118)

I opened the dedicated issue for the "hero" workload issue: https://github.com/kubernetes-sigs/kueue/issues/8826

> I'm not sure about the "hero" you suggested, but what if 100 (or more) tenants need a temporary quota? Will all tenants use the same hero?

Yeah, "hero" ClusterQueue may not be best fit here, it just sounded to me similar, because in case of the "hero" ClusterQueue, what we need is a temporary decrease of "nominal quota".

What is the main use case for the `TemporaryQuotaOverrides`?

### 2026-01-27T17:48:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3806607373)

> I opened the dedicated issue for the "hero" workload issue: [#8826](https://github.com/kubernetes-sigs/kueue/issues/8826)
> 
> > I'm not sure about the "hero" you suggested, but what if 100 (or more) tenants need a temporary quota? Will all tenants use the same hero?
> 
> Yeah, "hero" ClusterQueue may not be best fit here, it just sounded to me similar, because in case of the "hero" ClusterQueue, what we need is a temporary decrease of "nominal quota".
> 
> What is the main use case for the `TemporaryQuotaOverrides`?

I'm with @mimowo. This enhancement request has a couple of enhancements, as I can see in the following:

1. They want to define limited quotas within a specific time scope.
2. They want to drastically relax quota restrictions only for specific tenants (x number of namespaces).

At least, we should decouple those requests to 2 enhancement request, and (1 has already tracked by https://github.com/kubernetes-sigs/kueue/issues/8522, IIUC. (Please correct me if it doesn't match with this story)

For (2), I imagine the situation where cluster admins have a cluster-wide global (shared) clusterqueue which is used by almost tenents, and at some points, they want to relax the quota only in a specific tenant and a specific time scope.

If my understanding is correct, I'm curious about the reason why @saza-ku and @utam0k don't want to have a Hierarchical Cohort. In my assumption, the cluster admins can have (a) a single global (shared) Cohort that has almost all the compute units available in the cluster, and (b) some of the children ClusterQueues or Cohorts for highly prioritized business units or projects.

The Jobs came from highly prioritized projects (tenants), which are accommodated by (b), and if they want to oversubscribe the (b) quotas, they can borrow quotas from (a) automatically. Once the highly prioritized projects are finished, the cluster admins will remove nominal quotas from (b), then users always borrow from (a).

- 2026-01-27T18:04:24Z · @tenzen-y referenced in issue [#8826](https://github.com/kubernetes-sigs/kueue/issues/8826)
- 2026-01-29T10:08:26Z · @mimowo referenced in issue [#8869](https://github.com/kubernetes-sigs/kueue/issues/8869)

### 2026-01-29T15:27:04Z · @Ladicle commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3818402766)

Thank you for mentioning in #8869!
Let me share a bit more context.

We have a hierarchical cohort with a total capacity of 100, where the child CQs:
- project-A: nominal quota 30
- project-B: nominal quota 40
- shared-priority-low: nominal quota 0

Sometimes, we need to temporarily increase `project-B`'s quota (e.g., from 40 to 60). In that situations, we'd like to keep `project-A`'s quota as is and reserve the extra capacity from the remaining resources in the cohort.
If `ResourceQuotaLease` could allow us to temporarily assign available resources to a specific CQ, it would be a work for us.

> At least, we should decouple those requests to 2 enhancement request, and (1 has already tracked by https://github.com/kubernetes-sigs/kueue/issues/8522, IIUC. (Please correct me if it doesn't match with this story)

Regarding https://github.com/kubernetes-sigs/kueue/issues/8522, this aims to ensure fairness for the `shared` CQ. In contrast, this proposal targets projects that occasionally need a temporary "high-priority" status.

- 2026-02-06T16:26:00Z · @mimowo referenced in PR [#8864](https://github.com/kubernetes-sigs/kueue/pull/8864)

### 2026-02-18T09:00:56Z · @saza-ku commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-3919538806)

Let me clarify the background context and the specific use case we are addressing.

As shown in the Figure 1, we manage resources under a parent Cohort with two types of CQs. The parent Cohort has all nominalQuota. Each CQ has borrowingLimit, but nominalQuota is set to 0 (in Figure 2). Workload priorities are enforced on each CQ via Validation Admission Policy (in Figure 3).

1. Project CQs: They only accept high-priority workload, but borrowingLimit is limited.
2. Shared CQ: This only accepts low-priority workload, but it can borrow unlimited resources from the parent Cohort.

We strictly limit the Project CQs' borrowing capabilities during normal operations. However, we frequently face scenarios where a specific project requires additional resources temporarily. For instance, as illustrated in the Figure 4, we might need to increase Project A's borrowingLimit from 30 to 50 specifically for the duration of 3/1 to 3/31, and revert from 50 to 30 once the period ends.

I believe this new mechanism is necessary because other concepts, such as Uber Cluster Queues (https://github.com/kubernetes-sigs/kueue/pull/8864) or ResourceQuotaLease (https://github.com/kubernetes-sigs/kueue/issues/8869), address different problems and do not meet our specific requirements.

| | |
| :---: | :---: |
|<img width="960" height="540" alt="Image" src="https://github.com/user-attachments/assets/32262a34-1155-4a6b-9508-66730663dd60" />|<img width="960" height="540" alt="Image" src="https://github.com/user-attachments/assets/d7eb42ba-d1fc-462e-939c-d551ae4a47be" />|
|<img width="960" height="540" alt="Image" src="https://github.com/user-attachments/assets/05b6e01c-bd24-4774-8b92-68de9a4e4484" />|<img width="960" height="540" alt="Image" src="https://github.com/user-attachments/assets/c35f326b-9a87-496a-a060-982a54572baa" />|

- 2026-05-19T09:50:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-4486547237)
- 2026-05-19T09:50:54Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-18T10:20:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-4740953085)
- 2026-06-18T10:20:34Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-06-18T10:36:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-4741097753)

/remove-lifecycle rotten

- 2026-06-18T10:36:44Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-06-19T13:38:39Z · @mimowo referenced in issue [#12382](https://github.com/kubernetes-sigs/kueue/issues/12382)

### 2026-06-19T13:42:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-4752079199)

This touches the more generic problem of an API which will work across multiple use cases. I opened the umbrella issue to come up with a consistent API: https://github.com/kubernetes-sigs/kueue/issues/12382

### 2026-07-02T15:55:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-4867684748)

Hi folks, ptal and provide feedback to the doc https://docs.google.com/document/d/1hNLLHU3vssn1RlxX-iWCusZESiC5UmjiwgTONTpZqh0. Specifically I'm wondering that if we add the LocalCapacitySlice, then the priority of time-based quota adjustments is decreased, wdyt?

### 2026-07-07T09:00:33Z · @wafrelka commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-4902034711)

@mimowo The doc seems to be inaccessible. Could you give me access to it?

### 2026-07-07T09:04:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-4902073468)

The doc access is shared with the [wg-batch](https://github.com/kubernetes/community/tree/main/wg-batch), so please sign up to the group there - or request the access - I will approve such cases one by one.

### 2026-07-07T09:08:12Z · @wafrelka commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-4902102958)

My apologies, I wasn't aware of that. Thank you for the information.

### 2026-07-08T07:27:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-4912402231)

Hi folks, @saza-ku, @wafrelka, @utam0k in particular, qq:

> In our cluster, there are frequent requirements to temporarily increase a team's quota. Currently, these operations often require manual updates to the ClusterQueue. To automate this task, we need a native or structured way to handle temporary overrides.

if we implement the Node-based capacity provider as currently planned in DQO: https://github.com/kubernetes-sigs/kueue/issues/12382, do you then still have use cases for "temporary quota overrides" based on fixed datetimes? I expect one use case about reservation which creates nodes may go away because it will be covered by the node capacity scraper.

### 2026-07-08T07:31:38Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-4912429893)

> Hi folks, [@saza-ku](https://github.com/saza-ku), [@wafrelka](https://github.com/wafrelka), [@utam0k](https://github.com/utam0k) in particular, qq:
> 
> > In our cluster, there are frequent requirements to temporarily increase a team's quota. Currently, these operations often require manual updates to the ClusterQueue. To automate this task, we need a native or structured way to handle temporary overrides.
> 
> if we implement the Node-based capacity provider as currently planned in DQO: [#12382](https://github.com/kubernetes-sigs/kueue/issues/12382), do you then still have use cases for "temporary quota overrides" based on fixed datetimes? I expect one use case about reservation which creates nodes may go away because it will be covered by the node capacity scraper.

Our cluster is almost fixed-size (no autoscaling), which means temporary quotas are not tied to the number of Nodes. So, we still have the fixed-datetimes scenarios.

- 2026-08-10T09:21:26Z · @mimowo referenced in PR [#14104](https://github.com/kubernetes-sigs/kueue/pull/14104)
- 2026-10-22T05:10:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-6333249081)
- 2026-10-22T05:10:31Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-04T23:55:04Z · @7xuanlu referenced in PR [#18111](https://github.com/kubernetes-sigs/kueue/pull/18111)

### 2026-11-10T20:16:58Z · @7xuanlu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-6778212581)

@saza-ku @utam0k #18111 adds an end time (`validUntil`) to DQO effective quota. After it passes, Kueue goes back to the spec quota. Would that work for your temporary quota case?

### 2026-11-20T16:15:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-7044512225)

> [@saza-ku](https://github.com/saza-ku) [@utam0k](https://github.com/utam0k) [#18111](https://github.com/kubernetes-sigs/kueue/pull/18111) adds an end time (`validUntil`) to DQO effective quota. After it passes, Kueue goes back to the spec quota. Would that work for your temporary quota case?

We discussed it in KEP PR, and decided #18111 is not proper approach for this requirement. This use case needs to provide calendar-based capacity report and update mechanism.

### 2026-11-20T17:31:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-7046199425)

Yes, that approach wouldn't allow for composing capacity from multiple CapacityProviders, so we need the solution at the CapacityProvider level

### 2026-11-20T18:49:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-7047880137)

In the upcoming v0.21 version, we finally get LocalCapacityProvider and MultiKueueCapacityProvider implementations. So, we can revisit here and move it forward in the next v0.22 release cycle I believe.

### 2026-11-20T18:49:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-7047883837)

/remove-lifecycle stale

- 2026-11-20T18:49:36Z · @kubernetes-prow labels: removed `lifecycle/stale`

### 2026-11-23T15:14:10Z · @nikhilred2619 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8654#issuecomment-7105244107)

Hi @saza-ku, @tenzen-y, and Kueue maintainers,

I'm interested in contributing to temporary quota overrides for ClusterQueues, particularly calendar-based capacity management, CapacityProvider integration, and safe quota transitions.

I noticed the discussion about revisiting this feature for the v0.22 release cycle.

I'd be happy to work on the design, implementation, comprehensive integration tests, and documentation.

Is there a substantial component available for external contribution? I'd be glad to collaborate and align with the maintainers' preferred approach.

Thanks!
