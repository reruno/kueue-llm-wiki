---
kind: issue
number: 1646
title: "GitHub repository does not link to the project website url"
url: "https://github.com/kubernetes-sigs/kueue/issues/1646"
state: closed
state_reason: completed
author: thisisobate
author_association: NONE
created: 2024-01-25T20:52:44Z
updated: 2024-01-26T20:25:56Z
closed: 2024-01-26T20:25:54Z
labels: []
milestone: null
assignees: []
participants: ["tenzen-y", "thisisobate"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #1646: GitHub repository does not link to the project website url

## Description

As part of our ongoing effort to [ensure all the websites within the CNCF meet the CLOMonitor guidelines](https://github.com/cncf/techdocs/issues/196), we noticed that Kueue does not pass the website criteria on [CLOMonitor](https://clomonitor.io/search?not_passing_check=website&foundation=cncf&page=1). 

To fix this:
Edit [kubernetes-sigs/kueue](https://github.com/kubernetes-sigs/kueue) repository details. See Notary for example: 
<img width="1704" alt="Screenshot 2023-11-22 at 09 29 19" src="https://github.com/notaryproject/notary/assets/29557702/0b9dd1e3-f32b-42c6-adfc-a860ebad347b">

In the website section, add the link to the Kueue website (https://kueue.sigs.k8s.io/). See Notary for example:
<img width="1704" alt="Screenshot 2023-11-22 at 09 30 15" src="https://github.com/notaryproject/notary/assets/29557702/c883c1c3-f9d7-4fcc-ae3c-fadf402d43cd">

Once done, feel free to close this issue as CLOMonitor will recrawl the page and update accordingly.

## Timeline

### 2024-01-26T20:25:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1646#issuecomment-1912652546)

Done.
cc: @alculquicondor 
/close

- 2024-01-26T20:25:55Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1646#issuecomment-1912652631)
- 2024-01-26T20:25:55Z · @k8s-ci-robot closed this (completed)
