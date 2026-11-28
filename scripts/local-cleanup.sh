#!/usr/bin/env bash
kind delete cluster --name sentinelops || true
echo "🧹 Local Kind cluster deleted."
