from copy import deepcopy

import pytest
from pydantic import ValidationError

from mcp_server.models import (
    Api,
    Policy,
    Service,
    Skill,
    TechnologyCatalog,
)


def valid_technology() -> dict:
    return {
        "id": "technology.backend.python",
        "name": "Python",
        "description": "Linguagem de programacao",
        "approval_status": "not_evaluated",
        "versions": {
            "scheme": None,
            "approved": [],
            "recommended": None,
            "excluded": [],
        },
        "usage": {
            "use_cases": [],
            "conditions": [],
            "restrictions": [],
        },
        "documentation": {
            "official_url": None,
            "internal_url": None,
        },
        "references": [],
        "approval": {
            "approved_by": None,
            "approved_at": None,
        },
        "lifecycle": {
            "status": "draft",
            "superseded_by": None,
        },
    }


def valid_catalog() -> dict:
    return {
        "schema_version": "1.0",
        "id": "catalog.technology.backend",
        "kind": "technology-catalog",
        "category": "backend",
        "name": "Backend",
        "description": "Tecnologias backend",
        "version": "0.1.0",
        "status": "draft",
        "maintainer": "responsavel",
        "updated_at": None,
        "technologies": [],
    }


def test_skill_accepts_valid_frontmatter():
    skill = Skill.model_validate({
        "frontmatter": {
            "name": "citizen-development",
            "description": "Guia de desenvolvimento",
            "metadata": {
                "id": "skill.citizen-development",
                "version": "0.1.0",
                "status": "active",
                "maintainer": "responsavel",
            },
        },
        "content": "Conteudo",
    })

    assert skill.frontmatter.metadata.id == "skill.citizen-development"


def test_policy_rejects_duplicate_requirement_ids():
    data = {
        "id": "policy.security.authentication",
        "name": "Autenticacao",
        "description": "Regras de autenticacao",
        "version": "1.0.0",
        "status": "active",
        "maintainer": "responsavel",
        "scope": {"description": "Aplicacoes corporativas"},
        "requirements": [
            {"id": "req.login", "description": "Exigir login"},
            {"id": "req.login", "description": "Exigir MFA"},
        ],
    }

    with pytest.raises(ValidationError):
        Policy.model_validate(data)


def test_catalog_rejects_category_id_mismatch():
    data = valid_catalog()
    data["category"] = "frontend"

    with pytest.raises(ValidationError):
        TechnologyCatalog.model_validate(data)


def test_catalog_rejects_duplicate_technology_ids():
    data = valid_catalog()
    technology = valid_technology()
    data["technologies"] = [technology, deepcopy(technology)]

    with pytest.raises(ValidationError):
        TechnologyCatalog.model_validate(data)


def test_approved_technology_requires_approved_version():
    technology = valid_technology()
    technology["approval_status"] = "approved"

    catalog = valid_catalog()
    catalog["technologies"] = [technology]

    with pytest.raises(ValidationError):
        TechnologyCatalog.model_validate(catalog)


def test_invalid_status_and_version_are_rejected():
    data = valid_catalog()
    data["status"] = "published"
    data["version"] = "1"

    with pytest.raises(ValidationError):
        TechnologyCatalog.model_validate(data)


def test_api_accepts_template_shape_and_rejects_wrong_namespace():
    api = {
        "schema_version": "1.0",
        "id": "api.production.orders",
        "kind": "api",
        "name": "Orders",
        "description": "Pedidos",
        "version": "1.0.0",
        "status": "draft",
        "maintainer": "responsavel",
        "updated_at": None,
        "service_id": "service.identity.sso",
        "protocol": None,
        "environment": None,
        "base_url": None,
        "openapi": {"file": "openapi.yaml", "version": None},
        "authentication": {"method": None, "requirements": []},
        "authorization": {"scopes": [], "permissions": []},
        "data_classification": None,
        "rate_limits": [],
        "operations": [],
        "policies": [],
    }

    assert Api.model_validate(api).id == "api.production.orders"

    api["id"] = "service.production.orders"
    with pytest.raises(ValidationError):
        Api.model_validate(api)


def test_service_accepts_template_shape():
    service = {
        "schema_version": "1.0",
        "id": "service.identity.sso",
        "kind": "service",
        "name": "SSO",
        "description": "Servico de identidade",
        "version": "1.0.0",
        "status": "draft",
        "maintainer": "responsavel",
        "updated_at": None,
        "service_type": None,
        "owner": None,
        "availability": None,
        "documentation": {"integration_guide": "integration-guide.md"},
        "authentication": {"method": None, "requirements": []},
        "authorization": {"roles": [], "permissions": []},
        "data_classification": None,
        "apis": [],
        "policies": [],
    }

    assert Service.model_validate(service).id == "service.identity.sso"
