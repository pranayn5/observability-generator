# Observability Configuration Generator

A Python tool that automatically generates production-ready observability configurations (SLOs, SLIs, alerts) from application architecture and Non-Functional Requirements (NFRs).

## Features

- 📊 **Architecture Parsing**: Parse application architecture from YAML or JSON
- 🎯 **NFR Processing**: Translate Non-Functional Requirements into actionable observability metrics
- 📈 **SLO/SLI Generation**: Automatically generate Service Level Objectives and Indicators
- 🚨 **Alert Generation**: Create intelligent alert rules based on dependencies and NFRs
- 📉 **Prometheus Integration**: Generate Prometheus alert rule configurations
- 📊 **Grafana Integration**: Generate Grafana dashboard configurations
- 🔗 **Dependency Analysis**: Analyze service dependencies and generate dependency-based alerts

## Installation

```bash
# Clone or navigate to the project directory
cd observability-generator

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python main.py \
  --architecture examples/architecture.yaml \
  --nfr examples/nfr.yaml \
  --output-dir ./output
```

### Options

- `--architecture, -a`: Path to architecture YAML/JSON file (required)
- `--nfr, -n`: Path to NFR YAML/JSON file (required)
- `--output-dir, -o`: Output directory for generated configurations (default: `./output`)
- `--format, -f`: Output format for definitions file - `yaml` or `json` (default: `yaml`)

### Example

```bash
python main.py \
  -a examples/architecture.yaml \
  -n examples/nfr.yaml \
  -o ./observability-configs \
  -f json
```

## Input Format

### Architecture File

The architecture file defines your application's services and their dependencies:

```yaml
application_name: "my-application"
environment: "production"

services:
  - name: "api-service"
    service_type: "api"
    replicas: 3
    endpoints:
      - "/api/v1/users"
    dependencies:
      - target_service: "user-db"
        dependency_type: "database"
        critical: true
    database: "user-db"
```

### NFR File

The NFR file defines your performance and reliability requirements:

```yaml
application_name: "my-application"
sla_tier: "premium"

critical_services:
  - "api-service"
  - "payment-service"

objectives:
  - metric: "latency"
    target_value: 200
    unit: "ms"
    percentile: 95
    window: "30d"
    service: "api-service"
  
  - metric: "error_rate"
    target_value: 0.1
    unit: "%"
    window: "30d"
    service: "api-service"
  
  - metric: "availability"
    target_value: 99.9
    unit: "%"
    window: "30d"
    service: "api-service"
```

### Supported Metrics

- **latency**: Request latency (p50, p95, p99)
- **error_rate**: Error rate percentage
- **availability**: Service availability percentage
- **throughput**: Requests per second
- **resource**: Resource utilization (CPU, memory)

## Output

The tool generates the following files in the output directory:

1. **`prometheus_alerts.yaml`**: Prometheus alert rules configuration
2. **`grafana_slo_dashboard.json`**: Grafana dashboard for SLO monitoring
3. **`slo_definitions.yaml/json`**: Complete SLO/SLI definitions and alert rules

### Generated Alerts

The tool automatically generates:

- **SLO Violation Alerts**: Alert when SLO targets are not met
- **Dependency Alerts**: Alert when critical dependencies are down
- **High Error Rate Alerts**: Alert when error rates exceed thresholds
- **High Latency Alerts**: Alert when latency exceeds targets

## Architecture

```
observability-generator/
├── src/
│   ├── models/          # Data models (Architecture, NFR, SLO, etc.)
│   ├── parsers/         # YAML/JSON parsers
│   └── generators/      # Configuration generators
├── examples/            # Example input files
├── tests/              # Unit tests
├── main.py             # CLI entry point
└── requirements.txt    # Python dependencies
```

## Example Output

### Prometheus Alert Rule

```yaml
groups:
- name: ecommerce-platform_alerts
  interval: 30s
  rules:
  - alert: api-gateway_slo_violation
    expr: (api-gateway_availability) < 0.949
    for: 5m
    labels:
      severity: critical
      service: api-gateway
    annotations:
      summary: SLO violation for api-gateway
      description: Availability SLO for api-gateway. Current value is below 0.949
```

### SLO Definition

```yaml
slos:
  - name: api-gateway_availability_slo
    sli: api-gateway_availability
    target: 0.999
    window: 30d
    service: api-gateway
    description: SLO for availability of api-gateway
```

## Advanced Features

### Custom Alert Thresholds

Alerts are automatically configured with thresholds based on:
- SLO targets (alert at 95% of target)
- Critical service designation
- Dependency criticality

### Dependency Analysis

The tool analyzes service dependencies and generates:
- Dependency health checks
- Critical dependency alerts
- Service impact analysis

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License

