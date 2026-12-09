---
name: Errata (wrong or stale fact)
about: Report one wrong or stale fact in the wiki, with proof from the Kueue code.
title: "[errata] wiki/<page>.md: <short summary>"
labels: bug
---

<!--
Report one wrong fact in each report. The code on Kueue main is the truth:
if a KEP or a PR description disagrees with the code, the code wins.
-->

## Page

`wiki/<page>.md`, line <n>, at wiki commit <commit>.

## What is wrong

Quote the wrong text exactly:

> <the text from the page>

## Proof

Tell why the text is wrong. Link the code at a fixed commit, for example
`https://github.com/kubernetes-sigs/kueue/blob/<commit>/<path>#L<n>`, and quote
the lines that show it. A merged PR or a test can also be proof.

```go
<the lines of code>
```

## Correct information

Give the text that must replace the wrong text, with its sources. If you are
not sure of the correct fact, say so.

## Found during

Optional. Tell what you did when you found the error, for example a review of a
Kueue PR.
