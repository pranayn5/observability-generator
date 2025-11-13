"""Generates SLO/SLI definitions from architecture and NFRs."""
from typing import List
from ..models.architecture import Architecture, Service
from ..models.nfr import NFR, NFRObjective, MetricType
from ..models.slo import SLI, SLO


class SLOGenerator:
    """Generates SLO/SLI definitions from architecture and NFRs."""
    
    def __init__(self, architecture: Architecture, nfr: NFR):
        self.architecture = architecture
        self.nfr = nfr
    
    def generate_slis(self) -> List[SLI]:
        """Generate SLI definitions."""
        slis = []
        
        for objective in self.nfr.objectives:
            service_name = objective.service or "global"
            
            if objective.metric == MetricType.LATENCY:
                percentile = objective.percentile or 95
                sli = SLI(
                    name=f"{service_name}_latency_p{int(percentile)}",
                    metric=f"histogram_quantile({percentile/100}, rate(http_request_duration_seconds_bucket{{service=\"{service_name}\"}}[5m]))",
                    query=f"histogram_quantile({percentile/100}, rate(http_request_duration_seconds_bucket{{service=\"{service_name}\"}}[5m]))",
                    service=service_name,
                    description=f"Latency p{int(percentile)} for {service_name}"
                )
                slis.append(sli)
            
            elif objective.metric == MetricType.ERROR_RATE:
                sli = SLI(
                    name=f"{service_name}_error_rate",
                    metric="rate(http_requests_total{service=\"" + service_name + "\",status=~\"5..\"}[5m]) / rate(http_requests_total{service=\"" + service_name + "\"}[5m])",
                    query="rate(http_requests_total{service=\"" + service_name + "\",status=~\"5..\"}[5m]) / rate(http_requests_total{service=\"" + service_name + "\"}[5m])",
                    service=service_name,
                    description=f"Error rate for {service_name}"
                )
                slis.append(sli)
            
            elif objective.metric == MetricType.AVAILABILITY:
                sli = SLI(
                    name=f"{service_name}_availability",
                    metric="(sum(rate(http_requests_total{service=\"" + service_name + "\",status!~\"5..\"}[5m])) / sum(rate(http_requests_total{service=\"" + service_name + "\"}[5m])))",
                    query="(sum(rate(http_requests_total{service=\"" + service_name + "\",status!~\"5..\"}[5m])) / sum(rate(http_requests_total{service=\"" + service_name + "\"}[5m])))",
                    service=service_name,
                    description=f"Availability for {service_name}"
                )
                slis.append(sli)
            
            elif objective.metric == MetricType.THROUGHPUT:
                sli = SLI(
                    name=f"{service_name}_throughput",
                    metric="rate(http_requests_total{service=\"" + service_name + "\"}[5m])",
                    query="rate(http_requests_total{service=\"" + service_name + "\"}[5m])",
                    service=service_name,
                    description=f"Throughput for {service_name}"
                )
                slis.append(sli)
        
        return slis
    
    def generate_slos(self) -> List[SLO]:
        """Generate SLO definitions."""
        slos = []
        slis = self.generate_slis()
        
        # Create a mapping of SLI names for reference
        sli_map = {sli.name: sli for sli in slis}
        
        for objective in self.nfr.objectives:
            service_name = objective.service or "global"
            
            # Determine SLI name based on metric type
            if objective.metric == MetricType.LATENCY:
                percentile = objective.percentile or 95
                sli_name = f"{service_name}_latency_p{int(percentile)}"
            else:
                sli_name = f"{service_name}_{objective.metric.value}"
            
            # Skip if SLI doesn't exist
            if sli_name not in sli_map:
                continue
            
            # Convert target value to SLO target (e.g., 99.9% availability = 0.999)
            if objective.metric == MetricType.AVAILABILITY:
                target = objective.target_value / 100.0
            elif objective.metric == MetricType.ERROR_RATE:
                target = 1.0 - (objective.target_value / 100.0)
            elif objective.metric == MetricType.LATENCY:
                # For latency, we'll use a threshold-based approach
                # Target is that X% of requests are below threshold
                target = 0.99  # Default 99% of requests meet latency target
            else:
                target = 0.99  # Default
            
            slo = SLO(
                name=f"{service_name}_{objective.metric.value}_slo",
                sli=sli_name,
                target=target,
                window=objective.window,
                service=service_name,
                description=f"SLO for {objective.metric.value} of {service_name}",
                alert_threshold=target * 0.95  # Alert at 95% of target
            )
            slos.append(slo)
        
        return slos

