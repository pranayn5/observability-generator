"""Generates alert rules from architecture, NFRs, and SLOs."""
from typing import List
from ..models.architecture import Architecture
from ..models.nfr import NFR, MetricType
from ..models.slo import SLO, AlertRule


class AlertGenerator:
    """Generates Prometheus alert rules."""
    
    def __init__(self, architecture: Architecture, nfr: NFR, slos: List[SLO]):
        self.architecture = architecture
        self.nfr = nfr
        self.slos = slos
    
    def generate_alerts(self) -> List[AlertRule]:
        """Generate alert rules."""
        alerts = []
        
        # Generate alerts from SLOs
        for slo in self.slos:
            # SLO violation alert
            alert = AlertRule(
                name=f"{slo.service}_slo_violation",
                expr=f"({slo.sli}) < {slo.alert_threshold}",
                for_duration="5m",
                severity="critical" if slo.service in self.nfr.critical_services else "warning",
                labels={
                    "service": slo.service,
                    "slo": slo.name,
                    "severity": "critical" if slo.service in self.nfr.critical_services else "warning"
                },
                annotations={
                    "summary": f"SLO violation for {slo.service}",
                    "description": f"{slo.description}. Current value is below {slo.alert_threshold}"
                },
                service=slo.service
            )
            alerts.append(alert)
        
        # Generate dependency alerts
        for service in self.architecture.services:
            for dep in service.dependencies:
                if dep.critical:
                    alert = AlertRule(
                        name=f"{service.name}_dependency_{dep.target_service}_down",
                        expr=f"up{{service=\"{dep.target_service}\"}} == 0",
                        for_duration="1m",
                        severity="critical" if service.name in self.nfr.critical_services else "warning",
                        labels={
                            "service": service.name,
                            "dependency": dep.target_service,
                            "dependency_type": dep.dependency_type
                        },
                        annotations={
                            "summary": f"Critical dependency {dep.target_service} is down",
                            "description": f"{service.name} depends on {dep.target_service} which is currently unavailable"
                        },
                        service=service.name
                    )
                    alerts.append(alert)
        
        # Generate high error rate alerts
        for service in self.architecture.services:
            alert = AlertRule(
                name=f"{service.name}_high_error_rate",
                expr="rate(http_requests_total{service=\"" + service.name + "\",status=~\"5..\"}[5m]) / rate(http_requests_total{service=\"" + service.name + "\"}[5m]) > 0.05",
                for_duration="5m",
                severity="critical" if service.name in self.nfr.critical_services else "warning",
                labels={
                    "service": service.name
                },
                annotations={
                    "summary": f"High error rate for {service.name}",
                    "description": f"Error rate for {service.name} exceeds 5%"
                },
                service=service.name
            )
            alerts.append(alert)
        
        # Generate high latency alerts
        for objective in self.nfr.objectives:
            if objective.metric == MetricType.LATENCY:
                service_name = objective.service or "global"
                threshold = objective.target_value
                percentile = objective.percentile or 95
                
                alert = AlertRule(
                    name=f"{service_name}_high_latency",
                    expr=f"histogram_quantile({percentile/100}, rate(http_request_duration_seconds_bucket{{service=\"{service_name}\"}}[5m])) > {threshold/1000}",
                    for_duration="5m",
                    severity="critical" if service_name in self.nfr.critical_services else "warning",
                    labels={
                        "service": service_name,
                        "percentile": f"p{int(percentile)}"
                    },
                    annotations={
                        "summary": f"High latency for {service_name}",
                        "description": f"p{int(percentile)} latency for {service_name} exceeds {threshold}ms"
                    },
                    service=service_name
                )
                alerts.append(alert)
        
        return alerts

