---
kind: issue
number: 1647
title: "Website does not have the correct trademark disclaimer"
url: "https://github.com/kubernetes-sigs/kueue/issues/1647"
state: closed
state_reason: completed
author: thisisobate
author_association: NONE
created: 2024-01-25T20:53:44Z
updated: 2024-06-05T09:30:59Z
closed: 2024-06-05T09:30:59Z
labels: ["good first issue", "help wanted", "kind/documentation"]
milestone: null
assignees: ["mariasalcedo"]
participants: ["mariasalcedo", "omerap12", "tenzen-y", "thisisobate"]
mentioned: ["mariasalcedo", "omerap12", "thisisobate"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2352]
reactions: 0
comments: 10
---

# Issue #1647: Website does not have the correct trademark disclaimer

## Description

As part of our ongoing effort to https://github.com/cncf/techdocs/issues/198, we noticed that the website does not pass the trademark criteria on [CLOMonitor](https://clomonitor.io/search?foundation=cncf&not_passing_check=trademark_disclaimer&page=1).

To fix this:
Head to the source code of the website. In the `<footer>` section, add a **disclaimer** or **link** to the Linux foundation trademark disclaimer page:

**Disclaimer**
```
<footer>
   <p>The Linux Foundation has registered trademarks and uses trademarks. For a list of trademarks of The Linux Foundation, 
         please see our <a href="https://www.linuxfoundation.org/legal/trademark-usage">Trademark Usage page</a>.
   </p>
</footer>
```

**Link**
```
 <footer>
      <ul>
          <li><a href="https://www.linuxfoundation.org/legal/trademark-usage">Trademarks</a></li>
      </ul>
 </footer>
```

## Timeline

- 2024-01-25T20:59:47Z · @thisisobate referenced in cncf/techdocs issue [#198](https://github.com/cncf/techdocs/issues/198)

### 2024-01-26T20:26:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1647#issuecomment-1912653574)

/kind documentation

- 2024-01-26T20:26:53Z · @k8s-ci-robot labels: added `kind/documentation`
- 2024-04-25T21:17:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1647#issuecomment-2078192156)
- 2024-04-25T21:17:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-04-26T11:18:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1647#issuecomment-2079190389)

/remove-lifecycle stale
/good-first-issue

- 2024-04-26T11:18:30Z · @k8s-ci-robot (bot): @tenzen-y: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/1647#issuecomment-2079190447)
- 2024-04-26T11:18:30Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`; removed `lifecycle/stale`

### 2024-05-01T18:39:44Z · @omerap12 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1647#issuecomment-2088902959)

Ill take it
/assign

- 2024-05-01T18:39:45Z · @k8s-ci-robot assigned @omerap12

### 2024-06-04T11:42:28Z · @mariasalcedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1647#issuecomment-2147321090)

Hi @omerap12 , are you still working on this? If not, I am interested to take it over.

### 2024-06-04T11:52:52Z · @omerap12 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1647#issuecomment-2147340641)

Hey, sure you can take it :) @mariasalcedo

- 2024-06-04T11:52:57Z · @omerap12 unassigned @omerap12

### 2024-06-04T12:05:57Z · @mariasalcedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1647#issuecomment-2147368601)

/assign

- 2024-06-04T12:05:59Z · @k8s-ci-robot assigned @mariasalcedo

### 2024-06-04T12:06:32Z · @mariasalcedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1647#issuecomment-2147369698)

@omerap12 thanks!

- 2024-06-04T12:41:29Z · @mariasalcedo referenced in PR [#2352](https://github.com/kubernetes-sigs/kueue/pull/2352)

### 2024-06-04T12:47:45Z · @mariasalcedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1647#issuecomment-2147451895)

@thisisobate I've just sent a PR on this! 
This is my first ever contribution, so I look forward for your feedback, though there isn't much probably to be said.

- 2024-06-05T09:30:59Z · @k8s-ci-robot closed this (completed)
