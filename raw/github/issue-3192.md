---
kind: issue
number: 3192
title: "☂️ Release v0.9.0 requirements"
url: "https://github.com/kubernetes-sigs/kueue/issues/3192"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-04T13:14:00Z
updated: 2024-11-05T21:30:44Z
closed: 2024-11-05T21:30:42Z
labels: []
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "andrewsykim", "dgrove-oss", "mszadkow", "mwielgus", "mwysokin", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 11
---

# Issue #3192: ☂️ Release v0.9.0 requirements

## Description

We are targeting the release for the first week of Nov 2024, with a release candidate in the second half of Oct.

```[tasklist]
### Must Haves
- [x] https://github.com/kubernetes-sigs/kueue/pull/2909
- [x] https://github.com/kubernetes-sigs/kueue/pull/2864
- [x] https://github.com/kubernetes-sigs/kueue/issues/2973
- [ ] https://github.com/kubernetes-sigs/kueue/issues/2937
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3095
- [ ] https://github.com/kubernetes-sigs/kueue/issues/2717
- [ ] https://github.com/kubernetes-sigs/kueue/issues/2724
- [ ] https://github.com/kubernetes-sigs/kueue/issues/1353
```

Note that at #2717, we may need to drop LWS support.

```[tasklist]
### Nice To Haves
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3094
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3125 
- [ ] https://github.com/kubernetes-sigs/kueue/issues/2778 
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3174 
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3122
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3232
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3257
```

## Timeline

### 2024-10-04T13:14:55Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2393683895)

/cc @tenzen-y @alculquicondor @mwielgus @mwysokin @dgrove-oss 
PTAL and let me know if something is missing or needs to be re-prioritized

### 2024-10-04T13:17:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2393689631)

/cc @trasc

### 2024-10-04T13:26:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2393708260)

/cc @andrewsykim

### 2024-10-04T20:17:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2394506049)

Could we maybe add an API promotion to this release or the next one? https://github.com/kubernetes-sigs/kueue/issues/768

I have been asked to find out how stable the Kueue API is and when can we expect stability.

(I think it should be fine but folks would like to know what kinds of guarantees we would have with using Kueue).

It seems that the project is pretty stable and has a lot of users. Can we discuss about stabilizing the core API?

### 2024-10-07T07:34:33Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2396145578)

+1, thanks for raising this. Given we are just a month away from the planned 0.9 release it is unlikely to be included, as it would increase the risk of extending the release timeline. I would consider this as one of the major themes for the next release. 

We will use this release to give a deprecation warning for some APIs we want to drop, like https://github.com/kubernetes-sigs/kueue/issues/2437, https://github.com/kubernetes-sigs/kueue/issues/2256 or https://github.com/kubernetes-sigs/kueue/issues/3094.

### 2024-10-07T10:17:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2396510965)

I would like to move #768 after the HierarchyCohort and TAS graduate to beta since both features introduce significant changes to the Kueue, and we can imagine evolving the API based on user feedback on both features.

### 2024-10-17T14:18:16Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2419684602)

Additionally, this is a lightweight nice to have: https://github.com/kubernetes-sigs/kueue/issues/3257
But, this has a significant UX-improving impact on the MultiKueue.

- 2024-10-17T14:35:52Z · @mimowo referenced in PR [#2976](https://github.com/kubernetes-sigs/kueue/pull/2976)

### 2024-10-22T08:39:58Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2428638601)

I make the following changes:
- moved https://github.com/kubernetes-sigs/kueue/issues/2724 and https://github.com/kubernetes-sigs/kueue/issues/1353 to must haves (based on the user requests we get)
- moved https://github.com/kubernetes-sigs/kueue/issues/3094 as nice to have (but still high priority)
- dropped https://github.com/kubernetes-sigs/kueue/issues/3231 and https://github.com/kubernetes-sigs/kueue/issues/3258

Also added nice to have https://github.com/kubernetes-sigs/kueue/issues/3257. Cc @mszadkow

### 2024-10-24T13:54:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2435366034)

FYI: opened the issue to track the release: https://github.com/kubernetes-sigs/kueue/issues/3302. For now, we have the release candidate, please test, report issues and propose fixes :)

- 2024-11-05T10:11:32Z · @mimowo referenced in issue [#2724](https://github.com/kubernetes-sigs/kueue/issues/2724)

### 2024-11-05T21:30:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2458187345)

/close

- 2024-11-05T21:30:42Z · @k8s-ci-robot closed this (completed)
- 2024-11-05T21:30:43Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2458187466)
- 2024-11-06T14:49:19Z · @kannon92 referenced in issue [#3476](https://github.com/kubernetes-sigs/kueue/issues/3476)
