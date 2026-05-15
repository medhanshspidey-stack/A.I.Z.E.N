---
title: Deployment
description: Deploy AIZEN in production environments
---

# Deployment

AIZEN supports multiple deployment strategies for different environments
and scales.

## Docker

The recommended way to deploy AIZEN in production. Multi-stage builds
with CPU and GPU (NVIDIA CUDA, AMD ROCm) variants.

[:octicons-arrow-right-24: Docker deployment](docker.md)

## systemd (Linux)

Run AIZEN as a managed system service on Linux servers.

[:octicons-arrow-right-24: systemd setup](systemd.md)

## launchd (macOS)

Register AIZEN as a launch agent on macOS.

[:octicons-arrow-right-24: launchd setup](launchd.md)

## API Server

Run AIZEN as an OpenAI-compatible HTTP server via `aizen serve`.

[:octicons-arrow-right-24: API server guide](api-server.md)
