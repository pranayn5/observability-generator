"""Generates Grafana dashboards and SLO definitions."""
from typing import List
from jinja2 import Template
from ..models.slo import SLI, SLO
from ..models.architecture import Architecture


class GrafanaGenerator:
    """Generates Grafana dashboards and SLO configurations."""
    
    SLO_DASHBOARD_TEMPLATE = """{
  "dashboard": {
    "title": "SLO Dashboard - {{ application_name }}",
    "panels": [
{% for slo in slos %}
      {
        "title": "{{ slo.name }}",
        "targets": [
          {
            "expr": "{{ slo.sli }}",
            "legendFormat": "{{ slo.service }}"
          }
        ],
        "type": "graph"
      },
{% endfor %}
    ]
  }
}
"""
    
    @staticmethod
    def generate_slo_dashboard(slos: List[SLO], application_name: str) -> str:
        """Generate Grafana SLO dashboard JSON."""
        template = Template(GrafanaGenerator.SLO_DASHBOARD_TEMPLATE)
        return template.render(slos=slos, application_name=application_name)
    
    @staticmethod
    def generate_sli_queries(slis: List[SLI]) -> List[dict]:
        """Generate SLI query definitions for Grafana."""
        return [
            {
                "name": sli.name,
                "query": sli.query,
                "service": sli.service,
                "description": sli.description
            }
            for sli in slis
        ]

