"""SLO/SLI definitions."""
from typing import Optional, Dict, List
from pydantic import BaseModel, Field


class SLI(BaseModel):
    """Service Level Indicator definition."""
    name: str
    metric: str
    query: str
    service: str
    description: str = ""


class SLO(BaseModel):
    """Service Level Objective definition."""
    name: str
    sli: str
    target: float
    window: str = Field(default="30d")
    service: str
    description: str = ""
    alert_threshold: float = Field(default=0.99, description="Alert when below this threshold")


class AlertRule(BaseModel):
    """Prometheus alert rule."""
    name: str
    expr: str
    for_duration: str = Field(default="5m")
    severity: str = Field(default="warning", description="warning, critical")
    labels: Dict = Field(default_factory=dict)
    annotations: Dict = Field(default_factory=dict)
    service: str

