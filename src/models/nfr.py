"""NFR (Non-Functional Requirements) models."""
from typing import Optional, Dict, List
from pydantic import BaseModel, Field
from enum import Enum


class MetricType(str, Enum):
    """Types of metrics for NFRs."""
    LATENCY = "latency"
    THROUGHPUT = "throughput"
    ERROR_RATE = "error_rate"
    AVAILABILITY = "availability"
    RESOURCE = "resource"


class NFRObjective(BaseModel):
    """A single NFR objective."""
    metric: MetricType
    target_value: float
    unit: str = Field(default="", description="Unit: ms, req/s, %, etc.")
    service: Optional[str] = Field(default=None, description="Service-specific or global")
    percentile: Optional[float] = Field(default=None, description="For latency: p50, p95, p99")
    window: str = Field(default="30d", description="Time window for measurement")


class NFR(BaseModel):
    """Non-Functional Requirements."""
    application_name: str
    objectives: List[NFRObjective]
    critical_services: List[str] = Field(default_factory=list)
    sla_tier: str = Field(default="standard", description="Tier: standard, premium, critical")
    metadata: Dict = Field(default_factory=dict)

