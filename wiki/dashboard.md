---
type: Concept
title: Dashboard (KueueViz)
description: "KueueViz is a read-only web UI for Kueue, with a Go backend that streams Kueue objects over WebSockets and a React frontend; it is separate from the controller-manager."
tags: [operator-tooling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-13970
    resource: https://github.com/kubernetes-sigs/kueue/pull/13970
  - id: pr-16392
    resource: https://github.com/kubernetes-sigs/kueue/pull/16392
  - id: pr-16394
    resource: https://github.com/kubernetes-sigs/kueue/pull/16394
  - id: pr-16696
    resource: https://github.com/kubernetes-sigs/kueue/pull/16696
  - id: pr-16739
    resource: https://github.com/kubernetes-sigs/kueue/pull/16739
  - id: pr-16608
    resource: https://github.com/kubernetes-sigs/kueue/pull/16608
  - id: pr-17088
    resource: https://github.com/kubernetes-sigs/kueue/pull/17088
  - id: pr-17135
    resource: https://github.com/kubernetes-sigs/kueue/pull/17135
  - id: pr-17143
    resource: https://github.com/kubernetes-sigs/kueue/pull/17143
  - id: pr-17230
    resource: https://github.com/kubernetes-sigs/kueue/pull/17230
  - id: pr-17246
    resource: https://github.com/kubernetes-sigs/kueue/pull/17246
  - id: pr-17249
    resource: https://github.com/kubernetes-sigs/kueue/pull/17249
  - id: pr-16849
    resource: https://github.com/kubernetes-sigs/kueue/pull/16849
  - id: pr-17104
    resource: https://github.com/kubernetes-sigs/kueue/pull/17104
  - id: pr-17105
    resource: https://github.com/kubernetes-sigs/kueue/pull/17105
  - id: pr-17175
    resource: https://github.com/kubernetes-sigs/kueue/pull/17175
  - id: pr-17235
    resource: https://github.com/kubernetes-sigs/kueue/pull/17235
  - id: pr-17236
    resource: https://github.com/kubernetes-sigs/kueue/pull/17236
  - id: pr-17272
    resource: https://github.com/kubernetes-sigs/kueue/pull/17272
  - id: pr-17273
    resource: https://github.com/kubernetes-sigs/kueue/pull/17273
  - id: pr-17491
    resource: https://github.com/kubernetes-sigs/kueue/pull/17491
  - id: pr-17493
    resource: https://github.com/kubernetes-sigs/kueue/pull/17493
  - id: pr-16278
    resource: https://github.com/kubernetes-sigs/kueue/pull/16278
  - id: issue-17073
    resource: https://github.com/kubernetes-sigs/kueue/issues/17073
  - id: issue-17142
    resource: https://github.com/kubernetes-sigs/kueue/issues/17142
  - id: issue-17178
    resource: https://github.com/kubernetes-sigs/kueue/issues/17178
  - id: issue-17248
    resource: https://github.com/kubernetes-sigs/kueue/issues/17248
  - id: issue-16694
    resource: https://github.com/kubernetes-sigs/kueue/issues/16694
  - id: issue-17102
    resource: https://github.com/kubernetes-sigs/kueue/issues/17102
  - id: issue-17103
    resource: https://github.com/kubernetes-sigs/kueue/issues/17103
  - id: issue-17232
    resource: https://github.com/kubernetes-sigs/kueue/issues/17232
  - id: issue-17270
    resource: https://github.com/kubernetes-sigs/kueue/issues/17270
  - id: issue-17271
    resource: https://github.com/kubernetes-sigs/kueue/issues/17271
  - id: issue-17492
    resource: https://github.com/kubernetes-sigs/kueue/issues/17492
  - id: pr-17207
    resource: https://github.com/kubernetes-sigs/kueue/pull/17207
  - id: pr-17755
    resource: https://github.com/kubernetes-sigs/kueue/pull/17755
  - id: issue-17177
    resource: https://github.com/kubernetes-sigs/kueue/issues/17177
  - id: pr-17536
    resource: https://github.com/kubernetes-sigs/kueue/pull/17536
  - id: pr-17667
    resource: https://github.com/kubernetes-sigs/kueue/pull/17667
  - id: pr-17669
    resource: https://github.com/kubernetes-sigs/kueue/pull/17669
  - id: issue-17532
    resource: https://github.com/kubernetes-sigs/kueue/issues/17532
  - id: pr-17537
    resource: https://github.com/kubernetes-sigs/kueue/pull/17537
  - id: pr-17555
    resource: https://github.com/kubernetes-sigs/kueue/pull/17555
  - id: pr-17568
    resource: https://github.com/kubernetes-sigs/kueue/pull/17568
  - id: issue-17533
    resource: https://github.com/kubernetes-sigs/kueue/issues/17533
  - id: pr-16522
    resource: https://github.com/kubernetes-sigs/kueue/pull/16522
  - id: pr-17791
    resource: https://github.com/kubernetes-sigs/kueue/pull/17791
  - id: pr-14142
    resource: https://github.com/kubernetes-sigs/kueue/pull/14142
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: CHANGELOG-CHANGELOG-0.18.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md
  - id: cmd-kueueviz-backend
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/backend
  - id: cmd-kueueviz-OWNERS
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueueviz/OWNERS
  - id: charts-kueue-templates-networkpolicy
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/charts/kueue/templates/networkpolicy
  - id: pr-17906
    resource: https://github.com/kubernetes-sigs/kueue/pull/17906
  - id: pr-17908
    resource: https://github.com/kubernetes-sigs/kueue/pull/17908
  - id: pr-18014
    resource: https://github.com/kubernetes-sigs/kueue/pull/18014
  - id: pr-18349
    resource: https://github.com/kubernetes-sigs/kueue/pull/18349
  - id: pr-18678
    resource: https://github.com/kubernetes-sigs/kueue/pull/18678
  - id: pr-18679
    resource: https://github.com/kubernetes-sigs/kueue/pull/18679
  - id: pr-18633
    resource: https://github.com/kubernetes-sigs/kueue/pull/18633
  - id: pr-18667
    resource: https://github.com/kubernetes-sigs/kueue/pull/18667
  - id: pr-15293
    resource: https://github.com/kubernetes-sigs/kueue/pull/15293
  - id: pr-15242
    resource: https://github.com/kubernetes-sigs/kueue/pull/15242
  - id: pr-15591
    resource: https://github.com/kubernetes-sigs/kueue/pull/15591
  - id: pr-15696
    resource: https://github.com/kubernetes-sigs/kueue/pull/15696
  - id: pr-15574
    resource: https://github.com/kubernetes-sigs/kueue/pull/15574
  - id: pr-15863
    resource: https://github.com/kubernetes-sigs/kueue/pull/15863
  - id: issue-15669
    resource: https://github.com/kubernetes-sigs/kueue/issues/15669
  - id: cmd-kueueviz-backend-middleware-auth.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/backend/middleware/auth.go
  - id: cmd-kueueviz-backend-handlers-handlers.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/backend/handlers/handlers.go
  - id: pr-16905
    resource: https://github.com/kubernetes-sigs/kueue/pull/16905
  - id: pr-16257
    resource: https://github.com/kubernetes-sigs/kueue/pull/16257
  - id: pr-19063
    resource: https://github.com/kubernetes-sigs/kueue/pull/19063
  - id: pr-20468
    resource: https://github.com/kubernetes-sigs/kueue/pull/20468
  - id: pr-20469
    resource: https://github.com/kubernetes-sigs/kueue/pull/20469
  - id: pr-20585
    resource: https://github.com/kubernetes-sigs/kueue/pull/20585
  - id: pr-20599
    resource: https://github.com/kubernetes-sigs/kueue/pull/20599
  - id: pr-20601
    resource: https://github.com/kubernetes-sigs/kueue/pull/20601
  - id: cmd-kueueviz-backend-main.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/main.go
  - id: cmd-kueueviz-backend-kubernetes_client.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/kubernetes_client.go#L92
  - id: cmd-kueueviz-frontend-Dockerfile
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/frontend/Dockerfile#L45
  - id: cmd-kueueviz-backend-handlers-handlers.go-L62
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/handlers/handlers.go#L62
  - id: cmd-kueueviz-backend-handlers-websocket_handler.go-L43
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/handlers/websocket_handler.go#L43
  - id: cmd-kueueviz-backend-handlers-handlers.go-L56
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/handlers/handlers.go#L56
  - id: cmd-kueueviz-backend-handlers-dashboard_pagination.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/handlers/dashboard_pagination.go#L28
  - id: cmd-kueueviz-backend-config-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/config/server.go
  - id: cmd-kueueviz-backend-main.go-L121
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/main.go#L121
  - id: cmd-kueueviz-backend-middleware-cors.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/middleware/cors.go#L63
  - id: pr-19388
    resource: https://github.com/kubernetes-sigs/kueue/pull/19388
  - id: pr-20921
    resource: https://github.com/kubernetes-sigs/kueue/pull/20921
  - id: issue-16276
    resource: https://github.com/kubernetes-sigs/kueue/issues/16276
  - id: cmd-kueueviz-frontend-src-utils-workloadStatus.ts
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/cmd/kueueviz/frontend/src/utils/workloadStatus.ts#L42-L45
  - id: pr-21040
    resource: https://github.com/kubernetes-sigs/kueue/pull/21040
  - id: cmd-kueueviz-backend-handlers-workloads_dashboard.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueueviz/backend/handlers/workloads_dashboard.go#L338
  - id: OWNERS_ALIASES
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/OWNERS_ALIASES#L24
  - id: issue-17531
    resource: https://github.com/kubernetes-sigs/kueue/issues/17531
  - id: pr-17538
    resource: https://github.com/kubernetes-sigs/kueue/pull/17538
  - id: cmd-kueueviz-frontend-src-pages-WorkloadDetail.jsx
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/cmd/kueueviz/frontend/src/pages/WorkloadDetail.jsx#L129
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/CHANGELOG/CHANGELOG-0.21.md#L300
  - id: charts-kueue-templates-kueueviz-frontend-configmap.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/charts/kueue/templates/kueueviz/frontend-configmap.yaml#L17
  - id: cmd-kueueviz-backend-handlers-workloads.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/cmd/kueueviz/backend/handlers/workloads.go#L104
  - id: pr-21128
    resource: https://github.com/kubernetes-sigs/kueue/pull/21128
  - id: pr-21284
    resource: https://github.com/kubernetes-sigs/kueue/pull/21284
  - id: pr-21208
    resource: https://github.com/kubernetes-sigs/kueue/pull/21208
  - id: pr-20954
    resource: https://github.com/kubernetes-sigs/kueue/pull/20954
  - id: pr-21160
    resource: https://github.com/kubernetes-sigs/kueue/pull/21160
  - id: pr-21242
    resource: https://github.com/kubernetes-sigs/kueue/pull/21242
  - id: cmd-kueueviz-frontend-src-types-kueue.ts
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/cmd/kueueviz/frontend/src/types/kueue.ts#L19-L25
  - id: cmd-kueueviz-frontend-package.json
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/cmd/kueueviz/frontend/package.json#L8-L22
  - id: hack-make-verify.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/hack/make/verify.mk#L509-L523
  - id: pr-21446
    resource: https://github.com/kubernetes-sigs/kueue/pull/21446
  - id: issue-10105
    resource: https://github.com/kubernetes-sigs/kueue/issues/10105
  - id: pr-14788
    resource: https://github.com/kubernetes-sigs/kueue/pull/14788
  - id: cmd-kueueviz-frontend-src-hooks-useWebSocket.ts
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/cmd/kueueviz/frontend/src/hooks/useWebSocket.ts#L100-L144
  - id: cmd-kueueviz-backend-handlers-api_handlers.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/cmd/kueueviz/backend/handlers/api_handlers.go#L49-L95
  - id: charts-kueue-values.schema.json
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/charts/kueue/values.schema.json#L26-L57
  - id: cmd-kueueviz-frontend-src-pages-ClusterQueueDetail.jsx
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/cmd/kueueviz/frontend/src/pages/ClusterQueueDetail.jsx#L326-L330
  - id: CHANGELOG-CHANGELOG-0.19.md-L284
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/CHANGELOG/CHANGELOG-0.19.md#L284
  - id: CHANGELOG-CHANGELOG-0.20.md-L451
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/CHANGELOG/CHANGELOG-0.20.md#L451-L452
  - id: CHANGELOG-CHANGELOG-0.21.md-L458
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/CHANGELOG/CHANGELOG-0.21.md#L457-L458
generated: { by: kueue-llm-wiki/claude, at: "2027-01-01T09:43:38Z" }
x-code-commit: "7baadf04d934f0f6dc6862cbd63ba953c5fb85da"
---

# Dashboard (KueueViz)

## Architecture

KueueViz has two images in `cmd/kueueviz/`. They are not part of the `kueue-controller-manager`[^cmd-kueueviz-backend-main.go].

- **Backend** (`cmd/kueueviz/backend`, Go, Gin). It has its own `go.mod`.
  - `kubernetes_client.go` starts a controller-runtime manager. The manager supplies the informer cache. Its metrics server is off (`BindAddress: "0"`)[^cmd-kueueviz-backend-kubernetes_client.go].
  - `config/server.go` reads the flags and the `KUEUEVIZ_*` environment variables.
  - `handlers/` has one file for each view (Workloads, LocalQueues, ClusterQueues, Cohorts, ResourceFlavors, namespaces) and the WebSocket loop.
  - `middleware/auth.go` has the authentication, the authorization and the rate limiter. `middleware/cors.go` checks the origin.
- **Frontend** (`cmd/kueueviz/frontend`). It is a React 19 app with MUI 9, built with Vite 8. The image serves the static build with `serve` on port 8080[^cmd-kueueviz-frontend-Dockerfile].

### Frontend source layout and checks

PR #21284 grouped the files of `cmd/kueueviz/frontend/src` by role (backports PR #21326 and PR #21327)[^pr-21284]. PR #21446 then added TypeScript. It converted `utils/`, `hooks/` and `context/` to `.ts` and `.tsx`, and added the `types/` folder. The pages and components stay `.jsx`[^pr-21446]. The layout on main:

| Folder | Content |
|---|---|
| `pages/` | One component for each route, for example `Workloads.jsx`, `WorkloadDetail.jsx`, `ClusterQueueDetail.jsx`, `Login.jsx`. |
| `components/` | Shared parts: `Navbar`, `FlavorTable`, `UsageBar`, `YamlViewer`, `ViewYamlButton`, `ErrorMessage`. |
| `context/` | `AuthContext.tsx`. |
| `hooks/` | `useWebSocket.ts`. |
| `utils/` | `workloadStatus.ts`, `urlHelper.ts`, `taints.ts`. |
| `types/` | `index.ts`, `kubernetes.ts`, `kueue.ts`: the types of the fields that the frontend reads. |
| `testing/` | Test helpers. |

`App.jsx`, `index.jsx` and `env.js` stay at the top of `src/`. The tests are next to the source files (`*.test.jsx`, `*.test.ts` or `*.test.tsx`). Some files, for example `index.jsx` and the files in `types/`, have no test.

`types/kueue.ts` exports the enum `WorkloadConditionType` with `Admitted`, `QuotaReserved`, `Finished`, `Preempted` and `Evicted`. `utils/workloadStatus.ts`, `pages/Workloads.jsx` and `pages/Dashboard.jsx` use it instead of string literals[^cmd-kueueviz-frontend-src-types-kueue.ts]. History: PR #21208 added the constants as a frozen object in `constants/workloadConditions.js`. PR #21446 moved them to the TypeScript enum[^pr-21208][^pr-21446].

The frontend has ESLint (pr-20954, React rules added by pr-21242) and Prettier (pr-21160). The npm scripts are `lint` (`eslint . --max-warnings 0`), `lint:fix`, `typecheck` (`tsc --noEmit`), `format` and `format:check`[^cmd-kueueviz-frontend-package.json][^pr-20954][^pr-21160][^pr-21242]. `make verify` runs `verify-npm-lint` and `verify-npm-format-check` for the frontend and the Cypress e2e package (`test/e2e/kueueviz`). It also runs `verify-npm-typecheck` for the frontend. `make npm-lint`, `make npm-format-check` and `make npm-typecheck` run the checks in a container. `make npm-lint-fix` and `make npm-format` fix the files and need a local Node.js[^hack-make-verify.mk].

### Routes

| Route | Auth | Purpose |
|---|---|---|
| `/ws/namespaces` | protected | Namespaces for the selector |
| `/ws/workloads`, `/ws/workloads/dashboard` | protected | Workload list; the dashboard view has pagination |
| `/ws/workload/:namespace/:workload_name[/events]` | protected | One Workload and its events |
| `/ws/local-queues`, `/ws/local-queue/:namespace/:queue_name[/workloads]` | protected | LocalQueues |
| `/ws/cluster-queues`, `/ws/cluster-queue/:name` | protected | ClusterQueues |
| `/ws/cohorts`, `/ws/cohort/:name` | protected | Cohorts |
| `/ws/resource-flavors`, `/ws/resource-flavor/:name` | protected | ResourceFlavors |
| `/api/:resourceType/:name` | protected | YAML of one object, in the `content` field of a JSON response. The query must have `output=yaml`. Other values get HTTP 400[^cmd-kueueviz-backend-handlers-api_handlers.go] |
| `/healthz`, `/auth/status` | public | Health probe and the auth mode |

The routes are in `handlers/handlers.go` (L62 to L201)[^cmd-kueueviz-backend-handlers-handlers.go-L62].

### Update loop

1. `GenericWebSocketHandler` upgrades the request and sends the first data.
2. `handleInformerUpdates` registers informer event handlers for the GroupVersionKinds of the view.
3. Each event starts a debounce timer of 200 ms. When the timer ends, the handler runs the data fetcher again and writes the result to the socket.
4. A ticker sends a WebSocket ping every 30 s, also when no data changed[^cmd-kueueviz-backend-handlers-websocket_handler.go-L43][^cmd-kueueviz-backend-handlers-handlers.go-L56].

The dashboard Workload view has pages: the default page size is 25 and the maximum is 100[^cmd-kueueviz-backend-handlers-dashboard_pagination.go]. PR #19388 added the pages (fixes issue #19387). Details:[^pr-19388]

- `/ws/workloads/dashboard` reads the query parameters `page` (from 0) and `pageSize`. Each one must occur one time and be a non-negative integer, and `pageSize` must be 1 to 100. Else the handler returns HTTP 400, or closes the WebSocket with a bad-request code.
- A request without `page` and `pageSize` gets the old response without pages. Thus the frontend and the backend can be upgraded in either order. The frontend shows no page controls for an old backend.
- The backend sorts the Workloads by namespace and name, and selects the page before it adds the Pod details. `selectPage` moves a page that is past the end to the last page, for example after deletions.
- Totals and preemption alerts cover all Workloads of the selected namespace scope. The Pod details cover only the visible page.
- The UI offers 25, 50 and 100 rows. A change of namespace or page size goes back to the first page.

### Authentication and limits

- `KUEUEVIZ_AUTH_MODE` is `Disabled` (default) or `TokenReview`. Another value stops the start-up[^cmd-kueueviz-backend-config-server.go].
- In `TokenReview` mode, `main.go` adds a rate limiter to the protected routes: 100 requests per second (burst 100) for each client IP, and 500 (burst 500) in total. The limit stops a flood of TokenReview calls. Then the authenticator and the SubjectAccessReview authorizer run[^cmd-kueueviz-backend-main.go-L121].
- The client sends the token in the `Authorization: Bearer` header. A browser WebSocket cannot set headers, so the client can also send the subprotocol `kueueviz.auth.<base64url token>` next to `kueueviz.v1`[^cmd-kueueviz-backend-middleware-auth.go].
- `KUEUEVIZ_AUTH_TOKEN_REVIEW_CACHE_TTL` (default 60 s) and `KUEUEVIZ_AUTH_TOKEN_REVIEW_NEGATIVE_CACHE_TTL` (default 5 s) set the cache time for allowed and denied decisions. `KUEUEVIZ_AUTH_TOKEN_REVIEW_AUDIENCES` sets the token audiences[^cmd-kueueviz-backend-config-server.go].
- `KUEUEVIZ_ALLOWED_ORIGINS` sets the allowed origins for CORS and the WebSocket upgrade[^cmd-kueueviz-backend-middleware-cors.go].
- The HTTP server has these timeouts: `ReadHeaderTimeout` 32 s, `ReadTimeout` and `WriteTimeout` 120 s (WebSockets are not affected), `IdleTimeout` 90 s. Shutdown waits at most 30 s[^cmd-kueueviz-backend-main.go].

## Backend listen address and log level

Until pr-16522 the backend could only be told a port (`KUEUEVIZ_PORT`, default `8080`) and always bound `:<port>` on all interfaces, which made running frontend and backend in one Pod awkward. `cmd/kueueviz/backend/config/server.go` now reads[^pr-16522] (fixes [#3880](https://github.com/kubernetes-sigs/kueue/issues/3880)). The change shipped in v0.21.0. It is not in the 0.20 or older releases[^CHANGELOG-CHANGELOG-0.21.md]:

| Flag | Env var | Default | Meaning |
|---|---|---|---|
| `--listen` | `KUEUEVIZ_LISTEN` | unset | full `host:port`, e.g. `0.0.0.0:8181`. A bare `8181` or `:8181` means all interfaces; a bare host gets port `8080`. Wins over `--port` when set |
| `--port` | `KUEUEVIZ_PORT` | `8080` | kept for compatibility; used as `:<port>` only when no listen address is set |
| `--log-level` | `KUEUEVIZ_LOG_LEVEL` | `info` | `debug`, `info`, `warn`/`warning`, `error` for the `slog` text handler on stderr |

Flags override env vars (`GetServerAddress()` picks `Listen`, then `:<Port>`). Unlike `KUEUEVIZ_AUTH_MODE`, which fails startup on an unknown value (pr-17143, below), **an unknown log level silently falls back to `info`** (`parseLogLevel`). The development-mode pprof listener stays hard-coded to `localhost:6060` and starts only when Gin is not in release mode (`SetupPprof`). The Dockerfile sets `ENV KUEUEVIZ_PORT=8080`.

**NetworkPolicy interaction.** The opt-in NetworkPolicies added by pr-14142 (`networkPolicy.enabled=true` in Helm, or `config/networkpolicy`) allow only TCP **8080** ingress to the Pods labelled `app: kueueviz-backend` and `app: kueueviz-frontend`, and the Helm template hard-codes that port. Unlike the controller-manager port, it is not derived from configuration. `networkPolicy.extraIngress` appends rules only to the controller-manager policy. A backend moved to another port with `--listen` therefore needs its own policy change when the policies are enabled (inferred from `charts/kueue/templates/networkpolicy/kueueviz-*.yaml` and `charts/kueue/values.yaml`; source: pr-14142.md). See [security-authn-authz: Opt-in NetworkPolicies (pr-14142)](security-authn-authz.md#opt-in-networkpolicies-pr-14142).

## Scope

KueueViz is oriented at operational visibility, not management actions — edits happen through [kueuectl](kueuectl.md) or plain `kubectl`. The UI covers:

- Cluster-queue list with usage vs. nominal quota.
- Cohort-level views.
- Per-namespace / per-LocalQueue pending workloads.
- Resource utilization plots ([issue #10072](https://github.com/kubernetes-sigs/kueue/issues/10072) — UI improvements).

## Known issues / evolution

- "Kueueviz backend fails to list cohorts due to missing permissions" ([issue #10091](https://github.com/kubernetes-sigs/kueue/issues/10091)) — the backend ServiceAccount needed an RBAC update when cohorts became a first-class CRD.
- "KueueViz: add e2e tests for the resource utilization feature" ([issue #10132](https://github.com/kubernetes-sigs/kueue/issues/10132)) — test coverage catching up to features.

## LocalQueue details: filter by `spec.queueName`

The LocalQueue details page used to list **every** Workload in the namespace regardless of which LocalQueue was selected: the backend `fetchLocalQueueWorkloads` (`cmd/kueueviz/backend/handlers/local_queue_workloads.go`) accepted a `queueName` parameter but never applied it ([PR #11199](https://github.com/kubernetes-sigs/kueue/pull/11199), fixes [issue #6613](https://github.com/kubernetes-sigs/kueue/issues/6613); cherry-picked to 0.16/0.17 in [PR #11212](https://github.com/kubernetes-sigs/kueue/pull/11212)/[PR #11213](https://github.com/kubernetes-sigs/kueue/pull/11213)). The fix filters `wql.Items` client-side on `item.Spec.QueueName == queueName`. A server-side field selector was rejected because `spec.queueName` is not registered as a selectable field on the Workload CRD — so client-side filtering is used, consistent with `kueuectl list workload localqueue`.

## MultiKueue stats

KueueViz has no MultiKueue code on main. It shows only the objects of the cluster that its backend connects to[^cmd-kueueviz-backend-kubernetes_client.go]. Issue #10105 asked for the resource usage of the worker clusters in the API of the manager cluster. It was closed as not planned, and no PR closed it[^issue-10105].

## Namespace selector: WebSocket closed with a status

Selecting a namespace on the dashboard produced a WebSocket `1005` error (no status code) because the frontend closed the connection without one (`ws.close()`). PR #14788 (cherry-picks [PR #14789](https://github.com/kubernetes-sigs/kueue/pull/14789), [PR #14790](https://github.com/kubernetes-sigs/kueue/pull/14790)) changed the `useWebSocket` hook of the frontend. The hook now closes the socket with the normal-closure status `1000` on error and on component cleanup[^pr-14788][^cmd-kueueviz-frontend-src-hooks-useWebSocket.ts].

## KueueViz cluster RBAC no longer carries a namespace

The Helm chart emitted `metadata.namespace` on KueueViz's `ClusterRole` and `ClusterRoleBinding`, which are cluster-scoped. The API server clears namespace metadata for cluster-scoped resources before validation, so this was a manifest-hygiene problem rather than a rejection; [PR #14816](https://github.com/kubernetes-sigs/kueue/pull/14816) (cherry-picks [PR #14824](https://github.com/kubernetes-sigs/kueue/pull/14824), [PR #14825](https://github.com/kubernetes-sigs/kueue/pull/14825)) removes it while keeping the namespace where it is valid — the ServiceAccount subject and the namespaced `Role`/`RoleBinding`. Regression coverage renders the chart with a non-default release namespace.

## Frontend backend-URL resolution

The frontend reads the backend WebSocket URL from `REACT_APP_WEBSOCKET_URL` / `VITE_WEBSOCKET_URL`. Two bugs produced a blank page or a silent failure: `getBackendWebSocketUrl` threw before render when unset, and the Helm template `frontend-configmap.yaml` built `"<scheme>://<host>"` from `kueueViz.backend.ingress.host`, so an empty host yielded the truthy bare `wss://` and connections to `wss:///ws/workloads` (`new URL()` throws). Fixes: the frontend falls back to the page's same origin when no URL (or a bare-scheme URL) is set, using `wss` on HTTPS pages[^pr-15293] (backports [PR #15646](https://github.com/kubernetes-sigs/kueue/pull/15646), [PR #15647](https://github.com/kubernetes-sigs/kueue/pull/15647)); the chart applies `| default "backend.kueueviz.local"` to the host like the other consumers, and generates `ws` or `wss` from the TLS configuration[^pr-15242][^pr-15591] (backports [PR #15644](https://github.com/kubernetes-sigs/kueue/pull/15644), [PR #15645](https://github.com/kubernetes-sigs/kueue/pull/15645)). The frontend ConfigMap kustomize patch must carry `namespace: system` to match the resource, otherwise `kustomize build config/kueueviz` fails[^pr-15696] (backports [PR #15707](https://github.com/kubernetes-sigs/kueue/pull/15707), [PR #15708](https://github.com/kubernetes-sigs/kueue/pull/15708)). PR #15591 added the frontend ConfigMap to `hack/processing-plan.yaml`. Thus the yaml-processor generates the chart template, and the template has the `Code generated by yaml-processor` marker[^pr-15591][^charts-kueue-templates-kueueviz-frontend-configmap.yaml].

## Single-host, path-routed Ingress

By default the browser opens the WebSocket at the separate host of the backend Ingress (`kueueViz.backend.ingress.host`), which needs two DNS names, an `env.js` ConfigMap carrying the backend's external address, and `KUEUEVIZ_ALLOWED_ORIGINS` matching the frontend origin. The opt-in Helm value `kueueViz.ingress` (disabled by default) renders one Ingress on one host: `/ws`, `/api` and `/auth` go to the `kueueviz-backend` Service, `/` to the frontend[^pr-15574] (backports [PR #15673](https://github.com/kubernetes-sigs/kueue/pull/15673), [PR #15676](https://github.com/kubernetes-sigs/kueue/pull/15676)). The Ingress is generated from the shared config directory, so non-Helm installs get an equivalent single-host manifest (docs cover host, TLS and migration)[^pr-15863][^issue-15669].

## Per-user authorization (v0.20, action required)

When authentication is enabled, the backend now checks Kubernetes RBAC for every API and WebSocket request with a **SubjectAccessReview** on the caller's identity (user, groups, UID, extra) instead of serving everything with its own ServiceAccount. `middleware.RequireAuthorization` wraps each route (`/ws/workloads`, `/ws/workloads/dashboard`, `/ws/workload/:ns/:name[/events]`, `/ws/local-queues`, `/ws/local-queue/...`, `/ws/cluster-queues`, `/ws/cohorts`, `/ws/resource-flavors`, their detail routes, and `/api/:resourceType/:name`). `sarAuthorizer` caches each decision in an LRU keyed by identity + resource attributes, with separate TTLs for allow (`CacheTTL`) and deny (`NegativeCacheTTL`). Users need `get`, `list` and `watch` for the views they open; the backend ServiceAccount needs `create` on `subjectaccessreviews.authorization.k8s.io` (included in the Helm chart; custom RBAC installs must add it)[^cmd-kueueviz-backend-middleware-auth.go][^cmd-kueueviz-backend-handlers-handlers.go] (CHANGELOG-0.20.md [#13810](https://github.com/kubernetes-sigs/kueue/issues/13810)). See [security-authn-authz](security-authn-authz.md).

**Per-user authorization exists from release-0.20 on (release-0.20, release-0.21 and main).** release-0.19 KueueViz authenticates the token but checks no per-user access, so the authorization fixes below were not backported there[^pr-17246][^pr-17088] ([PR #17249](https://github.com/kubernetes-sigs/kueue/pull/17249) review threads).

## Authorization and startup fixes (2026-10)

| Fix | Behaviour now | main PR | Release |
|---|---|---|---|
| `/ws/namespaces` live updates | The payload is derived from LocalQueues. Callers still get the initial namespace snapshot, filtered by per-namespace `list localqueues`, but the LocalQueue informer is registered **only if** the caller has cluster-wide `watch localqueues` (`handlers/namespaces.go`). Before, every authenticated caller received informer-driven updates (issue-17073) | pr-17088 | v0.20.2 (pr-17180) |
| `/ws/cohorts` leaked ClusterQueue names | `fetchCohorts` now checks `list clusterqueues` for the caller (as `/ws/cohort/:name` already did) and omits the `clusterQueues` field when access is denied **or the check errors**; with no authorizer configured, behaviour is unchanged (issue-17178) | pr-17246 | **v0.20.3** (#17300); not on release-0.19 |
| SubjectAccessReview cache keys could collide | The key joined groups and extra values with `,`/`;`, so `Groups: ["a,b"]` and `["a","b"]` (same user, UID and resource attributes) shared one cached decision. The identity is now hashed with SHA-256 over a length-prefixed encoding (`hashSARIdentity`, `appendLengthPrefixedString`), and copies of groups, extra keys and extra values are sorted so equivalent identities still share a key (issue-17248) | pr-17249 | **v0.20.3** (#17408); not on release-0.19 |
| Unknown `KUEUEVIZ_AUTH_MODE` disabled auth | Auth middleware was installed only when the value was exactly `TokenReview`, so a typo such as `tokenreview` ran the backend with no authentication. `validateAuthMode` (`config/server.go`) now accepts only `Disabled` (the default) and `TokenReview`; anything else fails startup. **Upgrade note:** a deployment that relied on a misspelled value starting up now crash-loops (issue-17142) | pr-17143 | **v0.20.3 / v0.19.10** (#17311, #17312) |

[^pr-17088][^issue-17073][^pr-17246][^issue-17178][^pr-17249][^issue-17248][^pr-17143][^issue-17142] (code `cmd/kueueviz/backend/`.) The general lessons are recorded in [security-authn-authz: KueueViz fixes in this window: in-repo examples](security-authn-authz.md#kueueviz-fixes-in-this-window-in-repo-examples).

### Secondary informers need cluster-wide `watch` (pr-17207)

The `/ws/namespaces` fix generalised to every multi-resource WebSocket. Route middleware authorizes only the route's **primary** resource. The handlers also registered **secondary** informers whose events trigger a re-send of the whole payload, and they never checked `watch` on those. A change to a Pod, ClusterQueue, LocalQueue, ResourceFlavor or Node could therefore push a live update to a caller who may not watch that resource. Each handler now passes its secondary informers through `gvksWithAuthorizedSecondaryWatches` (`handlers/websocket_handler.go`). For each `secondaryWatch{gvk, gvr}` it calls `authorizer.Authorize(ctx, identity, ResourceAccess("watch", gvr, "", ""))`, an empty namespace, so the check is cluster-wide[^pr-17207] (fixes [issue #17177](https://github.com/kubernetes-sigs/kueue/issues/17177)):

| Endpoint | Secondary informers gated |
|---|---|
| `/ws/workloads/dashboard` | Pods, ClusterQueues, LocalQueues, ResourceFlavors |
| `/ws/cohorts`, `/ws/cohort/:cohort_name` | ClusterQueues |
| `/ws/cluster-queue/:cluster_queue_name` | LocalQueues |
| `/ws/resource-flavor/:flavor_name` | ClusterQueues, Nodes |

- **Denied:** the informer is not registered, so that resource no longer triggers updates. The initial snapshot is unchanged and still filtered by the existing per-resource `list` checks.
- **Authorization error:** fails closed with the WebSocket-aware `503`/`WSCloseServiceUnavailable` close, and the helper returns no GVKs at all (the handler still runs so it can write the close frame).
- **No authorizer configured** (auth disabled): every secondary informer is kept, so behaviour is unchanged.
- `/ws/namespaces` uses the same helper with a `nil` primary list, because all of its informers are optional.

Release: v0.21.0[^CHANGELOG-CHANGELOG-0.21.md-L458], and **v0.20.4** through the backport pr-17755[^CHANGELOG-CHANGELOG-0.20.md-L451]. It is not in v0.20.3. Not on release-0.19, which has no per-user authorization.

Review rule from this fix: authorizing a route is not enough. **Every informer that can trigger a push to the caller needs its own `watch` check**, scoped the same way as the data the push reveals.

## Authorization, Helm schema and UI fixes (2026-10-29 to 2026-11)

- **ClusterQueue name disclosure in Workload details** (pr-17906, release-0.20 pr-18025, v0.20.5): the page used to read the ClusterQueue name through the Workload's LocalQueue without checking that the caller may read the LocalQueue. Now `fetchWorkloadDetails` uses `status.admission.clusterQueue` first. Only when that is empty, it checks `get localqueues` for the caller and reads the LocalQueue. If the check denies access, the check fails, or the LocalQueue does not exist, the page shows `Unknown`[^cmd-kueueviz-backend-handlers-workloads.go]. On release-0.19, which has no per-user authorization, the v0.19.12 fix instead shows the admitted ClusterQueue after a LocalQueue is deleted and recreated (#18049).
- **Helm values schema validates the auth mode** (pr-17908, 2026-11-16): when `enableKueueViz` is `true`, `kueueViz.backend.auth.mode` accepts only `Disabled` and `TokenReview`[^charts-kueue-values.schema.json]. A misspelling such as `tokenreview`, an empty string, `null` or a non-string now fails `helm template`/install, instead of silently serving requests without authentication. This complements the backend fix that fails startup on an unknown `KUEUEVIZ_AUTH_MODE`.
- **Taint/toleration labels** (pr-18014, shipped v0.20.5 / v0.19.12): `utils/taints.ts` (`.js` before PR #21446) `formatTaint` / `formatToleration` follow `kubectl describe` (`key=value:Effect`, `key:Effect`, `op=Exists`, `for 300s`) so omitted optional fields no longer print `undefined`. Used for flavor taints, flavor tolerations and node taints.
- **YAML dialogs** no longer switch resources across namespaces (#18028 / #18030) and **"Pod Sets Count"** shows the number of pod sets rather than the first pod set's pod count (pr-18678 / pr-18679, v0.20.6 / v0.19.13).
- **Ownership:** pr-18349 added a `kueueviz-reviewers` alias (akram, danylott, mykysha) for `cmd/kueueviz` and `test/e2e/kueueviz`. On main, the alias lists danylott and mykysha[^OWNERS_ALIASES]. KueueViz CI was trimmed to reuse test setup and race compilation (pr-18633, pr-18667); `cmd/kueueviz/backend` depends on `sigs.k8s.io/kueue`, which Dependabot bumps with each patch release.

[^pr-17906][^pr-17908][^pr-18014][^pr-18349][^pr-18678][^pr-18633][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]

## Backend shutdown

- `srv.Shutdown(context.Background())` had no upper bound, so an HTTP request that never finished hung termination. The shutdown context now has a **30 s timeout** (`shutdownTimeout`). Upgraded WebSocket connections are not tracked by `net/http.Server.Shutdown` and are not waited on[^pr-17135] (fixes [issue #17134](https://github.com/kubernetes-sigs/kueue/issues/17134); v0.20.2 [PR #17198](https://github.com/kubernetes-sigs/kueue/pull/17198), v0.19.9 [PR #17199](https://github.com/kubernetes-sigs/kueue/pull/17199)).
- The manager goroutine and HTTP server goroutine used to call `os.Exit(1)` on failure, which skipped deferred cleanup. `runComponents` (`cmd/kueueviz/backend/main.go`) now reports component failures to the main flow, cancels the shared context, shuts the server down with the same timeout, waits for both components, and returns all errors[^pr-17230] (shipped in **v0.20.3 / v0.19.10** as [#17471](https://github.com/kubernetes-sigs/kueue/issues/17471) / [#17472](https://github.com/kubernetes-sigs/kueue/issues/17472)).

## WebSocket heartbeat

The backend sends a WebSocket **ping control frame every 30 seconds** (`Handlers.heartbeatInterval`, default `30 * time.Second` in `handlers.New`) inside `handleInformerUpdates`, even when no dashboard data has changed, so idle connections are not dropped by proxies or load balancers. The ticker is created only when the interval is positive. A failed ping write closes the connection (the handler returns); a reviewer noted that a single transient write error therefore ends the session. Shipped in v0.20.0[^pr-13970][^CHANGELOG-CHANGELOG-0.20.md] (fixes [#13961](https://github.com/kubernetes-sigs/kueue/issues/13961)).

## Empty results must serialize as `[]`, not `null`

Several bugs had the same cause. A Go handler that builds its result with `var xs []any` and finds nothing returns a **nil slice**, which `encoding/json` writes as `null`. The frontend treats `null` as "not loaded yet":

- **LocalQueue detail page.** `fetchLocalQueueWorkloads` returned `null` for a queue with no Workloads; `if (workloadsData)` skipped `setWorkloads`, so removed Workloads stayed on screen. The same PR added the missing Status `<TableCell>` (first condition type, or `Unknown`) to the "Admitted Workloads" table, whose header had a Status column that rows never filled. Shipped in v0.20.1 / v0.19.8[^pr-16392] (fixes [issue #16391](https://github.com/kubernetes-sigs/kueue/issues/16391); backports [PR #16692](https://github.com/kubernetes-sigs/kueue/pull/16692), [PR #16693](https://github.com/kubernetes-sigs/kueue/pull/16693)).
- **Resource list pages.** The Local Queues, Cluster Queues, Cohorts and Resource Flavors pages spun forever when a successful query returned nothing, for example an admin opening Cohorts on a cluster with no Cohorts. Handlers now return non-nil empty slices, so the page shows `No Cohorts found.` and similar. Unit tests assert on the returned value with `cmp.Diff([]map[string]any{}, got)`, because comparing only extracted names cannot tell nil from empty[^pr-16739].

Rule for new handlers: initialise result slices with `make([]T, 0)` (or a literal), never a bare `var`.

## Frontend crash fixes

- **Workloads page empty state.** `Workloads.jsx` used `<Alert severity="info">` for "No workloads found" without importing `Alert` from MUI, so an empty cluster crashed the page instead of showing the message. Shipped in v0.20.0, v0.19.7 and v0.18.11[^pr-16394] (fixes [issue #16393](https://github.com/kubernetes-sigs/kueue/issues/16393); backports [PR #16396](https://github.com/kubernetes-sigs/kueue/pull/16396), [PR #16397](https://github.com/kubernetes-sigs/kueue/pull/16397)).
- Also in v0.20.0[^CHANGELOG-CHANGELOG-0.20.md]: one notification per preemption instead of thousands of duplicate error toasts (#13175); no crash when error details contain values that cannot be serialized (#13984); debug `console.log`/`console.error` removed from the frontend (#13983); Helm `kueueViz.{backend,frontend}.ingress.tlsEnabled` to turn TLS on or off independently of `tlsSecretName` (#13784).

## Workload → Pod matching

The workloads dashboard (`buildWorkloadPodsIndex` in `cmd/kueueviz/backend/handlers/workloads_dashboard.go`) indexes Pods by their `controller-uid` label and looks up each Workload by its `kueue.x-k8s.io/job-uid` label. Pods without `controller-uid` (anything not created by a batch Job) all shared the empty key, and Workloads without a job UID (pod groups, for example) looked up that same key, so they showed **every unlabelled Pod in the namespace**. PR #16696 skipped Pods without `controller-uid` when it built the index. The pod-group change below replaced this rule[^pr-16696] (backports [PR #16702](https://github.com/kubernetes-sigs/kueue/pull/16702), [PR #16707](https://github.com/kubernetes-sigs/kueue/pull/16707)).

**Pod-group Workloads now show their Pods** (feature, v0.20.2 / v0.19.9): `buildWorkloadPodsIndex` also indexes Pods by pod-group name, read from the `kueue.x-k8s.io/pod-group-name` annotation or label, and when no Pod matches a Workload's job UID it looks the Workload up **by its own name**. This covers plain pod groups and the StatefulSet and LeaderWorkerSet Workloads built on them[^pr-16849] (fixes [issue #16694](https://github.com/kubernetes-sigs/kueue/issues/16694); backports [PR #17186](https://github.com/kubernetes-sigs/kueue/pull/17186), [PR #17189](https://github.com/kubernetes-sigs/kueue/pull/17189)). On main, `podWorkloadName` reads the `kueue.x-k8s.io/prebuilt-workload-name` annotation, then the label of the same name, and then the pod-group name. A Pod without a `controller-uid` label and without a Workload name is skipped[^cmd-kueueviz-backend-handlers-workloads_dashboard.go].

## Workload detail: ClusterQueue and preemption restored

After the move to the typed client (pr-7663) the handlers returned bare objects. The workload detail handler `fetchWorkloadDetails` dropped `clusterQueueName` and `preemption`, so the page showed no ClusterQueue and linked to `/cluster-queue/undefined` ([issue #16275](https://github.com/kubernetes-sigs/kueue/issues/16275)). Fixed by #16279, shipped in v0.20.1 and v0.19.8[^pr-16608][^pr-16905][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

**Update (2026-12-14):** the "Preempted" column of the Workloads page always showed "No", and "Preemption Reason" always showed "N/A", because the frontend read `workload.preemption`, which a Workload does not have. PR #20921 fixes issue #16276: the columns now read the `Preempted` condition in `status.conditions`. `getPreemptionReason` returns the reason of the first `Preempted` condition with status `True`[^pr-20921][^issue-16276][^cmd-kueueviz-frontend-src-utils-workloadStatus.ts]. **Correction (2026-10-21):** this page earlier named pr-17104 as the fix for issue-16276; pr-17104 fixes the Status column (issue-17102), not the Preempted column. Backend tests run in CI[^pr-16257]; the frontend image build retries `npm install` and backend tests retry `go mod download` against transient network failures (pr-16719, pr-16724). Backports: PR #21040 (release-0.21)[^pr-21040] and PR #21128 (release-0.20)[^pr-21128].

## UI fixes in this window (2026-10)

| Symptom | Fix | main PR | Release |
|---|---|---|---|
| Workload Status column shows `QuotaReserved` (the first condition type) for every Workload | `getWorkloadStatus` (`frontend/src/utils/workloadStatus.ts`) mirrors `workload.Status` in `pkg/workload`, which `kueuectl list workload` uses: `Finished`, then `Admitted`, then `QuotaReserved`, else `Pending`. Used by the Workloads page and the LocalQueue detail table (issue-17102) | pr-17104 | v0.20.2 (pr-17191) / v0.19.9 (pr-17192) |
| Workload details page fails for a Workload whose LocalQueue was deleted | `fetchWorkloadDetails` treats a NotFound LocalQueue as missing: the ClusterQueue comes from `status.admission` if admitted, else `Unknown`; other lookup errors are still returned (issue-17103) | pr-17105 | **v0.20.3 / v0.19.10** (#17275, #17364) |
| Local Queues / Cluster Queues / Cohorts / Resource Flavors pages spin forever on an empty cluster | backend returns `[]` instead of `null` (see above) | pr-16739 | v0.20.2 (pr-17175) / v0.19.9 (pr-17179) |
| "N/A" links to `/cluster-queue/undefined`, "Unknown" to `/cluster-queue/Unknown`, a cohort-less ClusterQueue to `/cohort/` | missing names render as plain text (issue-17232) | pr-17235 | **v0.20.3 / v0.19.10** (#17405, #17406) |
| ResourceFlavor detail shows "None" for node labels and taints | the backend sent `tolerations` and `taints`, but the page reads `nodeLabels`/`nodeTaints`; `fetchResourceFlavorDetails` now sends `nodeLabels`, `nodeTaints`, `tolerations` (the unused `taints` key was dropped) (issue-17270) | pr-17272 | **v0.20.3 / v0.19.10** (#17329, #17489) |
| Preempted-Workload tooltip never links to the preemptor | Kueue writes `(UID: <uid>, JobUID: <job-uid>)` (`preemptionMessage` in `pkg/scheduler/preemption/preemption.go`) but the frontend matched `(UID: <uid>)`; and `workloads_by_uid` mapped a UID to the name only. The pattern now matches `(UID: <uid>`, `workloads_by_uid` maps to `<namespace>/<name>` (built with `ctrlclient.ObjectKeyFromObject`, pr-17491), and unknown UIDs stay unlinked (issue-17271) | pr-17273 | **v0.20.3 / v0.19.10** (#17428, #17490) |
| Expanding a dashboard row expands same-named Workloads in other namespaces | the dashboard rows are keyed by namespace and name via `workloadKey`. The LocalQueue rows of the ClusterQueue detail page also use `<namespace>/<name>`, but not `workloadKey`[^cmd-kueueviz-frontend-src-pages-ClusterQueueDetail.jsx] (issue-17492) | pr-17493 | v0.21.0[^CHANGELOG-CHANGELOG-0.21.md-L458] |
| Workload owner always "N/A" on the detail page and in the Workloads tooltip | the frontend read `workload.ownerReferences`; it now reads `metadata.ownerReferences`. The events table, which keyed rows by `event.name`, now keys them by `metadata.uid`. The tests are in `WorkloadDetail.test.jsx` and `Workloads.test.jsx`. The PR description names a `WorkloadDetailOwner.test.jsx` file, but review moved the test (issue-17532)[^pr-17536] | pr-17536 | **v0.20.4 / v0.19.11** (pr-17667, pr-17669)[^CHANGELOG-CHANGELOG-0.20.md-L451][^CHANGELOG-CHANGELOG-0.19.md-L284] |
| ResourceFlavor details fetched the flavor twice | `fetchResourceFlavorDetails` passes the node labels from its first read to `getNodesForFlavor`, which used to re-`Get` the flavor. `TestFetchResourceFlavorDetailsGetsFlavorOnce` counts the reads. The flavor and the nodes it matches now come from one read, so a flavor edited between the two reads can no longer show nodes that do not match it (issue-17533) | pr-17537 | backports pr-17555 / pr-17568 merged 2026-10-21, before the 2026-10-22 cut, so they are in v0.20.3 / v0.19.10. They are not in the changelog because the release note is `NONE` |

Cleanup: the unused `WorkloadsList.jsx`, whose link lacked the namespace, was removed (pr-17236; issue-17233). Unit tests now cover the LocalQueue, namespace and flavor handlers, including per-namespace authorization, `hasClusterAccess` and `omittedPanels` (pr-16278; backports pr-17184, pr-17212).

Rule for frontend links: Workload and LocalQueue names are unique only within a namespace, so every route, React key and lookup map must use `<namespace>/<name>`. Related rule from pr-17536: Kubernetes object fields such as `ownerReferences`, `name` and `uid` live under `metadata`. A frontend that reads them from the top level gets `undefined` and silently falls back to "N/A". React keys should use `metadata.uid`.

Known limitation on main: pages show the data of the previous object after a switch to another object[^issue-17531]. PR #17535 proposes a fix. Pod Sets Count showed the Pod count of the first PodSet (issue-17534). PR #17538 fixed it: the Workloads page and the Workload detail page show `spec.podSets.length`[^pr-17538][^cmd-kueueviz-frontend-src-pages-WorkloadDetail.jsx]. The owner-reference bug (issue-17532) is fixed by pr-17536 (above).

## Ownership

`cmd/kueueviz/OWNERS` and `test/e2e/kueueviz/OWNERS` list one scoped **reviewers** entry: the `kueueviz-reviewers` alias. On main, the alias has `danylott` and `mykysha`[^cmd-kueueviz-OWNERS][^OWNERS_ALIASES]. History: `akram` was a reviewer since #5248, and pr-17791 added `danylott` (2026-10-27). pr-18349 replaced the names with the alias. Approval still comes from the root aliases. danylott's nomination cites 18 KueueViz PRs as assigned reviewer, including the authorization fixes above (pr-17088, pr-17143, pr-17207, pr-17246, pr-17249)[^pr-17791][^cmd-kueueviz-OWNERS]. See [review-practices](review-practices.md#owners-files-and-aliases).

## ClusterQueue detail: LocalQueues without reservation data (pr-19063)

The ClusterQueue detail page rendered each LocalQueue link inside its reservation resource rows, so a LocalQueue with no reservation resources vanished from the table, and if its first flavor had no resources the remaining rows lost the link. It now shows a fallback row with the namespace-qualified link and "No reservation data"; with data, the link is attached to the first populated flavor and spans its rows (backports pr-19507, pr-19508). Cohorts in a parent cycle are also kept in the tree view (pr-18917, pr-18918)[^pr-19063].

## Implicit Cohorts (pr-17778)

Cohorts referenced by a ClusterQueue or another Cohort without a `Cohort` object were missing from the Cohorts page and failed to open; they are now listed and open. Picks: pr-20469 (0.21), pr-20468 (0.20)[^pr-20468][^pr-20469].

## Auth bypass through a client-supplied `Upgrade: websocket` header (pr-20585; picks pr-20599 / pr-20601)

`AbortWithWebSocketAwareStatus` deferred an authentication or authorization rejection when the request had the `Upgrade: websocket` header. It stored the rejection in `ContextKeyWSError` and `ContextKeyWSStatus`. The client controls that header. Handlers that are not WebSocket handlers, for example `GET /api/:resourceType/:name`, never read those keys. Thus, in `TokenReview` mode, a client could skip authentication and authorization when it added the header. The fix makes these changes:

- Deferred WebSocket error handling (`isWebSocketUpgrade`) applies only to routes under the `/ws/` prefix **with** `Upgrade: websocket`. All other routes stop at once with HTTP 401, 403 or 503.
- If `ContextKeyWSError` is already set, `gvksWithAuthorizedSecondaryWatches` skips the SubjectAccessReview checks for secondary watches. A rejected WebSocket no longer sends SARs with an empty identity. Its close code `WSCloseUnauthorized` (4001) no longer changes to `WSCloseServiceUnavailable` (4002).
- `AuthModeDisabled` does not change. The regression tests are `TestAuthMiddlewareFlow`, `TestGetResourceDeniesUnauthorizedCaller` and `TestWebSocketRoutesRejectUnauthenticatedRequests`.

The fix is picked to release-0.21 and release-0.20. These are the two release lines that have per-user authorization[^pr-20585][^pr-20599][^pr-20601].

## Related pages

- [experimental-tools](experimental-tools.md) — other tools outside the main binary.
- [visibility-api](visibility-api.md) — the separate pending-workload API (not used by KueueViz).
- [metrics](metrics.md) — alternate Prometheus-based visibility.
- [cluster-queue](cluster-queue.md), [cohort](cohort.md) — core entities shown.
- [security-authn-authz](security-authn-authz.md) — SubjectAccessReview pattern used by the backend.

[^pr-16522]: [PR #16522](https://github.com/kubernetes-sigs/kueue/pull/16522)
[^pr-15293]: [PR #15293](https://github.com/kubernetes-sigs/kueue/pull/15293)
[^pr-15242]: [PR #15242](https://github.com/kubernetes-sigs/kueue/pull/15242)
[^pr-15591]: [PR #15591](https://github.com/kubernetes-sigs/kueue/pull/15591)
[^pr-15696]: [PR #15696](https://github.com/kubernetes-sigs/kueue/pull/15696)
[^pr-15574]: [PR #15574](https://github.com/kubernetes-sigs/kueue/pull/15574)
[^pr-15863]: [PR #15863](https://github.com/kubernetes-sigs/kueue/pull/15863)
[^issue-15669]: [issue #15669](https://github.com/kubernetes-sigs/kueue/issues/15669)
[^cmd-kueueviz-backend-middleware-auth.go]: [`cmd/kueueviz/backend/middleware/auth.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/backend/middleware/auth.go)
[^cmd-kueueviz-backend-handlers-handlers.go]: [`cmd/kueueviz/backend/handlers/handlers.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/backend/handlers/handlers.go)
[^pr-17246]: [PR #17246](https://github.com/kubernetes-sigs/kueue/pull/17246)
[^pr-17088]: [PR #17088](https://github.com/kubernetes-sigs/kueue/pull/17088)
[^issue-17073]: [issue #17073](https://github.com/kubernetes-sigs/kueue/issues/17073)
[^issue-17178]: [issue #17178](https://github.com/kubernetes-sigs/kueue/issues/17178)
[^pr-17249]: [PR #17249](https://github.com/kubernetes-sigs/kueue/pull/17249)
[^issue-17248]: [issue #17248](https://github.com/kubernetes-sigs/kueue/issues/17248)
[^pr-17143]: [PR #17143](https://github.com/kubernetes-sigs/kueue/pull/17143)
[^issue-17142]: [issue #17142](https://github.com/kubernetes-sigs/kueue/issues/17142)
[^pr-17207]: [PR #17207](https://github.com/kubernetes-sigs/kueue/pull/17207)
[^pr-17906]: [PR #17906](https://github.com/kubernetes-sigs/kueue/pull/17906)
[^pr-17908]: [PR #17908](https://github.com/kubernetes-sigs/kueue/pull/17908)
[^pr-18014]: [PR #18014](https://github.com/kubernetes-sigs/kueue/pull/18014)
[^pr-18349]: [PR #18349](https://github.com/kubernetes-sigs/kueue/pull/18349)
[^pr-18678]: [PR #18678](https://github.com/kubernetes-sigs/kueue/pull/18678)
[^pr-18633]: [PR #18633](https://github.com/kubernetes-sigs/kueue/pull/18633)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-17135]: [PR #17135](https://github.com/kubernetes-sigs/kueue/pull/17135)
[^pr-17230]: [PR #17230](https://github.com/kubernetes-sigs/kueue/pull/17230)
[^pr-13970]: [PR #13970](https://github.com/kubernetes-sigs/kueue/pull/13970)
[^pr-16392]: [PR #16392](https://github.com/kubernetes-sigs/kueue/pull/16392)
[^pr-16739]: [PR #16739](https://github.com/kubernetes-sigs/kueue/pull/16739)
[^pr-16394]: [PR #16394](https://github.com/kubernetes-sigs/kueue/pull/16394)
[^pr-16696]: [PR #16696](https://github.com/kubernetes-sigs/kueue/pull/16696)
[^pr-16849]: [PR #16849](https://github.com/kubernetes-sigs/kueue/pull/16849)
[^pr-16608]: [PR #16608](https://github.com/kubernetes-sigs/kueue/pull/16608)
[^pr-16905]: [PR #16905](https://github.com/kubernetes-sigs/kueue/pull/16905)
[^pr-16257]: [PR #16257](https://github.com/kubernetes-sigs/kueue/pull/16257)
[^pr-17791]: [PR #17791](https://github.com/kubernetes-sigs/kueue/pull/17791)
[^cmd-kueueviz-OWNERS]: [`cmd/kueueviz/OWNERS`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueueviz/OWNERS)
[^pr-19063]: [PR #19063](https://github.com/kubernetes-sigs/kueue/pull/19063)
[^pr-20468]: [PR #20468](https://github.com/kubernetes-sigs/kueue/pull/20468)
[^pr-20469]: [PR #20469](https://github.com/kubernetes-sigs/kueue/pull/20469)
[^pr-20585]: [PR #20585](https://github.com/kubernetes-sigs/kueue/pull/20585)
[^pr-20599]: [PR #20599](https://github.com/kubernetes-sigs/kueue/pull/20599)
[^pr-20601]: [PR #20601](https://github.com/kubernetes-sigs/kueue/pull/20601)
[^cmd-kueueviz-backend-main.go]: [`cmd/kueueviz/backend/main.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/main.go)
[^cmd-kueueviz-backend-kubernetes_client.go]: [`cmd/kueueviz/backend/kubernetes_client.go#L92`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/kubernetes_client.go#L92)
[^cmd-kueueviz-frontend-Dockerfile]: [`cmd/kueueviz/frontend/Dockerfile#L45`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/frontend/Dockerfile#L45)
[^cmd-kueueviz-backend-handlers-handlers.go-L62]: [`cmd/kueueviz/backend/handlers/handlers.go#L62`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/handlers/handlers.go#L62)
[^cmd-kueueviz-backend-handlers-websocket_handler.go-L43]: [`cmd/kueueviz/backend/handlers/websocket_handler.go#L43`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/handlers/websocket_handler.go#L43)
[^cmd-kueueviz-backend-handlers-handlers.go-L56]: [`cmd/kueueviz/backend/handlers/handlers.go#L56`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/handlers/handlers.go#L56)
[^cmd-kueueviz-backend-handlers-dashboard_pagination.go]: [`cmd/kueueviz/backend/handlers/dashboard_pagination.go#L28`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/handlers/dashboard_pagination.go#L28)
[^cmd-kueueviz-backend-config-server.go]: [`cmd/kueueviz/backend/config/server.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/config/server.go)
[^cmd-kueueviz-backend-main.go-L121]: [`cmd/kueueviz/backend/main.go#L121`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/main.go#L121)
[^cmd-kueueviz-backend-middleware-cors.go]: [`cmd/kueueviz/backend/middleware/cors.go#L63`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueueviz/backend/middleware/cors.go#L63)
[^pr-19388]: [PR #19388](https://github.com/kubernetes-sigs/kueue/pull/19388)
[^pr-20921]: [PR #20921](https://github.com/kubernetes-sigs/kueue/pull/20921)
[^issue-16276]: [Issue #16276](https://github.com/kubernetes-sigs/kueue/issues/16276)
[^cmd-kueueviz-frontend-src-utils-workloadStatus.ts]: [`cmd/kueueviz/frontend/src/utils/workloadStatus.ts#L42-L45`](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/cmd/kueueviz/frontend/src/utils/workloadStatus.ts#L42-L45)
[^pr-21040]: [PR #21040](https://github.com/kubernetes-sigs/kueue/pull/21040)
[^cmd-kueueviz-backend-handlers-workloads_dashboard.go]: [`cmd/kueueviz/backend/handlers/workloads_dashboard.go#L338`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueueviz/backend/handlers/workloads_dashboard.go#L338)
[^OWNERS_ALIASES]: [`OWNERS_ALIASES#L24`](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/OWNERS_ALIASES#L24)
[^issue-17531]: [Issue #17531](https://github.com/kubernetes-sigs/kueue/issues/17531)
[^pr-17538]: [PR #17538](https://github.com/kubernetes-sigs/kueue/pull/17538)
[^cmd-kueueviz-frontend-src-pages-WorkloadDetail.jsx]: [`cmd/kueueviz/frontend/src/pages/WorkloadDetail.jsx#L129`](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/cmd/kueueviz/frontend/src/pages/WorkloadDetail.jsx#L129)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/CHANGELOG/CHANGELOG-0.21.md#L300)
[^charts-kueue-templates-kueueviz-frontend-configmap.yaml]: [`charts/kueue/templates/kueueviz/frontend-configmap.yaml#L17`](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/charts/kueue/templates/kueueviz/frontend-configmap.yaml#L17)
[^cmd-kueueviz-backend-handlers-workloads.go]: [`cmd/kueueviz/backend/handlers/workloads.go#L104`](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/cmd/kueueviz/backend/handlers/workloads.go#L104)
[^pr-21128]: [PR #21128](https://github.com/kubernetes-sigs/kueue/pull/21128)
[^pr-21284]: [PR #21284](https://github.com/kubernetes-sigs/kueue/pull/21284)
[^pr-21208]: [PR #21208](https://github.com/kubernetes-sigs/kueue/pull/21208)
[^pr-20954]: [PR #20954](https://github.com/kubernetes-sigs/kueue/pull/20954)
[^pr-21160]: [PR #21160](https://github.com/kubernetes-sigs/kueue/pull/21160)
[^pr-21242]: [PR #21242](https://github.com/kubernetes-sigs/kueue/pull/21242)
[^cmd-kueueviz-frontend-src-types-kueue.ts]: [`cmd/kueueviz/frontend/src/types/kueue.ts#L19-L25`](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/cmd/kueueviz/frontend/src/types/kueue.ts#L19-L25)
[^cmd-kueueviz-frontend-package.json]: [`cmd/kueueviz/frontend/package.json#L8-L22`](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/cmd/kueueviz/frontend/package.json#L8-L22)
[^hack-make-verify.mk]: [`hack/make/verify.mk#L509-L523`](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/hack/make/verify.mk#L509-L523)
[^pr-21446]: [PR #21446](https://github.com/kubernetes-sigs/kueue/pull/21446)
[^pr-17536]: [PR #17536](https://github.com/kubernetes-sigs/kueue/pull/17536)
[^issue-10105]: [Issue #10105](https://github.com/kubernetes-sigs/kueue/issues/10105)
[^pr-14788]: [PR #14788](https://github.com/kubernetes-sigs/kueue/pull/14788)
[^cmd-kueueviz-frontend-src-hooks-useWebSocket.ts]: [`cmd/kueueviz/frontend/src/hooks/useWebSocket.ts#L100-L144`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/cmd/kueueviz/frontend/src/hooks/useWebSocket.ts#L100-L144)
[^cmd-kueueviz-backend-handlers-api_handlers.go]: [`cmd/kueueviz/backend/handlers/api_handlers.go#L49-L95`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/cmd/kueueviz/backend/handlers/api_handlers.go#L49-L95)
[^charts-kueue-values.schema.json]: [`charts/kueue/values.schema.json#L26-L57`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/charts/kueue/values.schema.json#L26-L57)
[^cmd-kueueviz-frontend-src-pages-ClusterQueueDetail.jsx]: [`cmd/kueueviz/frontend/src/pages/ClusterQueueDetail.jsx#L326-L330`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/cmd/kueueviz/frontend/src/pages/ClusterQueueDetail.jsx#L326-L330)
[^CHANGELOG-CHANGELOG-0.19.md-L284]: [`CHANGELOG/CHANGELOG-0.19.md#L284`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/CHANGELOG/CHANGELOG-0.19.md#L284)
[^CHANGELOG-CHANGELOG-0.20.md-L451]: [`CHANGELOG/CHANGELOG-0.20.md#L451-L452`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/CHANGELOG/CHANGELOG-0.20.md#L451-L452)
[^CHANGELOG-CHANGELOG-0.21.md-L458]: [`CHANGELOG/CHANGELOG-0.21.md#L457-L458`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/CHANGELOG/CHANGELOG-0.21.md#L457-L458)
