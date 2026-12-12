# Phase 10 — Helm Release Lifecycle & Rollback Runbook

## Local Verification (Floci Mode Active: http://localhost:4567, us-east-1)
- Offline renders (`helm template`) verified tag transitions for `freshcart/api`: `1.0.0` (Rev 1) -> `1.1.0` (Rev 2) -> `1.2.0` (Rev 3, readiness failure drill).
- `api.yaml` and `web.yaml` expose `/healthz` and `/readyz` HTTP probes (`strategy.type: Recreate`).

## Live Cluster Execution Commands (When EKS Connectivity Is Restored)
- Rev 1 (1.0.0):
  `helm upgrade --install freshcart ./charts/freshcart --namespace freshcart --set api.tag=1.0.0 --wait --timeout 5m`
- Rev 2 (1.1.0):
  `helm upgrade --install freshcart ./charts/freshcart --namespace freshcart --set api.tag=1.1.0 --wait --timeout 5m`
- Rev 3 (1.2.0 readiness failure drill):
  `helm upgrade --install freshcart ./charts/freshcart --namespace freshcart --set api.tag=1.2.0 --timeout 2m || true`
  `helm history freshcart --namespace freshcart`
- Rollback to Rev 2 (1.1.0) and verify:
  `helm rollback freshcart 2 --namespace freshcart --wait --timeout 5m`
  `helm history freshcart --namespace freshcart`
