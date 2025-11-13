# Quick Start Guide

## Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

## Basic Usage

1. **Prepare your architecture file** (see `examples/architecture.yaml`)
2. **Prepare your NFR file** (see `examples/nfr.yaml`)
3. **Run the generator**:

```bash
python main.py \
  --architecture examples/architecture.yaml \
  --nfr examples/nfr.yaml \
  --output-dir ./output
```

## Example Output

After running, you'll find in the `output/` directory:

- `prometheus_alerts.yaml` - Prometheus alert rules
- `grafana_slo_dashboard.json` - Grafana dashboard
- `slo_definitions.yaml` - Complete SLO/SLI definitions

## Testing

Run the test script to verify everything works:

```bash
python test_example.py
```

## Next Steps

1. Review the generated configurations
2. Import `prometheus_alerts.yaml` into Prometheus
3. Import `grafana_slo_dashboard.json` into Grafana
4. Adjust alert thresholds as needed for your environment

