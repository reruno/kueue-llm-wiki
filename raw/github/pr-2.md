---
kind: pr
number: 2
title: "Add kueue scheduler and job-controller"
url: "https://github.com/kubernetes-sigs/kueue/pull/2"
state: merged
draft: false
author: alculquicondor
author_association: MEMBER
created: 2022-02-17T21:58:20Z
updated: 2022-02-17T22:03:04Z
closed: 2022-02-17T22:03:04Z
merged: 2022-02-17T22:03:04Z
merged_by: "k8s-ci-robot"
base: main
head: merged
head_sha: "ec9b75eaadb5c78dab919d8ea6055d33b2eb09a2"
merge_commit: "aa4c6e7489ea554a5626c7df1eeb3c90cf8bba2b"
labels: ["lgtm", "size/XXL", "approved", "cncf-cla: yes"]
milestone: null
assignees: ["ahg-g"]
requested_reviewers: ["ahg-g"]
participants: ["ahg-g", "alculquicondor"]
mentioned: ["ahg-g"]
closes: []
review_threads: 0
unresolved_threads: 0
changed_files: 73
additions: 16131
deletions: 1
comments: 3
---

# PR #2: Add kueue scheduler and job-controller

## Description

Implemented:

- Basic FIFO queueing
- Borrowing from unused capacity in the cohort
- Resource flavor flexibility
- Integration with batch/v1.Job

