---
kind: issue
number: 5773
title: "`do-not-merge/invalid-commit-message` appears when creating a bump PR for dependencies with an @ prefix"
url: "https://github.com/kubernetes-sigs/kueue/issues/5773"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-06-25T15:21:02Z
updated: 2026-02-27T14:39:28Z
closed: 2026-02-27T14:39:27Z
labels: ["kind/bug"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["gabesaba", "mbobrovskyi", "mimowo", "mszadkow", "tenzen-y", "vladikkuzn", "with"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7310]
reactions: 0
comments: 30
---

# Issue #5773: `do-not-merge/invalid-commit-message` appears when creating a bump PR for dependencies with an @ prefix

## Description

**What happened**:
We need to manually create PRs for dependencies with an `@` prefix – such as `@mui/material` or `@vitejs/plugin-react` – because Prow adds the `do-not-merge/invalid-commit-message` label to PRs that contain `@` in the description.

**What you expected to happen**:
Don't add `do-not-merge/invalid-commit-message` label for Dependabot PRs.

**How to reproduce it (as minimally and precisely as possible)**:
It is creating automatically by Dependabot. For example https://github.com/kubernetes-sigs/kueue/pull/5767.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-06-25T15:21:03Z · @mbobrovskyi labels: added `kind/bug`

### 2025-06-25T15:21:31Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3005184510)

cc @tenzen-y @mimowo

### 2025-06-25T15:24:35Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3005194052)

I also tried updating the commit automatically using a GitHub Action (https://github.com/mbobrovskyi/kueue/pull/29/commits/41b41ddf796e7320fb2ce4afa1255b7d9f007341), but Dependabot closes the PR after a force push.

### 2025-06-30T12:20:41Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3018944659)

One more times https://github.com/kubernetes-sigs/kueue/pull/5808.

### 2025-06-30T12:28:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3018967583)

would it need to be fixed in kueue repo or outside? Do you know where is the code rejecting commit messages with @?

### 2025-06-30T12:36:49Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3018991276)

It looks like the Prow bot adds the label when it detects an `@` symbol in the commit message. However, I'm not sure how to configure Dependabot to avoid including `@` in its commit messages.

### 2025-06-30T12:55:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3019048048)

Yeah, so it seems like 3 ways:
1. fix PRow not to validate it
2. configure dwpendabot to allow not doing this
3. use a GH action to override the commit message, go example replace all @with \@ or even with another char.

I think 1. would be the long term solution, it seems like an unnecesaary validation in prow. Short term im ok with 3

### 2025-06-30T13:07:00Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3019085250)

> use a GH action to override the commit message, go example replace all @with @ or even with another char.

I tried updating the commit and change @ with some other chart automatically using a GitHub Action (https://github.com/mbobrovskyi/kueue/commit/41b41ddf796e7320fb2ce4afa1255b7d9f007341), but Dependabot closes the PR after a force push. :(

- 2025-09-09T07:50:35Z · @mimowo referenced in dependabot/dependabot-core issue [#13042](https://github.com/dependabot/dependabot-core/issues/13042)

### 2025-09-09T07:51:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3269375160)

I have opened the issue for dependabot: https://github.com/dependabot/dependabot-core/issues/13042

cc @mbobrovskyi @tenzen-y

- 2025-09-17T06:04:19Z · @copilot-swe-agent referenced in KravMaguy/kuberep PR [#1](https://github.com/KravMaguy/kuberep/pull/1)

### 2025-10-08T11:23:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3381066290)

It seems the issue in dependabot isn't moving forward, and even if it was it would require engineering time + time to sink.

So, as an alternative I would like to consider the [renovate](https://github.com/apps/renovate) app with the dependency bot, similar to dependabot. For start we would just do it for the frontend dependencies [here](https://github.com/kubernetes-sigs/kueue/blob/main/.github/dependabot.yml#L87-L115). If we like it we could replace dependabot completely, but this is not needed now.

So, the renovate offers tweaking the commit message to remove special characters already, most conviniently just using `{{{depNameSanitized}}}` placeholder, see [here](https://docs.renovatebot.com/templates/#other-available-fields).

Wdyt @tenzen-y @gabesaba ? I think this is worth a shot, because each frontend dependency now requires a manual PR which is not maintainable.

### 2025-10-08T12:42:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3381335068)

> It seems the issue in dependabot isn't moving forward, and even if it was it would require engineering time + time to sink.
> 
> So, as an alternative I would like to consider the [renovate](https://github.com/apps/renovate) app with the dependency bot, similar to dependabot. For start we would just do it for the frontend dependencies [here](https://github.com/kubernetes-sigs/kueue/blob/main/.github/dependabot.yml#L87-L115). If we like it we could replace dependabot completely, but this is not needed now.
> 
> So, the renovate offers tweaking the commit message to remove special characters already, most conviniently just using `{{{depNameSanitized}}}` placeholder, see [here](https://docs.renovatebot.com/templates/#other-available-fields).
> 
> Wdyt [@tenzen-y](https://github.com/tenzen-y) [@gabesaba](https://github.com/gabesaba) ? I think this is worth a shot, because each frontend dependency now requires a manual PR which is not maintainable.

SGTM, let's migrate the frontend component's dependencies management to renovate.

### 2025-10-08T14:07:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3381723492)

We may learn for cilium, here is an example [PR](https://github.com/cilium/tetragon/pull/4148) but the bot there.

- 2025-10-10T10:53:11Z · @mimowo referenced in PR [#7179](https://github.com/kubernetes-sigs/kueue/pull/7179)

### 2025-10-14T19:01:02Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3403201526)

/assign

- 2025-10-14T19:01:04Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-10-17T09:02:43Z · @vladikkuzn referenced in PR [#7310](https://github.com/kubernetes-sigs/kueue/pull/7310)

### 2025-10-17T11:21:29Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3415073405)

Not to self-host renovate as it's done in [cilium/tetragon](https://github.com/cilium/tetragon), somebody should approve [installation of renovate](https://github.com/apps/renovate) to the kueue repo(I've already requested)
@mimowo can you help with this?

### 2025-11-10T15:43:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3512496358)

> Not to self-host renovate as it's done in [cilium/tetragon](https://github.com/cilium/tetragon), somebody should approve [installation of renovate](https://github.com/apps/renovate) to the kueue repo(I've already requested) [@mimowo](https://github.com/mimowo) can you help with this?

It seems that the installation of Renovate is managed by kuberenestes-sigs organization level. So, even I or @mimowo can not approve the request. We might need to contact with GitHub organization admins.

### 2025-11-10T16:08:15Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3512611894)

Before reaching out to GitHub organisation admins let me first test it locally, maybe we won't need that access
/hold

### 2025-11-10T16:10:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3512619469)

> Before reaching out to GitHub organisation admins let me first test it locally, maybe we won't need that access /hold

SGTM, thanks

### 2025-11-12T07:24:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3520412807)

> Not to self-host renovate as it's done in [cilium/tetragon](https://github.com/cilium/tetragon), somebody should approve [installation of renovate](https://github.com/apps/renovate) to the kueue repo(I've already requested)

How is it self-hosted there? Can you share links to the relevant places in code we would need to adjust?

> It seems that the installation of Renovate is managed by kuberenestes-sigs organization level. So, even I or @mimowo can not approve the request. We might need to contact with GitHub organization admins.

Do you know @tenzen-y who would that be? Maybe we could contact on slack?

- 2025-11-17T09:58:35Z · @mimowo referenced in PR [#7695](https://github.com/kubernetes-sigs/kueue/pull/7695)

### 2025-11-19T16:37:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3553666366)

> > It seems that the installation of Renovate is managed by kuberenestes-sigs organization level. So, even I or @mimowo can not approve the request. We might need to contact with GitHub organization admins.
>
>Do you know @tenzen-y who would that be? Maybe we could contact on slack?

@mszadkow already has posted that in sig-docs, and it will be addressed. Thanks @mszadkow !

### 2025-11-19T16:37:32Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3553668785)

> > > It seems that the installation of Renovate is managed by kuberenestes-sigs organization level. So, even I or [@mimowo](https://github.com/mimowo) can not approve the request. We might need to contact with GitHub organization admins.
> > 
> > 
> > Do you know [@tenzen-y](https://github.com/tenzen-y) who would that be? Maybe we could contact on slack?
> 
> [@mszadkow](https://github.com/mszadkow) already has posted that in sig-docs, and it will be addressed. Thanks [@mszadkow](https://github.com/mszadkow) !

https://kubernetes.slack.com/archives/C1J0BPD2M/p1763108044690619

> Natali
>   [Friday at 10:34 PM](https://kubernetes.slack.com/archives/C1J0BPD2M/p1763127260230379?thread_ts=1763108044.690619&cid=C1J0BPD2M)
> us as SIG Docs leaders are currently at KubeCon in Atlanta, but we can check in on this later this weekend or early next week!

- 2025-11-25T10:42:52Z · @k8s-ci-robot closed this (completed)

### 2025-11-25T10:52:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3575019265)

/reopen
Let me reopen until we have confirmation that it works - first PRs opened by the bot

- 2025-11-25T10:52:44Z · @k8s-ci-robot reopened this
- 2025-11-25T10:52:45Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3575019638)
- 2025-11-25T13:59:29Z · @vladikkuzn referenced in PR [#7887](https://github.com/kubernetes-sigs/kueue/pull/7887)
- 2025-11-27T11:46:36Z · @vladikkuzn referenced in issue [#7904](https://github.com/kubernetes-sigs/kueue/issues/7904)

### 2025-12-05T08:11:16Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3615742041)

The transition to renovate is taking too long and we cannot risk releasing 0.16 with outdated dependencies. 

So I propose for short term to revert https://github.com/kubernetes-sigs/kueue/pull/7887 and investigate deeper the options:
1. return to renovate but do it prepared - guidence from k8s infra folks and fixing of permissions. I think someone with appropriate permissions in kubernetes-sigs can only install it - I wasn't able to install, just sent request to install
2. investigate deeper self-hosted renovate (I need summary how much code / summary / maintanance is there)
3. work on updating dependabot community to sanitize commit messages as proposed in https://github.com/dependabot/dependabot-core/issues/13042
4. working with the k8s community on prow bot to configure it so that it accepts "@" - I have no idea if this validation is still needed, maybe it is just legacy. We can ask on slack (I would love to explore it more)

### 2025-12-05T08:13:36Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3615748287)

@vladikkuzn could you please revert it?

### 2025-12-05T18:02:08Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3617935479)

Looks like Renovate’s GitHub App tried to open the PR from a branch inside kubernetes-sigs/kueue, but repo only allows PRs from forks. When Renovate can’t push a branch to the upstream repo, GitHub returns integration-unauthorized, so the branch (and therefore the PR) creation fails.
Two options to fix it:
- [Configure Renovate to use a fork](https://docs.renovatebot.com/getting-started/running/#forking-renovate-app). That makes Renovate push the update branch to its own fork and open the PR from there. Also we would need to set:
[forkToken](https://docs.renovatebot.com/self-hosted-configuration/#forktoken)
[forkOrg](https://docs.renovatebot.com/self-hosted-configuration/#forkorg)
[forkCreation](https://docs.renovatebot.com/self-hosted-configuration/#forkcreation) 
[Reference](https://github.com/renovatebot/renovate/discussions/39263)
- Alternatively, give the Renovate bot a personal access token or account that actually has push permissions to the main repo—though this typically isn’t allowed in projects that enforce fork-only PRs. (insecure)

### 2025-12-05T18:29:13Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3618041164)

We would need to do (1.) - we don't use private acoounts for sigs projects.

However, in this case we need to still install the Forking Renovate. I can try to request that, but typically it would probably need to be installed with someone with more permissions than me. Let me try. 

EDIT:nah it seems to still correlating my private account with the request, so I don't think this is the right path. I think this is should rather be installed by someone in managing GH for sigs projects.

- 2025-12-05T19:56:23Z · @vladikkuzn referenced in PR [#8106](https://github.com/kubernetes-sigs/kueue/pull/8106)

### 2026-02-23T08:52:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3943439228)

@vladikkuzn is this still an issue? I seem to remember last month some PR with frontend library getting merged. Not sure if this was an exception. Worth re-checking.

### 2026-02-23T09:43:12Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3943672728)

I don't think so, it's fixed know, probably on prow side

### 2026-02-23T09:54:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3943728753)

Let's try to open a PR which contains "@" or "#" in the commit message to re-test.

### 2026-02-27T14:39:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3973300859)

/close
I can see this is already not a problem based on this PR: https://github.com/kubernetes-sigs/kueue/pull/9558

Probably the robot got modified at the k8s side.

- 2026-02-27T14:39:27Z · @k8s-ci-robot closed this (completed)
- 2026-02-27T14:39:28Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5773#issuecomment-3973301304)
