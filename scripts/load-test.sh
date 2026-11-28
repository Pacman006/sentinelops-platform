#!/usr/bin/env bash
echo "🔥 Generating HTTP traffic to trigger HPA auto-scaling (Ctrl+C to stop)..."
kubectl run load-generator --rm -i --tty --image=busybox --restart=Never -- /bin/sh -c \
  "while true; do wget -q -O- http://sentinelops.sentinelops.svc.cluster.local/work > /dev/null; done"
