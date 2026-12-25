

# Production Docker & Container Security

**Project ID:** CD-001  
**Focus:** DevOps | Docker | Container Security | CI/CD

## Overview

A production-oriented container security project demonstrating optimized Docker builds, non-root execution, vulnerability scanning, Docker Compose environments, runtime monitoring, and secure container image publishing.

## Technology Stack

- Docker and Docker Compose
- Python, FastAPI
- Nginx
- PostgreSQL and Redis
- Trivy vulnerability scanner
- Falco runtime security monitoring
- GitHub Actions
- GitHub Container Registry (GHCR)
- Cosign (Sigstore)

## Implementation

### 1. Multi-Stage Docker Build

- Python 3.12 Alpine base image.
- Separate builder and runtime stages.
- BuildKit pip cache mount.
- Non-root application user.
- Docker health check.
- `.dockerignore` configuration.

### 2. Image Security Scanning

- Trivy vulnerability scanning in GitHub Actions.
- CRITICAL vulnerability check.
- CycloneDX SBOM generation.
- SBOM uploaded as a workflow artifact.

### 3. Docker Compose Environments

- FastAPI application.
- PostgreSQL and Redis services.
- Nginx reverse proxy.
- Development and production Compose configurations.
- Health checks and persistent volumes.

### 4. Production Container Security

- Read-only root filesystem.
- Dropped Linux capabilities.
- `no-new-privileges` security option.
- Restricted Nginx capabilities.

### 5. Runtime Security Monitoring

- Falco deployed for syscall monitoring.
- Custom Falco rule created to detect shell execution inside containers.
- Runtime security alerts successfully triggered and verified.
- Syscall event capture tested in Docker Desktop WSL2.
- Falco evidence screenshots included in the repository.

### 6. Container Registry and Image Signing

- Docker image published to GHCR.
- GitHub Actions automated image publishing.
- Cosign keyless image signing.
- Signature successfully verified using the GitHub Actions OIDC identity.

## Container Image

`ghcr.io/trusha-manwar/docker-container-security:latest`

## CI/CD Workflows

- Docker Build CI
- Trivy Security Scan
- Publish Docker Image to GHCR with Cosign signing

All three workflows passed in the latest verified run.

## Verification

The GHCR image was pulled successfully and its Cosign signature was verified. The signature claims and transparency log checks passed.

Falco custom shell detection was also tested successfully, with runtime alerts visible in the Falco output.

## Repository

[GitHub Repository](https://github.com/Trusha-Manwar/docker-container-security)

## Project Status

Core Docker, CI/CD, vulnerability scanning, runtime security monitoring, GHCR publishing, and Cosign image signing implementations are completed. Evidence screenshots are included in the repository.


