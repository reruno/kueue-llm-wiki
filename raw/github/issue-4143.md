---
kind: issue
number: 4143
title: "Kueue helm charts 0.8.X (0.8.3 0.8.2 0.8.1 0.8.0) have been deleted from registry"
url: "https://github.com/kubernetes-sigs/kueue/issues/4143"
state: closed
state_reason: completed
author: mtparet
author_association: CONTRIBUTOR
created: 2025-02-04T09:04:41Z
updated: 2025-02-25T16:50:15Z
closed: 2025-02-21T18:56:24Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo", "tenzen-y"]
participants: ["mimowo", "mtparet", "tenzen-y"]
mentioned: ["mimowo", "mtparet", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 24
---

# Issue #4143: Kueue helm charts 0.8.X (0.8.3 0.8.2 0.8.1 0.8.0) have been deleted from registry

## Description

**What happened**:

v0.8.x images disappeared from container registry.

```
$ docker pull us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.8.3
Error response from daemon: manifest for us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.8.3 not found: manifest unknown: Failed to fetch "v0.8.3"
```

```
$ docker pull us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.10.1
v0.10.1: Pulling from k8s-staging-images/kueue/kueue
688513194d7a: Pull complete
bfb59b82a9b6: Pull complete
efa9d1d5d3a2: Pull complete
a62778643d56: Pull complete
7c12895b777b: Pull complete
3214acf345c0: Pull complete
5664b15f108b: Pull complete
0bab15eea81d: Pull complete
4aa0ea1413d3: Pull complete
da7816fa955e: Pull complete
9aee425378d2: Pull complete
905a5f508b4e: Pull complete
Digest: sha256:60f813c1ba2fd1b94d2345957e7690b61bc716f5725d20bb08ac4239cd9433a8
Status: Downloaded newer image for us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.10.1
us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.10.1
```

## Timeline

- 2025-02-04T09:04:41Z · @mtparet labels: added `kind/bug`
- 2025-02-04T09:04:51Z · @mtparet changed the title from "Kueue image 0.8.X (0.8.3 0.8.2 0.8.1 0.8.0) have been deleted from registry"

### 2025-02-04T10:32:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2633498235)

The released image is published to registry.k8s.io/kueue/kueue. So, could you try `registry.k8s.io/kueue/kueue:v0.8.3`?

### 2025-02-04T10:32:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2633498727)

/remove-kind bug
/kind support

- 2025-02-04T10:32:39Z · @k8s-ci-robot labels: added `kind/support`; removed `kind/bug`

### 2025-02-04T14:48:16Z · @mtparet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2634204196)

Good know because the helm chart is pointing to it https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/values.yaml#L19

### 2025-02-04T14:53:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2634218093)

> Good know because the helm chart is pointing to it https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/values.yaml#L19

Here, we have released Chart, and then it uses the released image registry: 
- https://github.com/kubernetes-sigs/kueue/releases/tag/v0.8.3
- https://github.com/kubernetes-sigs/kueue/releases/download/v0.8.3/kueue-chart-v0.8.3.tgz

### 2025-02-04T14:54:31Z · @mtparet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2634222314)

Thank you !

- 2025-02-04T14:54:50Z · @mtparet closed this (completed)
- 2025-02-04T16:04:16Z · @mtparet reopened this

### 2025-02-04T16:05:19Z · @mtparet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2634417730)

There is the same issue at the helm chart layer https://github.com/kubernetes-sigs/kueue/tree/main/charts/kueue#install-chart-using-helm-v30 

It indicates  `helm install kueue oci://us-central1-docker.pkg.dev/k8s-staging-images/charts/kueue --version="v0.10.1"` 

but for 0.8.3 it does not exist anymore, do you have any published version to registry.k8s.io too ?

### 2025-02-05T10:28:54Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2636337238)

Good point, we don't publish charts into `registry.k8s.io` which makes them disappear after 90 days. I guess we could extend the docs to show how to use the tgz helm charts for that. 

Also, in a longer run we could consider "promoting" the charts to `registry.k8s.io` as we do it for images, but it requires a but of research. Here is an example how we promote an image: https://github.com/kubernetes/k8s.io/pull/7696. Not sure the same method would work for charts, probably not

### 2025-02-05T12:56:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2636786596)

> Good point, we don't publish charts into `registry.k8s.io` which makes them disappear after 90 days. I guess we could extend the docs to show how to use the tgz helm charts for that.
> 
> Also, in a longer run we could consider "promoting" the charts to `registry.k8s.io` as we do it for images, but it requires a but of research. Here is an example how we promote an image: [kubernetes/k8s.io#7696](https://github.com/kubernetes/k8s.io/pull/7696). Not sure the same method would work for charts, probably not

That sounds reasonable. I'm wondering if we can install chart with `helm install kueue https://github.com/kubernetes-sigs/kueue/releases/download/v0.8.3/kueue-chart-v0.8.3.tgz`.

@mtparet Could you check it? If this works fine, we can mention it in our documentations.

### 2025-02-05T16:33:19Z · @mtparet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2637434191)

We are using fluxcd and it does not seems supporting referencing directly a version .tgz https://fluxcd.io/flux/components/source/helmrepositories/

### 2025-02-06T07:42:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2639055989)

/retitle Kueue helm charts 0.8.X (0.8.3 0.8.2 0.8.1 0.8.0) have been deleted from registry

Proposal, to scope the remaining issue clearly by title, WDYT @mtparet ?

- 2025-02-06T07:42:27Z · @k8s-ci-robot changed the title from "Kueue images 0.8.X (0.8.3 0.8.2 0.8.1 0.8.0) have been deleted from registry"

### 2025-02-06T08:13:45Z · @mtparet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2639116194)

Thanks, that's the real issue at the end (images are ok when properly registry is used)

### 2025-02-08T16:25:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2645820633)

/remove-kind support
/kind feature

We need to investigate how we can register the Helm Chart OCI image as a persistent one.

- 2025-02-08T16:25:39Z · @k8s-ci-robot labels: added `kind/feature`; removed `kind/support`

### 2025-02-18T09:01:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2664997801)

Asked on slack k8s-infra channel: https://kubernetes.slack.com/archives/CCK68P2Q2/p1739869280030129, let's see what is the recommendation.

- 2025-02-19T10:28:28Z · @mimowo referenced in PR [#4312](https://github.com/kubernetes-sigs/kueue/pull/4312)
- 2025-02-19T13:19:03Z · @mimowo referenced in issue [#4318](https://github.com/kubernetes-sigs/kueue/issues/4318)

### 2025-02-21T12:02:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2674372344)

> Asked on slack k8s-infra channel: https://kubernetes.slack.com/archives/CCK68P2Q2/p1739869280030129, let's see what is the recommendation.

We discussed which solutions we should take based on https://docs.google.com/document/d/1xa2me_O0N5sHMD_np9ztr2O9GL3uX1yKBgDcApDqV_8/.

In conclusion, we decided to take the `Model1` to provide complete compatibility for Helm.
Thank you for this great investigation, @mimowo !

### 2025-02-21T12:32:19Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2674437040)

Promotion Hashes are the following:

- v0.8.4: This has already been removed

- v0.9.3: https://console.cloud.google.com/artifacts/docker/k8s-staging-images/us-central1/charts/kueue/sha256:577b280e31a978a82d82da097c236b8ec4ae8323f1c3bfcc06d25eed45d0d874?inv=1&invt=AbqKYQ

```shell
$ git log --oneline --no-abbrev-commit 
269534b66ad20657c852ee4756721586653b59cc (HEAD, tag: v0.9.3) Prepare v0.9.3 (#4010)
```

- v0.10.1: https://console.cloud.google.com/artifacts/docker/k8s-staging-images/us-central1/charts/kueue/sha256:56acd0d3805fee0ec8f071e0dfa41b926d4e5b6f5cf60436ffa42300f6dc17d5?inv=1&invt=AbqKYQ

```shell
$ git log --oneline --no-abbrev-commit 
404a0cd659b2331b232cf5ddf93a1b67d5cc146c (HEAD, tag: v0.10.1) Prepare release v0.10.1 (#4011)
````

- 2025-02-21T13:13:14Z · @tenzen-y referenced in kubernetes/k8s.io PR [#7817](https://github.com/kubernetes/k8s.io/pull/7817)
- 2025-02-21T13:28:30Z · @tenzen-y referenced in PR [#4347](https://github.com/kubernetes-sigs/kueue/pull/4347)

### 2025-02-21T17:13:00Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2675110982)

I verified the released images work fine in the following. @mtparet Could you verify if these work fine as well?

- v0.9.3

```shell
$ helm install kueue oci://registry.k8s.io/charts/kueue --version=v0.9.3 --namespace kueue-system
Pulled: registry.k8s.io/charts/kueue:v0.9.3
Digest: sha256:577b280e31a978a82d82da097c236b8ec4ae8323f1c3bfcc06d25eed45d0d874
NAME: kueue
LAST DEPLOYED: Sat Feb 22 02:11:04 2025
NAMESPACE: kueue-system
STATUS: deployed
REVISION: 1
TEST SUITE: None
```

- v0.10.1

```shell
$ helm install kueue oci://registry.k8s.io/charts/kueue --version=v0.10.1 --namespace kueue-system
Pulled: registry.k8s.io/charts/kueue:v0.10.1
Digest: sha256:56acd0d3805fee0ec8f071e0dfa41b926d4e5b6f5cf60436ffa42300f6dc17d5
NAME: kueue
LAST DEPLOYED: Sat Feb 22 02:08:29 2025
NAMESPACE: kueue-system
STATUS: deployed
REVISION: 1
TEST SUITE: None
```

### 2025-02-21T17:20:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2675126473)

/assign @mimowo @tenzen-y

- 2025-02-21T17:20:12Z · @k8s-ci-robot assigned @mimowo
- 2025-02-21T17:20:12Z · @k8s-ci-robot assigned @tenzen-y

### 2025-02-21T17:27:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2675140174)

The remaining work:
- update the README for the installation of Kueue from Helm
- update the release steps with the step to promote the 
- (optional) but I think would be nice: apply for ownership of the charts folder with images in kubernetes/k8s.io. The k8s infra team seemed ok with giving that ownership.

Then, I would close

### 2025-02-21T17:32:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2675149738)

> update the README for the installation of Kueue from Helm

I would add Helm installation to the documentation instead of README since we want to keep minimized README.
We pointed the installation guide: https://github.com/kubernetes-sigs/kueue?tab=readme-ov-file#installation

### 2025-02-21T17:33:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2675160256)

> I would add Helm installation to the documentation instead of README since we want to keep minimized README.

sgtm

- 2025-02-21T17:54:15Z · @tenzen-y referenced in PR [#4351](https://github.com/kubernetes-sigs/kueue/pull/4351)
- 2025-02-21T18:39:52Z · @tenzen-y referenced in PR [#4353](https://github.com/kubernetes-sigs/kueue/pull/4353)
- 2025-02-21T18:45:03Z · @tenzen-y referenced in kubernetes/k8s.io PR [#7818](https://github.com/kubernetes/k8s.io/pull/7818)

### 2025-02-21T18:56:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2675313969)

> The remaining work:
> 
> * update the README for the installation of Kueue from Helm
> * update the release steps with the step to promote the
> * (optional) but I think would be nice: apply for ownership of the charts folder with images in kubernetes/k8s.io. The k8s infra team seemed ok with giving that ownership.
> 
> Then, I would close

I think all including optional task done.
/close

@mtparet If you face different / same issue, feel free to open issues. Thank you for reporting this problems!

- 2025-02-21T18:56:24Z · @k8s-ci-robot closed this (completed)
- 2025-02-21T18:56:25Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2675314166)
- 2025-02-22T13:59:56Z · @tenzen-y referenced in kubernetes-sigs/jobset issue [#790](https://github.com/kubernetes-sigs/jobset/issues/790)

### 2025-02-25T16:45:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2682626152)

> I verified the released images work fine in the following. [@mtparet](https://github.com/mtparet) Could you verify if these work fine as well?
> 
> * v0.9.3
> 
> $ helm install kueue oci://registry.k8s.io/charts/kueue --version=v0.9.3 --namespace kueue-system
> Pulled: registry.k8s.io/charts/kueue:v0.9.3
> Digest: sha256:577b280e31a978a82d82da097c236b8ec4ae8323f1c3bfcc06d25eed45d0d874
> NAME: kueue
> LAST DEPLOYED: Sat Feb 22 02:11:04 2025
> NAMESPACE: kueue-system
> STATUS: deployed
> REVISION: 1
> TEST SUITE: None
> * v0.10.1
> 
> $ helm install kueue oci://registry.k8s.io/charts/kueue --version=v0.10.1 --namespace kueue-system
> Pulled: registry.k8s.io/charts/kueue:v0.10.1
> Digest: sha256:56acd0d3805fee0ec8f071e0dfa41b926d4e5b6f5cf60436ffa42300f6dc17d5
> NAME: kueue
> LAST DEPLOYED: Sat Feb 22 02:08:29 2025
> NAMESPACE: kueue-system
> STATUS: deployed
> REVISION: 1
> TEST SUITE: None

We see a slight problem in this previous release process only for v0.9.3 and v0.10.1.
The helm chart image is appropriately promoted to registry.k8s.io/charts/kueue and persistence. However, the persistence helm chart (`registry.k8s.io/charts/kueue`) is using staging image (`us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue`) and we can not re-release the same OCI image based on infrastructure specification.

So, we highly recommend to replace kueue-controller-manager image with promoted image (`registry.k8s.io/kueue/kueue`) by your values.yaml.

cc: @mimowo

### 2025-02-25T16:50:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4143#issuecomment-2682640590)

We also released 0.9.4 and 0.10.2 already which don't have the issue, so we recommend to start using new latest patch releases.
