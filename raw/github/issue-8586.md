---
kind: issue
number: 8586
title: "Logging: some logging does not conform to JSON lines format"
url: "https://github.com/kubernetes-sigs/kueue/issues/8586"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-14T12:54:29Z
updated: 2026-07-30T13:53:46Z
closed: 2026-07-30T13:53:46Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: []
participants: ["Dasmat13", "mimowo", "Piyushkhobragade"]
mentioned: ["mimowo", "mwielgus", "pbundyra", "piyushkhobragad", "piyushkhobragade"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13637]
reactions: 0
comments: 13
---

# Issue #8586: Logging: some logging does not conform to JSON lines format

## Description

**What happened**:

Some logging does not conform to JSON format. 

**What you expected to happen**:

I would like all the logging, at least down to V6, to be consistent with JSON formatting.

This is so that we can use standard JSON tooling for parsing. 

**How to reproduce it (as minimally and precisely as possible)**:

What I did I looked at the logs from integration tests at v3, eg: https://storage.googleapis.com/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/2011334372992487424/build-log.txt

Then I found with some scripting problematic lines, examples:

```
2026-01-14T07:18:19.675323116Z	DEBUG	events	recorder/recorder.go:104	Quota reserved in ClusterQueue prod-cq, wait time since queued was 1s; Flavors considered: main: spot-tainted(NoFit;untolerated taint {cloud.provider.com/instance spot-tainted NoSchedule <nil>} in flavor spot-tainted)	{"type": "Normal", "object": {"kind":"Workload","namespace":"core-tl7wn","name":"job-prod-job1-e9458","uid":"61f0e5dc-2adc-43a4-a37b-ab4eaad0d455","apiVersion":"kueue.x-k8s.io/v1beta2","resourceVersion":"831"}, "reason": "QuotaReserved"}
```
However, this is just for v3, we should repeat this experiment for v6.

**Anything else we need to know?**:

This is the python script I used to process the log:

```python
import sys
import re

def process_logs():
    # ^\s* allows for any amount of leading whitespace
    # \d{4}-\d{2}-\d{2} matches the YYYY-MM-DD date format
    date_pattern = re.compile(r"^\s*\d{4}-\d{2}-\d{2}")
    for line in sys.stdin:
        clean_line = line.rstrip()      
        if not clean_line:
            continue
        if not date_pattern.match(clean_line):
            continue
        index = clean_line.find('{')
        
        if index != -1:
            json_payload = clean_line[index:]
            print(json_payload)

if __name__ == "__main__":
    try:
        process_logs()
    except (KeyboardInterrupt, BrokenPipeError):
        sys.stderr.close()
        sys.exit(0)
```
Then I used https://jsonlines.org/validator/ to find examples of invalid JSON lines.

## Timeline

- 2026-01-14T12:54:30Z · @mimowo labels: added `kind/bug`

### 2026-01-14T12:54:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-3749441246)

cc @mwielgus @PBundyra

### 2026-01-14T13:30:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-3749577470)

/priority important-soon

- 2026-01-14T13:30:23Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-15T16:00:41Z · @Piyushkhobragade commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-3755570075)

Hi @mimowo,

Thanks for the detailed report and examples.

I’d like to work on this issue. I’ll start by identifying log statements that mix free text with structured fields and fix them to ensure JSON-lines compliant logging (at least up to v6), based on the CI log examples you shared.

I’ll update here with findings or questions.

### 2026-01-15T16:04:12Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-3755588335)

Awwsome, thank you, please assign yourself to the issue

### 2026-01-15T16:49:48Z · @Piyushkhobragade commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-3755845991)

I found a concrete instance of non-JSON logging in pkg/scheduler/fair_sharing_iterator.go, specifically in logDrsValuesWhenVerbose, where fmt.Sprintf is used to serialize DRS values into strings.

I’m working on fixing this by switching to structured logging fields so the output conforms to JSON lines. I’ll follow the same logging conventions used elsewhere in the project.

- 2026-01-15T17:41:55Z · @Piyushkhobragade referenced in PR [#8617](https://github.com/kubernetes-sigs/kueue/pull/8617)

### 2026-01-15T17:46:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-3756113907)

To get the more or less complete list of such values you may open a PR with logging level at V6, probably here: https://github.com/kubernetes-sigs/kueue/blob/8269991262613c39d6ad96aaeeb182129ee3b4d6/Makefile-test.mk#L24

Then grab the logs from artifacts and analyze similarly as I did

### 2026-01-29T13:30:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-3817709414)

@Piyushkhobragade what is the status for the issue? Were you able to identify more of the problematic logs using v6? I think one idea is to just create PR with increased logs, and look at the artifacts.

- 2026-01-30T02:24:11Z · @Piyushkhobragade referenced in PR [#8880](https://github.com/kubernetes-sigs/kueue/pull/8880)

### 2026-01-30T02:27:56Z · @Piyushkhobragade commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-3821424797)

Hi @mimowo,

Thanks for the follow-up.

I’ve opened an initial PR fixing one concrete instance of non–JSON-lines logging in the scheduler path (cohort-less ClusterQueue case):
https://github.com/kubernetes-sigs/kueue/pull/8880

I’m taking an incremental approach: converting individual problematic log statements to structured logging based on what shows up with V6 verbosity, keeping each PR small and focused.

Next, I’ll continue analyzing V6 integration test artifacts to identify additional cases and follow up with more targeted PRs. Please let me know if you’d prefer a different scope or grouping.

### 2026-04-01T10:36:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-4169134268)

@Piyushkhobragad any progress on that?

### 2026-04-01T11:29:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-4169406954)

@Piyushkhobragade , sorry I made a typo in the GH handle, so sending another message
cc @mwielgus who I think may be interested in the issue

- 2026-04-05T09:09:25Z · @Piyushkhobragade referenced in PR [#10295](https://github.com/kubernetes-sigs/kueue/pull/10295)
- 2026-06-30T12:08:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-4843224850)
- 2026-06-30T12:08:52Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-06-30T12:33:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-4843501252)

/remove-lifecycle stale

- 2026-06-30T12:33:26Z · @kubernetes-prow labels: removed `lifecycle/stale`

### 2026-07-29T16:30:18Z · @Dasmat13 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8586#issuecomment-5120670732)

Hi @mimowo, I'd like to help convert the remaining non-JSON log statements to structured logging at V6. 

I'll run the integration suite at V6 verbosity, identify non-conforming lines, and open a PR with the fixes!

- 2026-07-29T18:13:43Z · @Dasmat13 referenced in PR [#13637](https://github.com/kubernetes-sigs/kueue/pull/13637)
- 2026-07-30T13:53:46Z · @kubernetes-prow closed this (completed)
