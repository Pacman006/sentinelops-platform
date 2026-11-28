# SentinelOps — Intermediate AWS DevOps & GitOps Platform

End-to-end cloud-native microservice platform demonstrating real-world automation, FinOps cost control, GitOps delivery, progressive Canary rollouts, secret synchronization, and centralized observability.

## Architecture Overview
1. **Application & Containerization:** FastAPI microservice (`/health`, `/work`, `/fault/{state}`, `/metrics`) packaged as a non-root multi-stage Docker container.
2. **Infrastructure as Code (Terraform):** Remote S3 state backend (`terraform/bootstrap`) + custom VPC, public subnet (zero NAT Gateway cost), Amazon ECR, AWS Secrets Manager, and Free-Tier `t3.micro` EC2 running K3s (`terraform/environments/dev`).
3. **CI/CD Pipeline (GitHub Actions):** Automated `pytest`, Docker build, **Trivy** CVE scanning, keyless IAM OIDC push to Amazon ECR, and automated GitOps tag promotion.
4. **GitOps & Progressive Delivery:** **ArgoCD** syncs the Helm chart from `sentinelops-gitops`; **Argo Rollouts** executes Canary deployments (`20% -> 50% -> 100%`) gated by **Prometheus** error-rate queries.
5. **Auto-Scaling & Secrets:** **HPA** scales pods (`2–6` replicas at 65% CPU), while **External Secrets Operator** syncs credentials from AWS Secrets Manager.
6. **Observability:** **Prometheus + Alertmanager + Grafana** for metrics/alerts and **Grafana Loki + Promtail** for lightweight centralized logging.

## Quickstart (Zero-Cost Local Mode)
```bash
# 1. Test & build container
python3 -m venv .venv && source .venv/bin/activate
pip install -r app/requirements.txt -r app/requirements-dev.txt
PYTHONPATH=. pytest tests/
docker build -t sentinelops:v1 .

# 2. Start local Kind cluster & deploy Helm chart
bash scripts/local-cluster.sh
kind load docker-image sentinelops:v1 --name sentinelops
kubectl create namespace sentinelops
kubectl create secret generic sentinelops-secret --from-literal=DB_PASSWORD="SuperSecretDemoPassword123!" -n sentinelops
helm upgrade --install sentinelops ./helm/sentinelops -n sentinelops -f ./helm/sentinelops/values-local.yaml
```

## AWS Cloud Deployment (Free-Tier Friendly)
```bash
cd terraform/bootstrap && terraform init && terraform apply -auto-approve
cd ../environments/dev && terraform init && terraform apply -auto-approve
# Tear down immediately after testing:
terraform destroy -auto-approve
```
