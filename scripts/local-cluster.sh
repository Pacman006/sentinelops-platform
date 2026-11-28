#!/usr/bin/env bash
set -euo pipefail
kind create cluster --name sentinelops || true
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
kubectl patch deployment metrics-server -n kube-system --type='json' \
  -p='[{"op": "add", "path": "/spec/template/spec/containers/0/args/-", "value": "--kubelet-insecure-tls"}]'
echo "✅ Local Kind cluster with Metrics Server is ready!"
