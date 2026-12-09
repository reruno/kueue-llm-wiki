---
kind: issue
number: 961
title: "MPI job example cannot find /home/mpiuser/.ssh"
url: "https://github.com/kubernetes-sigs/kueue/issues/961"
state: closed
state_reason: completed
author: vsoch
author_association: CONTRIBUTOR
created: 2023-07-07T19:35:57Z
updated: 2023-07-26T17:26:24Z
closed: 2023-07-26T17:26:24Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor", "tenzen-y", "vsoch"]
mentioned: ["tenzen-y", "vsoch"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1008]
reactions: 0
comments: 16
---

# Issue #961: MPI job example cannot find /home/mpiuser/.ssh

## Description

I'm trying to reproduce the example here: https://github.com/kubernetes-sigs/kueue/blob/main/site/static/examples/sample-mpijob.yaml

And first I was doing it from Python, but have reproduced the same applying that YAML file. Basically, it isn't able to find the directory for the .ssh at `/home/mpiuser/.ssh`

```console
Events:
  Type     Reason     Age   From               Message
  ----     ------     ----  ----               -------
  Normal   Scheduled  3s    default-scheduler  Successfully assigned default/pi-launcher-kg2jp to kind-control-plane
  Normal   Pulled     3s    kubelet            Container image "mpioperator/mpi-pi:openmpi" already present on machine
  Warning  Failed     3s    kubelet            Error: cannot find volume "ssh-auth" to mount into container "mpi-launcher"
```
And as a result the launchers seem to terminate and then generate again, ad-infinitum! I am testing using Kind, and perhaps that might be related? Or it could be that a change to the MPI operator is out of sync with the example here. When I can get this working, I have a full example of doing this in Python to contribute here. Thank you!

## Timeline

- 2023-07-07T19:35:57Z · @vsoch labels: added `kind/bug`

### 2023-07-07T19:45:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1625987046)

How did you install the MPI operator?

### 2023-07-07T19:50:09Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1625991034)

Maybe @tenzen-y has some clue

### 2023-07-07T19:51:14Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1625991955)

> How did you install the MPI operator?

