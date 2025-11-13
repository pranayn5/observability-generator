"""Architecture models for parsing application structure."""
from typing import List, Dict, Optional
from pydantic import BaseModel, Field


class ServiceDependency(BaseModel):
    """Represents a dependency between services."""
    target_service: str
    dependency_type: str = Field(default="http", description="Type: http, grpc, kafka, database")
    critical: bool = Field(default=True, description="Whether this dependency is critical")
    timeout_ms: Optional[int] = None
    retry_policy: Optional[Dict] = None


class Service(BaseModel):
    """Represents a service in the architecture."""
    name: str
    service_type: str = Field(default="api", description="Type: api, worker, database, cache, queue")
    replicas: int = Field(default=1, ge=1)
    dependencies: List[ServiceDependency] = Field(default_factory=list)
    endpoints: List[str] = Field(default_factory=list)
    database: Optional[str] = None
    cache: Optional[str] = None
    queue: Optional[str] = None
    metadata: Dict = Field(default_factory=dict)


class Architecture(BaseModel):
    """Complete application architecture."""
    application_name: str
    services: List[Service]
    environment: str = Field(default="production")
    metadata: Dict = Field(default_factory=dict)

