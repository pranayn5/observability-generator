#!/usr/bin/env python3
"""Main CLI for Observability Generator."""
import click
from pathlib import Path
from src.parsers.architecture_parser import ArchitectureParser
from src.parsers.nfr_parser import NFRParser
from src.generators.slo_generator import SLOGenerator
from src.generators.alert_generator import AlertGenerator
from src.generators.prometheus_generator import PrometheusGenerator
from src.generators.grafana_generator import GrafanaGenerator
import json


@click.command()
@click.option('--architecture', '-a', required=True, type=click.Path(exists=True),
              help='Path to architecture YAML/JSON file')
@click.option('--nfr', '-n', required=True, type=click.Path(exists=True),
              help='Path to NFR YAML/JSON file')
@click.option('--output-dir', '-o', default='./output',
              help='Output directory for generated configurations')
@click.option('--format', '-f', default='yaml', type=click.Choice(['yaml', 'json']),
              help='Output format for configurations')
def generate(architecture, nfr, output_dir, format):
    """Generate observability configurations from architecture and NFRs."""
    
    click.echo("🔍 Parsing architecture and NFRs...")
    
    # Parse inputs
    arch = ArchitectureParser.parse(architecture)
    nfr_data = NFRParser.parse(nfr)
    
    click.echo(f"✅ Architecture parsed: {len(arch.services)} services")
    click.echo(f"✅ NFRs parsed: {len(nfr_data.objectives)} objectives")
    
    # Generate SLOs/SLIs
    click.echo("📊 Generating SLO/SLI definitions...")
    slo_gen = SLOGenerator(arch, nfr_data)
    slis = slo_gen.generate_slis()
    slos = slo_gen.generate_slos()
    
    click.echo(f"✅ Generated {len(slis)} SLIs and {len(slos)} SLOs")
    
    # Generate alerts
    click.echo("🚨 Generating alert rules...")
    alert_gen = AlertGenerator(arch, nfr_data, slos)
    alerts = alert_gen.generate_alerts()
    
    click.echo(f"✅ Generated {len(alerts)} alert rules")
    
    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Generate Prometheus config
    click.echo("📈 Generating Prometheus configuration...")
    prometheus_config = PrometheusGenerator.generate_alert_rules(alerts, f"{arch.application_name}_alerts")
    
    prometheus_file = output_path / "prometheus_alerts.yaml"
    with open(prometheus_file, 'w') as f:
        f.write(prometheus_config)
    click.echo(f"✅ Prometheus alerts written to {prometheus_file}")
    
    # Generate Grafana dashboard
    click.echo("📊 Generating Grafana dashboard...")
    grafana_dashboard = GrafanaGenerator.generate_slo_dashboard(slos, arch.application_name)
    
    grafana_file = output_path / "grafana_slo_dashboard.json"
    with open(grafana_file, 'w') as f:
        f.write(grafana_dashboard)
    click.echo(f"✅ Grafana dashboard written to {grafana_file}")
    
    # Generate SLO/SLI definitions
    click.echo("📋 Generating SLO/SLI definitions...")
    sli_defs = [{"name": s.name, "query": s.query, "service": s.service, "description": s.description} 
                for s in slis]
    slo_defs = [{"name": s.name, "sli": s.sli, "target": s.target, "window": s.window, 
                 "service": s.service, "description": s.description} for s in slos]
    
    definitions = {
        "application": arch.application_name,
        "slis": sli_defs,
        "slos": slo_defs,
        "alerts": [{"name": a.name, "expr": a.expr, "severity": a.severity, "service": a.service} 
                   for a in alerts]
    }
    
    definitions_file = output_path / f"slo_definitions.{format}"
    if format == 'json':
        with open(definitions_file, 'w') as f:
            json.dump(definitions, f, indent=2)
    else:
        import yaml
        with open(definitions_file, 'w') as f:
            yaml.dump(definitions, f, default_flow_style=False, sort_keys=False)
    
    click.echo(f"✅ SLO/SLI definitions written to {definitions_file}")
    
    # Summary
    click.echo("\n" + "="*60)
    click.echo("✨ Observability configuration generation complete!")
    click.echo("="*60)
    click.echo(f"📁 Output directory: {output_path.absolute()}")
    click.echo(f"📊 SLIs: {len(slis)}")
    click.echo(f"🎯 SLOs: {len(slos)}")
    click.echo(f"🚨 Alerts: {len(alerts)}")
    click.echo("="*60)


if __name__ == '__main__':
    generate()

