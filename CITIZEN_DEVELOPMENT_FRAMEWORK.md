# Citizen Development Governance Framework

## 1. Project idea

Create a reusable corporate development framework that AI assistants such as ChatGPT and Codex can consult when helping citizen developers build software.

The framework should provide a centralized, maintainable source of corporate development instructions, approved technologies, security requirements, integration specifications and reusable software templates.

IT should be able to extend the framework by adding or updating definitions rather than rewriting the MCP server for every new standard or integration.

The MCP server is the controlled interface through which AI discovers and retrieves approved content. It does not automatically control every AI conversation or enforce the behavior of generated applications.

## 2. Proposed folder template

```text
citizen-development-framework/
├── skills/
│   ├── registry.yaml
│   ├── skill_template.md
│   ├── citizen-development/
│   │   └── SKILL.md
│   ├── software-architecture/
│   │   └── SKILL.md
│   ├── authentication/
│   │   └── SKILL.md
│   └── corporate-integrations/
│       └── SKILL.md
├── policies/
│   ├── development.yaml
│   ├── security.yaml
│   └── integrations.yaml
├── catalog/
│   ├── technologies.yaml
│   ├── services.yaml
│   └── apis/
│       └── example-service/
│           ├── metadata.yaml
│           ├── openapi.yaml
│           ├── integration-guide.md
│           └── examples/
├── mcp_server/
│   ├── server.py
│   ├── instructions.md
│   └── registry.py
├── tools/
│   ├── governance.py
│   ├── discovery.py
│   └── integrations.py
├── core/
│   ├── content_loader.py
│   ├── models.py
│   └── policy_engine.py
├── tests/
├── README.md
└── pyproject.toml
```

The file names are proposed starting points, not an existing implementation or a mandatory final architecture. Python is a proposed server language; confirm the SDK and package layout before implementation. Avoid naming the local package `mcp` to prevent conflicts with the MCP SDK.

## 3. Folder responsibilities

### `skills/` — How AI should develop software

Store reusable Markdown instructions organized by development topic. Each skill should explain when it applies, the expected workflow, relevant policy and catalog references, and what to do when information is missing.

The main citizen-development skill should coordinate other skills. Additional skills can cover architecture, frontend, backend, authentication, data access, security and corporate integrations as needed.

Use a `SKILL.md` file per skill and a registry for discoverability. Avoid duplicating changing technology lists or security rules inside prompts. Retrieve those from the corresponding catalogs and policies.

Use `skills/skill_template.md` as the structural reference for creating skills manually or with AI assistance. It is not an executable skill and must not be registered or exposed as one through MCP. Each skill has its own directory containing `SKILL.md`; its YAML frontmatter `name` matches the directory name, while `metadata.id` is the framework's stable, location-independent identifier. Complete the description, semantic version, status, and maintainer for each skill, and reference policies, catalog entries, and related skills by stable identifier.

A skill returned through MCP is retrieved context, not automatically an installed native ChatGPT or Codex skill.

### `policies/` — What is required or permitted

Store structured corporate requirements in YAML or JSON. Examples include approved authentication patterns, restrictions on direct database connections, credential handling, data classification and development standards.

Policies should have stable identifiers and versions. Their actual values must be defined by IT; do not invent corporate requirements. Structured policies are suitable for later automated validation, but do not enforce themselves.

### `catalog/` — What is available

Maintain the inventory of approved languages, frameworks, libraries and corporate services. API-specific directories should contain metadata, OpenAPI contracts, authentication and permission requirements, integration instructions and safe examples.

Describe how future applications should use the corporate integration gateway here. Document the approved interface, not private backend implementation or credentials. Use placeholders for unknown endpoints and identity providers. Do not invent services.

### `mcp_server/` — The AI-facing controller

Implement the MCP protocol, server instructions, tool registration and request/response adaptation. Keep this layer lightweight and independent of business logic.

The server should expose only explicitly approved capabilities and content. It should not give AI unrestricted access to the repository or arbitrary files. Server instructions and tool descriptions explain when AI should consult the framework; they do not guarantee invocation.

### `tools/` — What AI can request

Define the application-level operations that MCP exposes. Initially these are read-only knowledge and discovery operations, not production integration execution.

Suggested initial tools:

| Tool | Responsibility |
|---|---|
| `list_skills()` | Discover available development instructions |
| `get_skill(skill_id)` | Retrieve an approved skill |
| `get_policy(policy_id)` | Retrieve applicable governance requirements |
| `get_approved_technologies()` | Retrieve the technology catalog |
| `get_development_profile(application_type)` | Compose relevant skills, policies and technology choices |
| `list_services()` | Discover documented corporate integrations |
| `get_api_specification(api_id)` | Retrieve an approved API contract and associated integration guidance |

Tool names are proposals. Keep the initial surface small. Distinguish tools that explain how to integrate from future tools that actually execute corporate operations.

### `core/` — Shared framework logic

Provide reusable content loading, schema validation, policy lookup and development-profile composition. Resolve stable identifiers against an approved registry instead of accepting arbitrary filesystem paths. Keep logic reusable outside MCP.

Treat unknown identifiers and invalid definitions as errors. Restrict content retrieval to approved files, prevent path traversal and symlink escapes, and avoid exposing private configuration or secrets. Do not claim policy compliance when information is missing.

### `tests/` — Framework correctness

Test content loading, tool behavior, invalid identifiers, schema validation and access boundaries. This is local framework testing, not a CI/CD or deployment design.

## 4. How the framework works

```text
AI assistant
    ↕ MCP tool discovery and calls
MCP controller
    ↕
Tool handlers
    ↕
Core logic
    ↕
Skills / Policies / Catalog
```

For example, an employee asks AI to create an internal application requiring authentication and corporate data. AI can call the development-profile tool, retrieve the authentication skill and policy, discover an approved service and retrieve its API contract. It then uses that information to generate the application.

The framework should guide AI toward the corporate integration gateway rather than direct access to protected resources. At runtime, an eventual application would call that gateway independently of the governance MCP. The gateway itself is not part of this initial framework implementation.

## 5. Design principles

- Skills describe workflows; policies define requirements; catalogs describe available technologies and services.
- Keep each definition in one authoritative place and reference it from other components.
- Keep MCP transport separate from content and business logic.
- Make adding a skill, policy or service primarily a configuration change.
- Use explicit exposure and read-only access by default.
- Keep secrets, private implementation and production data outside exposed content.
- Do not assume that model instructions constitute a security boundary.
- Keep the framework independent of a particular AI client where practical.

## 6. Initial scope for Codex

Build the framework skeleton and its content retrieval architecture. Discuss design choices with the project owner and work incrementally. Start with representative, clearly labeled example definitions and a small read-only MCP tool surface. Do not treat examples as approved corporate standards.

The project owner will define the actual approved technologies, security requirements, corporate services and preferred development patterns as the framework evolves.

Out of scope for now: production deployment, CI/CD, infrastructure provisioning, application registry, corporate SDK implementation, gateway implementation, real database connections, operational API calls and production identity integration. Keep extension points for those topics without building them prematurely. A local prototype is not ready for corporate exposure until appropriate authentication and authorization are implemented.
