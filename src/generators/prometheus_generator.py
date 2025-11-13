"""Generates Prometheus configuration."""
from typing import List
from jinja2 import Template
from ..models.slo import AlertRule


class PrometheusGenerator:
    """Generates Prometheus alert rules configuration."""
    
    ALERT_RULES_TEMPLATE = """groups:
- name: {{ group_name }}
  interval: 30s
  rules:
{% for alert in alerts %}
  - alert: {{ alert.name }}
    expr: "{{ alert.expr }}"
    for: {{ alert.for_duration }}
    labels:
      severity: {{ alert.severity }}
{% for key, value in alert.labels.items() %}
      {{ key }}: "{{ value }}"
{% endfor %}
    annotations:
{% for key, value in alert.annotations.items() %}
      {{ key }}: "{{ value }}"
{% endfor %}
{% endfor %}
"""
    
    @staticmethod
    def generate_alert_rules(alerts: List[AlertRule], group_name: str = "observability_alerts") -> str:
        """Generate Prometheus alert rules YAML."""
        template = Template(PrometheusGenerator.ALERT_RULES_TEMPLATE)
        return template.render(alerts=alerts, group_name=group_name)