See [bit.ly/kueue-controller-design](https://bit.ly/kueue-controller-design) for an overview of the design, although not all the features described there are implemented. Notable features missing:
- Job suspension
- Flavor matching (via node affinity)
- Job priorities

## Changed files (73, +16131/-1)

- `.dockerignore` (+4/-0)
- `.gitignore` (+26/-0)
- `Dockerfile` (+28/-0)
- `LICENSE` (+1/-1)
- `Makefile` (+130/-0)
- `PROJECT` (+34/-0)
- `README.md` (+16/-0)
- `api/v1alpha1/capacity_types.go` (+265/-0)
- `api/v1alpha1/groupversion_info.go` (+36/-0)
- `api/v1alpha1/queue_types.go` (+60/-0)
- `api/v1alpha1/queuedworkload_types.go` (+160/-0)
- `api/v1alpha1/zz_generated.deepcopy.go` (+440/-0)
- `config/crd/bases/kueue.x-k8s.io_capacities.yaml` (+237/-0)
- `config/crd/bases/kueue.x-k8s.io_queuedworkloads.yaml` (+7359/-0)
- `config/crd/bases/kueue.x-k8s.io_queues.yaml` (+56/-0)
- `config/crd/kustomization.yaml` (+27/-0)
- `config/crd/kustomizeconfig.yaml` (+19/-0)
- `config/crd/patches/cainjection_in_capacities.yaml` (+7/-0)
- `config/crd/patches/cainjection_in_queuedworkloads.yaml` (+7/-0)
- `config/crd/patches/cainjection_in_queues.yaml` (+7/-0)
- `config/crd/patches/webhook_in_capacities.yaml` (+17/-0)
- `config/crd/patches/webhook_in_queuedworkloads.yaml` (+16/-0)
- `config/crd/patches/webhook_in_queues.yaml` (+16/-0)
- `config/default/kustomization.yaml` (+74/-0)
- `config/default/manager_auth_proxy_patch.yaml` (+28/-0)
- `config/default/manager_config_patch.yaml` (+20/-0)
- `config/manager/controller_manager_config.yaml` (+11/-0)
- `config/manager/kustomization.yaml` (+16/-0)
- `config/manager/manager.yaml` (+61/-0)
- `config/prometheus/kustomization.yaml` (+2/-0)
- `config/prometheus/monitor.yaml` (+20/-0)
- `config/rbac/auth_proxy_client_clusterrole.yaml` (+9/-0)
- `config/rbac/auth_proxy_role.yaml` (+17/-0)
- `config/rbac/auth_proxy_role_binding.yaml` (+12/-0)
- `config/rbac/auth_proxy_service.yaml` (+15/-0)
- `config/rbac/capacity_editor_role.yaml` (+24/-0)
- `config/rbac/capacity_viewer_role.yaml` (+21/-0)
- `config/rbac/kustomization.yaml` (+18/-0)
- `config/rbac/leader_election_role.yaml` (+37/-0)
- `config/rbac/leader_election_role_binding.yaml` (+12/-0)
- `config/rbac/queue_editor_role.yaml` (+24/-0)
- `config/rbac/queue_viewer_role.yaml` (+20/-0)
- `config/rbac/queuedworkload_editor_role.yaml` (+24/-0)
- `config/rbac/queuedworkload_viewer_role.yaml` (+20/-0)
- `config/rbac/role.yaml` (+101/-0)
- `config/rbac/role_binding.yaml` (+12/-0)
- `config/rbac/service_account.yaml` (+5/-0)
- `config/samples/minimal.yaml` (+26/-0)
- `config/samples/sample-job.yaml` (+24/-0)
- `controllers/capacity_controller.go` (+92/-0)
- `controllers/job_controller.go` (+442/-0)
- `controllers/job_controller_test.go` (+269/-0)
- `controllers/queue_controller.go` (+92/-0)
- `controllers/queuedworkload_controller.go` (+198/-0)
- `controllers/suite_test.go` (+82/-0)
- `go.mod` (+75/-0)
- `go.sum` (+1079/-0)
- `hack/boilerplate.go.txt` (+15/-0)
- `main.go` (+132/-0)
- `pkg/capacity/capacity.go` (+355/-0)
- `pkg/capacity/capacity_test.go` (+577/-0)
- `pkg/capacity/snapshot.go` (+99/-0)
- `pkg/capacity/snapshot_test.go` (+301/-0)
- `pkg/queue/manager.go` (+244/-0)
- `pkg/queue/manager_test.go` (+493/-0)
- `pkg/queue/queue.go` (+150/-0)
- `pkg/queue/queue_test.go` (+82/-0)
- `pkg/scheduler/scheduler.go` (+288/-0)
- `pkg/scheduler/scheduler_test.go` (+1083/-0)
- `pkg/util/testing/core.go` (+38/-0)
- `pkg/util/testing/units.go` (+23/-0)
- `pkg/workload/workload.go` (+131/-0)
- `pkg/workload/workload_test.go` (+170/-0)

## Timeline

- 2022-02-17T21:58:28Z · @k8s-ci-robot labels: added `cncf-cla: yes`, `approved`, `size/XXL`
- 2022-02-17T21:58:31Z · @k8s-ci-robot (bot): [APPROVALNOTIFIER] This PR is **APPROVED** This pull-request has been approved by: *alculquicondor* The full list of commands accepted by this bot can be found [here](https://go.k8s.io/bot-commands?repo=kubernetes-sigs%2Fkueue). The pull r… · [link](https://github.com/kubernetes-sigs/kueue/pull/2#issuecomment-1043506342)
- 2022-02-17T21:58:40Z · @k8s-ci-robot requested a review from @ahg-g

### 2022-02-17T21:58:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/pull/2#issuecomment-1043507000)

/assign @ahg-g

- 2022-02-17T21:58:59Z · @k8s-ci-robot assigned @ahg-g

### 2022-02-17T22:01:09Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/pull/2#issuecomment-1043510385)

/lgtm

- 2022-02-17T22:01:21Z · @k8s-ci-robot labels: added `lgtm`
- 2022-02-17T22:03:04Z · @k8s-ci-robot merged this
- 2022-02-17T22:03:04Z · @k8s-ci-robot closed this
- 2024-05-22T12:28:26Z · @mszadkow referenced in issue [#2227](https://github.com/kubernetes-sigs/kueue/issues/2227)
- 2024-09-09T07:29:00Z · @mszadkow referenced in PR [#2880](https://github.com/kubernetes-sigs/kueue/pull/2880)
- 2025-07-15T16:46:09Z · @amy referenced in issue [#5937](https://github.com/kubernetes-sigs/kueue/issues/5937)
- 2025-09-27T00:48:21Z · @dubmarm referenced in issue [#6587](https://github.com/kubernetes-sigs/kueue/issues/6587)
- 2025-11-14T21:02:22Z · @olekzabl referenced in PR [#7419](https://github.com/kubernetes-sigs/kueue/pull/7419)
- 2026-03-26T06:40:26Z · @rduser referenced in issue [#10116](https://github.com/kubernetes-sigs/kueue/issues/10116)
- 2026-04-16T09:53:37Z · @gabesaba referenced in PR [#10496](https://github.com/kubernetes-sigs/kueue/pull/10496)
- 2026-04-28T16:44:22Z · @islewis referenced in issue [#9992](https://github.com/kubernetes-sigs/kueue/issues/9992)
- 2026-04-30T21:26:27Z · @ns-sundar referenced in issue [#10124](https://github.com/kubernetes-sigs/kueue/issues/10124)
- 2026-07-23T07:48:10Z · @mimowo referenced in PR [#13191](https://github.com/kubernetes-sigs/kueue/pull/13191)
- 2026-07-24T16:57:00Z · @varunsyal referenced in issue [#13320](https://github.com/kubernetes-sigs/kueue/issues/13320)
- 2026-08-07T12:34:48Z · @Nilsachy referenced in PR [#13797](https://github.com/kubernetes-sigs/kueue/pull/13797)
- 2026-09-22T08:26:15Z · @hahahaheihei referenced in PR [#14610](https://github.com/kubernetes-sigs/kueue/pull/14610)
- 2026-12-31T05:24:57Z · @mihirlele referenced in issue [#21746](https://github.com/kubernetes-sigs/kueue/issues/21746)
- 2026-12-31T05:29:08Z · @mihirlele referenced in PR [#21747](https://github.com/kubernetes-sigs/kueue/pull/21747)