I am writing docs for kueue, so I used the latest in development (so it wouldn't present an old version we need to update):

```bash
kubectl apply -f https://raw.githubusercontent.com/kubeflow/mpi-operator/master/deploy/v2beta1/mpi-operator.yaml
```
But that's a good idea - let me try the release instead.

### 2023-07-07T19:51:47Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1625992431)

_When your user docs become true..._

![image](https://github.com/kubernetes-sigs/kueue/assets/814322/22170454-3095-4480-b932-cd47f80a9a9e)

### 2023-07-07T19:55:35Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1625997063)

Ah, didn't seem to make a difference:

```
Events:
  Type     Reason     Age   From               Message
  ----     ------     ----  ----               -------
  Normal   Scheduled  1s    default-scheduler  Successfully assigned default/pi-launcher-rqzwz to kind-control-plane
  Normal   Pulled     1s    kubelet            Container image "mpioperator/mpi-pi:openmpi" already present on machine
  Warning  Failed     1s    kubelet            Error: cannot find volume "ssh-auth" to mount into container "mpi-launcher"
```
Going to look at the mpi-operator source code to see what `ssh-auth` is.

### 2023-07-07T19:59:03Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1626000836)

okay looks like it might be a secret? https://github.com/kubeflow/mpi-operator/blob/0994cfd98407e8a87f7ac7c4c38c277f5a95beff/pkg/controller/mpi_job_controller.go#L1634-L1637

```yaml
$ kubectl describe  secret pi-ssh
Name:         pi-ssh
Namespace:    default
Labels:       app=pi
Annotations:  <none>

Type:  kubernetes.io/ssh-auth

Data
====
ssh-privatekey:  365 bytes
ssh-publickey:   253 bytes
```
I'm jumping into a meeting - will continue investigating and report back.

### 2023-07-07T20:12:31Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1626016707)

Should it be mounted with rw? Why does it need write?

```
    Mounts:
      /etc/mpi from mpi-job-config (rw)
      /home/mpiuser/.ssh from ssh-auth (rw)
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-jq6wr (ro)
```

### 2023-07-08T08:34:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1626915707)

@vsoch I could not reproduce the `Error: cannot find volume "ssh-auth" to mount into container "mpi-launcher"` error...

Can you re-run the following commands in the new cluster?

```shell
$ kubectl apply -f https://raw.githubusercontent.com/kubeflow/mpi-operator/master/deploy/v2beta1/mpi-operator.yaml
$ kubectl apply -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.4.0/manifests.yaml
$ kubectl apply -f https://github.com/kubernetes-sigs/kueue/blob/main/examples/single-clusterqueue-setup.yaml
$ kubectl apply -f https://github.com/kubernetes-sigs/kueue/blob/d40c3b8380ae2ce8314a7d232338261849eef18f/examples/sample-mpijob.yaml
```

### 2023-07-08T08:45:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1626926070)

> Should it be mounted with rw? Why does it need write?
> 
> ```
>     Mounts:
>       /etc/mpi from mpi-job-config (rw)
>       /home/mpiuser/.ssh from ssh-auth (rw)
>       /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-jq6wr (ro)
> ```

IIUC, the launcher container doesn't need the write permission for the ssh-auth, although I have never tried to set the `ro` mode to ssh-auth in the launcher container.

### 2023-07-08T08:45:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1626926344)

>  will continue investigating and report back.

Thanks!

### 2023-07-10T14:07:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1629044931)

@vsoch can you share the launcher pod yaml?

It looks like mpi-operator failed to add the Volume into the Pod spec. Although I don't see how that would happen, unless some webhook is blocking it.

### 2023-07-22T01:04:20Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1646365403)

okay looks like that older config works!

![image](https://github.com/kubernetes-sigs/kueue/assets/814322/ade759e7-74ee-46a2-8563-c3b64c3a24d8)

Now debugging - trying the same setup with the latest sample-mpijob.yaml - also works!

![image](https://github.com/kubernetes-sigs/kueue/assets/814322/dd8fb8af-bd25-4f0e-9075-35cbea749a9d)

Now I'm trying reversing the order of things - creating kueue first:

```bash
kubectl apply -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.4.0/manifests.yaml
# pause here to wait for it to come online
kubectl apply -f https://raw.githubusercontent.com/kubernetes-sigs/kueue/main/site/static/examples/single-clusterqueue-setup.yaml
kubectl apply -f https://raw.githubusercontent.com/kubeflow/mpi-operator/master/deploy/v2beta1/mpi-operator.yaml
kubectl apply -f site/static/examples/sample-mpijob.yaml
```
Ah! That reproduced it! Launcher are created infinitum and the job isn't run. 
```bash
$ kubectl logs pods/pi-
pods/pi-launcher-crhl5  pods/pi-launcher-xf7lv  pods/pi-worker-0        
pods/pi-launcher-smcsf  pods/pi-launcher-xjrlg  pods/pi-worker-1 
```
So this appears to be an order of operations thing - the MPI operator needs to be installed before Kueue. Any ideas why that might be? I'm going to try and reproduce this in Python again too. Worst case we can have a note about that.

- 2023-07-22T01:24:38Z · @vsoch referenced in PR [#1008](https://github.com/kubernetes-sigs/kueue/pull/1008)

### 2023-07-24T08:18:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1647435371)

IIUC, the kueue-manager only launches controllers for CRDs (such as MPIJob) pre-installed in the cluster.

https://github.com/kubernetes-sigs/kueue/blob/b2e8c9d0632c25c75b3ee8dfeecdce2bb6037464/main.go#L323-L334

### 2023-07-24T08:19:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1647436565)

So, we need to install MPIJob CRD before deploying the kueue.

### 2023-07-24T13:53:42Z · @vsoch commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1647963378)

> So, we need to install MPIJob CRD before deploying the kueue.

Yes, exactly! OR tweak the logic so the install is not dependent on the CRD.

### 2023-07-26T14:49:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/961#issuecomment-1651969422)

That's interesting. If Kueue is installed first, my intuition is that MPIJobs are simply skipped by Kueue (they just run without checking quota). Not sure how that would affect actual runtime.

- 2023-07-26T17:26:24Z · @k8s-ci-robot closed this (completed)
