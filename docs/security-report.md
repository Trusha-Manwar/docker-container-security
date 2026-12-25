

# Docker & Container Security Report

**Project ID:** CD-001  
**Project:** Production Docker & Container Security

## 1. Objective

To build a secure and production-oriented container workflow using Docker, Docker Compose, vulnerability scanning, runtime monitoring, and signed container images.

## 2. Security Implementations

### Docker Image Security
- Multi-stage Docker build.
- Python Alpine runtime image.
- Non-root user (`appuser`).
- BuildKit cache mount.
- Health check configured.

### Vulnerability Management
- Trivy integrated with GitHub Actions.
- CRITICAL vulnerability scanning.
- CycloneDX SBOM generation.
- SBOM uploaded as a workflow artifact.

### Production Runtime Security
- Read-only root filesystem.
- Linux capabilities dropped.
- `no-new-privileges` enabled.
- Nginx given only required capabilities.

### Runtime Monitoring
- Falco 0.45.2 tested in Docker Desktop WSL2.
- Syscall event capture verified.
- Zero event drops observed during the initial capture test.
- Custom Falco rule created to detect shell execution inside containers.
- Custom security alert successfully triggered and verified.
- Runtime detection evidence saved in the screenshots directory.

### Registry and Image Signing
- Image published to GitHub Container Registry.
- Automated publishing through GitHub Actions.
- Cosign keyless signing enabled.
- Local signature verification successful.
- Transparency log and certificate checks passed.

## 3. CI/CD Validation

| Workflow | Latest Result |
|---|---|
| Docker Build CI | Success |
| Trivy Security Scan | Success |
| Publish Docker Image to GHCR | Success |

## 4. Container Image

`ghcr.io/trusha-manwar/docker-container-security:latest`

## 5. Verification Results

- GHCR image pull: Successful.
- Cosign signature verification: Successful.
- Docker Compose production services: Started successfully.
- API health endpoint: Healthy.
- Production security configuration: Verified.
- Falco custom shell detection: Successfully triggered.

## 6. Evidence Collection

- GitHub Actions workflow screenshots.
- Nginx health-check screenshot.
- Falco custom runtime security alert screenshots.
- Custom Falco detection rule file: `falco_rules.local.yaml`.

## 7. Conclusion

The project demonstrates container image optimization, automated vulnerability scanning, production Compose security controls, runtime threat detection, registry publishing, and cryptographic image signing. The core Docker security implementations and CI/CD workflows have been successfully validated.


