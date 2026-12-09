---
kind: issue
number: 5304
title: "[flaky multikueue integration tests]  Ginkgo timed out waiting for all parallel procs to report back"
url: "https://github.com/kubernetes-sigs/kueue/issues/5304"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-20T15:48:28Z
updated: 2025-05-28T08:27:36Z
closed: 2025-05-28T08:27:34Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "mszadkow"]
mentioned: ["irvingmg", "mszadkow", "mykysha", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #5304: [flaky multikueue integration tests]  Ginkgo timed out waiting for all parallel procs to report back

## Description

**What happened**:

failure on periodic job: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-multikueue-main/1924199703738585088

**What you expected to happen**:

no failure

**How to reproduce it (as minimally and precisely as possible)**:

ci

**Anything else we need to know?**:

```

Will run 23 of 23 specs
Running in parallel across 3 processes
Ginkgo timed out waiting for all parallel procs to report back
Test suite: multikueue (./test/integration/multikueue)
This occurs if a parallel process exits before it reports its results to the
Ginkgo CLI.  The CLI will now print out all the stdout/stderr output it's
collected from the running processes.  However you may not see anything useful
in these logs because the individual test processes usually intercept output to
stdout/stderr in order to capture it in the spec reports.
You may want to try rerunning your test suite with
--output-interceptor-mode=none to see additional output here and debug your
suite.
  
Output from proc 1:
Output from proc 2:
Output from proc 3:
** End **Could not open /logs/artifacts/test_integration_multikueue_multikueue-integration.json:
open /logs/artifacts/test_integration_multikueue_multikueue-integration.json: no such file or directory
Could not open /logs/artifacts/test_integration_multikueue_multikueue-junit.xml:
open /logs/artifacts/test_integration_multikueue_multikueue-junit.xml: no such file or directory

```

## Timeline

- 2025-05-20T15:48:30Z · @mimowo labels: added `kind/bug`

### 2025-05-20T15:48:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5304#issuecomment-2894960714)

/kind flake

- 2025-05-20T15:48:37Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-05-23T08:07:14Z · @mimowo referenced in issue [#5315](https://github.com/kubernetes-sigs/kueue/issues/5315)

### 2025-05-23T08:09:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5304#issuecomment-2903633267)

I think what is likely is that there is a rare panic, but it does not get printed due to the bug: https://github.com/kubernetes-sigs/kueue/issues/5315

### 2025-05-23T08:10:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5304#issuecomment-2903634288)

cc @mszadkow @IrvingMg @mykysha @vladikkuzn

- 2025-05-26T06:42:45Z · @mimowo referenced in PR [#5327](https://github.com/kubernetes-sigs/kueue/pull/5327)

### 2025-05-26T14:42:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5304#issuecomment-2909978326)

another recent occurence: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-multikueue-main/1926917691281510400

pity before we merged https://github.com/kubernetes-sigs/kueue/pull/5327

### 2025-05-28T08:11:15Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5304#issuecomment-2915386935)

I think we could close this one, cuz it will be hard to link it to anything that will show up later as flaky.

### 2025-05-28T08:27:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5304#issuecomment-2915433322)

/close
Yes, let's reopen with more details when this re-occurs.

- 2025-05-28T08:27:34Z · @k8s-ci-robot closed this (completed)
- 2025-05-28T08:27:35Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5304#issuecomment-2915433542)
