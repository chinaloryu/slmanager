# Short Link Manager Helm Chart

This Helm chart deploys the Short Link Manager application on Kubernetes.

## Prerequisites

- Kubernetes 1.19+
- Helm 3.2.0+
- MetalLB configured in the cluster (for LoadBalancer service type)

## Installing the Chart

To install the chart with the release name `my-release`:

```bash
helm install my-release ./slmanager-chart
```

## Uninstalling the Chart

To uninstall/delete the release:

```bash
helm delete my-release
```

## Configuration

The following table lists the configurable parameters of the chart and their default values.

| Parameter | Description | Default |
| --------- | ----------- | ------- |
| `replicaCount` | Number of replicas to deploy | `1` |
| `image.repository` | Image repository | `slmanager` |
| `image.pullPolicy` | Image pull policy | `IfNotPresent` |
| `image.tag` | Image tag (defaults to chart appVersion) | `""` |
| `container.port` | Container port | `5000` |
| `service.type` | Kubernetes service type | `LoadBalancer` |
| `service.port` | Service port | `80` |
| `service.targetPort` | Target port | `5000` |
| `ingress.enabled` | Enable ingress | `true` |
| `ingress.className` | Ingress class name | `metallb` |
| `ingress.hosts` | Ingress hosts | `slmanager.local` |
| `resources` | CPU/Memory resource requests/limits | `{}` |
| `livenessProbe` | Liveness probe configuration | `HTTP GET / on port 5000` |
| `readinessProbe` | Readiness probe configuration | `HTTP GET / on port 5000` |

## MetalLB Integration

This chart is configured to work with MetalLB. The service type is set to `LoadBalancer`, which MetalLB can manage to provide external IP addresses.

To use a specific IP address with MetalLB, you can add an annotation to the service:

```yaml
service:
  annotations:
    metallb.universe.tf/loadBalancer-ip: "192.168.1.100"
```