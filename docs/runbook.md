# FreshCart Production Runbook (Phase 11)

## 1. Triage Matrix
- **Pending Pods**: Check node allocatable CPU/memory, `workload=batch:NoSchedule` taints vs. tolerations/nodeAffinity, and `WaitForFirstConsumer` PVC AZ availability.
- **CrashLoopBackOff**: Inspect `kubectl logs --previous`, verify DB/secret env vars (`postgres-secret`, `freshcart-config`), and check `BREAK_READY` or startup command errors.
- **ImagePullBackOff**: Verify ECR image tag immutability (`1.0.0`, `1.1.0`, `1.2.0`, `16-alpine`, `8.10.1`), pull permissions, and `us-east-1` registry URI.
- **PVC / EBS Issues**: Check `gp3-encrypted` StorageClass, `PVC` status (`Bound`), and single-AZ EBS attachment lock when a node or Spot instance terminates (`postgres-0` stays pinned to its AZ).
- **ALB 503**: Confirm target pods pass `/readyz` (`HTTP 200`), `target-type: ip` endpoints are registered, and `preStop` + ALB deregistration delay allow in-flight requests to drain during upgrades or drains.
- **NetworkPolicy / RBAC Blocks**: Confirm `default-deny-all` and `default-deny-platform` allow required ports (`8080`, `8000`, `5432`, `53` TCP/UDP) only for labeled pods, and verify least-privilege RBAC denials return `Forbidden` (`403` / RBAC error).

## 2. Resilience & Restore Drills
- **Continuous Probe Loop**: Run `while true; do curl -s -o /dev/null -w "%{http_code}\n" http://$ALB/api/info; sleep 0.2; done` and target `0` non-200 responses across pod kills, `1.0.0 -> 1.1.0` upgrades, and node drains (`kubectl drain --ignore-daemonsets` protected by `PDB`, followed by `kubectl uncordon`).
- **Database Backup & Restore (`gunzip | psql`)**:
  `gunzip -c /backups/freshcart-<timestamp>.sql.gz | psql -h "$DB_HOST" -p "$DB_PORT" -U "$POSTGRES_USER" -d "$POSTGRES_DB"`
