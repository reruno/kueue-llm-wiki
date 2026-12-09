---
kind: issue
number: 7023
title: "Introduce a helper for asserting events to reduce code duplication"
url: "https://github.com/kubernetes-sigs/kueue/issues/7023"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-26T11:41:18Z
updated: 2026-01-12T18:12:12Z
closed: 2026-01-12T18:12:12Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "olekzabl", "PBundyra", "vladikkuzn"]
mentioned: ["olekzabl", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8549, 8710]
reactions: 0
comments: 8
---

# Issue #7023: Introduce a helper for asserting events to reduce code duplication

## Description

**What would you like to be cleaned**:

I would like to introduce a helper which allows to encapsulate this pattern ([example](https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go#L347-L353)):

```golang
ok, err := testing.HasEventAppeared(ctx, k8sClient, corev1.Event{
	Reason:  "AdmissionCheckRejected",
	Type:    corev1.EventTypeWarning,
	Message: fmt.Sprintf("Deactivating workload because AdmissionCheck for %v was Rejected: ", ac.Name),
})
g.Expect(err).NotTo(gomega.HaveOccurred())
g.Expect(ok).To(gomega.BeTrue())
```
This repeats many times where we need to repeat the last to lines.

I expect another helper util.VerifyEventAppeared (or util.ExpectEventAppeared)  which would enapsulate the gomega checks.

**Why is this needed**:

Reduce code duplication for common patterns

## Timeline

- 2025-09-26T11:41:20Z · @mimowo labels: added `kind/cleanup`

### 2025-09-26T11:41:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7023#issuecomment-3338274444)

cc @PBundyra @olekzabl

### 2025-09-26T21:50:57Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7023#issuecomment-3340620738)

AFAIU the Gomega docs [encourage](https://onsi.github.io/gomega/#handling-errors) to rewrite this as:

```go
g.Expect(testing.HasEventAppeared(ctx, k8sClient, corev1.Event{
	Reason:  "AdmissionCheckRejected",
	Type:    corev1.EventTypeWarning,
	Message: fmt.Sprintf("Deactivating workload because AdmissionCheck for %v was Rejected: ", ac.Name),
})).To(gomega.BeTrue())
```

This checks if `err != nil` (which seems equivalent to the original code as long as the tested method returns `X, error`).

Though it can be considered less readable (in that it packs a longer expression into a function call arg). \
One way around that would be:

```go
event := corev1.Event{
	Reason:  "AdmissionCheckRejected",
	Type:    corev1.EventTypeWarning,
	Message: fmt.Sprintf("Deactivating workload because AdmissionCheck for %v was Rejected: ", ac.Name),
}
g.Expect(testing.HasEventAppeared(ctx, k8sClient, event)).To(gomega.BeTrue())
```

WDYT?

### 2025-10-07T08:02:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7023#issuecomment-3375656643)

I'm ok with both approaches. The relevant question is what do you do with `error`? I don't like silencing the errors and returning false in that case.

So, my proposal was to basically encapsulate the existing code in another helper function which would do the gomega checks.

### 2025-10-07T11:18:18Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7023#issuecomment-3376439401)

> I don't like silencing the errors and returning false in that case.

Oh, I don't think it's silencing. It's rather just that
```
g.Expect(ok, err).To(gomega.BeTrue())
```
is equivalent to
```
g.Expect(ok).To(gomega.BeTrue())
g.Expect(err).NotTo(gomega.HaveOccurred())
```

I just checked it in practice. \
Putting `false, fmt.Errorf("fake error")` into that produced
```
  Unexpected error: fake error
      <*errors.errorString | 0xc000e20c70>: 
      fake error
      {s: "fake error"}
```
in both variants.

### 2025-10-07T12:17:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7023#issuecomment-3376630826)

Ok, I just didn't see `g.Expect(ok, err).To(gomega.BeTrue())` as part of the proposal. I think at this point it might be simpler to just submit a PR

- 2025-10-10T10:50:54Z · @mimowo referenced in PR [#6408](https://github.com/kubernetes-sigs/kueue/pull/6408)
- 2026-01-05T12:24:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7023#issuecomment-3710217435)
- 2026-01-05T12:24:16Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-08T10:30:23Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7023#issuecomment-3723225034)

/remove-lifecycle stale

- 2026-01-08T10:30:25Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-12T16:38:46Z · @vladikkuzn referenced in PR [#8549](https://github.com/kubernetes-sigs/kueue/pull/8549)

### 2026-01-12T16:38:59Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7023#issuecomment-3739466314)

/assign

- 2026-01-12T16:39:02Z · @k8s-ci-robot assigned @vladikkuzn
- 2026-01-12T18:12:12Z · @k8s-ci-robot closed this (completed)
- 2026-01-21T03:27:12Z · @vladikkuzn referenced in PR [#8710](https://github.com/kubernetes-sigs/kueue/pull/8710)
