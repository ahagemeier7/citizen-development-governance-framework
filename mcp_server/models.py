from pydantic import BaseModel
from datetime import date

#========Skills========#

class SkillMetadata(BaseModel):
    id: str
    version: str
    status: str
    maintainer: str

class SkillFrontmatter(BaseModel):
    name: str
    description: str
    metadata: SkillMetadata

class Skill(BaseModel):
    frontmatter: SkillFrontmatter
    content: str

#========Policies========#

class PolicyScopeDescription(BaseModel):
    description: str

class PolicyRequirements(BaseModel):
    id: str
    description: str

class Policy(BaseModel):
    id: str
    name: str
    description: str
    version: str
    status: str
    maintainer: str
    scope: PolicyScopeDescription | None
    requirements: list[PolicyRequirements]

#========Technologies========#

class TechnologyUsage(BaseModel):
    use_cases: list[str]
    conditions: list[str]
    restrictions: list[str]

class TechnologyVersion(BaseModel):
    scheme: str | None
    approved: list[str]
    recommended: str | None
    excluded: list[str]

class TechnologyDocumentation(BaseModel):
    official_url: str | None
    internal_url: str | None

class TechnologyApproval(BaseModel):
    approved_by: str | None
    approved_at: date | None

class TechnologyLifecycle(BaseModel):
    status: str
    superseded_by: str | None

class Technology(BaseModel):
    id: str
    name: str
    description: str
    approval_status: str

    versions: TechnologyVersion

    usage: TechnologyUsage

    documentation: TechnologyDocumentation
    references: list[str]
    approval: TechnologyApproval
    lifecycle: TechnologyLifecycle

class TechnologyCatalog(BaseModel):
    schema_version: str
    id: str
    kind: str
    category: str
    name: str
    description: str

    version: str
    status: str
    maintainer: str
    updated_at: date | None

    technologies: list[Technology]

#========External-Services========#

class ServiceAuthorization(BaseModel):
    scopes: list[str]
    permissions: list[str]

class ServiceAuthentication(BaseModel):
    method: str | None
    requirements: list[str]

class ExternalServiceBaseModel(BaseModel):
    schema_version: str
    id: str
    kind: str
    name: str
    description: str
    version: str
    status: str
    maintainer: str
    updated_at: date | None

    authentication: ServiceAuthentication

    authorization: ServiceAuthorization

    data_classification: str | None

    policies: list[str]

class OpenApiDocs(BaseModel):
    file: str
    version: str | None

class Api(ExternalServiceBaseModel):
    service_id: str
    protocol: str | None
    environment: str | None
    base_url: str | None

    openapi: OpenApiDocs

    rate_limits: list[str]
    operations: list[str]

class ServiceDocumentation(BaseModel):
    integration_guide: str

class Service(ExternalServiceBaseModel):
    service_type: str | None
    owner: str | None
    availability: str | None

    documentation: ServiceDocumentation

    apis: list[str]


