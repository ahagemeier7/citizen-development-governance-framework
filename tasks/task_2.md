# 2. Catálogos e templates

## T07 — Definir o catálogo de tecnologias

O catálogo de tecnologias do CDGF deverá ser organizado por categorias, utilizando um único arquivo `technologies.yaml` dentro de cada diretório de categoria.

Cada arquivo deverá conter os metadados gerais do catálogo e uma lista de tecnologias cadastradas, com seus respectivos metadados, versões aprovadas, condições e restrições de utilização. Nesta primeira etapa, as listas ficam vazias.

Utilizar o arquivo `catalog/technology_catalog_template.yaml` como referência estrutural para a criação dos catálogos.

### Requisitos

- Utilizar um schema YAML compartilhado entre todas as categorias.
- Permitir múltiplas tecnologias dentro de cada arquivo.
- Manter identificadores únicos e estáveis para cada tecnologia.
- Versionar cada catálogo de forma independente, utilizando SemVer.
- Separar o versionamento do catálogo das versões aprovadas das tecnologias.
- Permitir referências a políticas, skills e outros itens do catálogo.
- Permitir a criação de novas categorias sem alteração no código do servidor MCP.
- Excluir o arquivo de template do mecanismo de descoberta de catálogos.
- Manter a pasta `services/` reservada aos serviços corporativos e a pasta `apis/` reservada às especificações técnicas das APIs.
- Não selecionar tecnologias, presumir aprovações ou definir versões autorizadas.

### Formato acordado

- Campos gerais: `schema_version`, `id`, `kind`, `category`, `name`, `description`, `version`, `status`, `maintainer`, `updated_at` e `technologies`.
- Identificadores seguem o namespace `catalog.technology` no nível do catálogo e `technology` nos itens.
- A versão do catálogo e os status seguem a governança da T01 e T02.
- O template contém apenas uma entrada estrutural neutra e não deve ser registrado ou disponibilizado pelo MCP como catálogo aprovado.
- Itens adicionados futuramente deverão ser validados por schema.

### Metadados de cada tecnologia em `technologies`

- `id`: identificador único e estável da tecnologia.
- `name`: nome de apresentação.
- `description`: descrição objetiva e finalidade.
- `approval_status`: estado de aprovação.
- `versions`: esquema, versões aprovadas, recomendada e excluídas.
- `usage`: casos de uso, condições e restrições.
- `documentation`: documentação oficial e interna.
- `references`: identificadores estáveis de políticas, skills e outros artefatos.
- `approval`: responsável pela aprovação e data.
- `lifecycle`: status e tecnologia substituta.

Os campos sobre aprovação não serão preenchidos com suposições nesta etapa.

## T08 — Definir o formato do catálogo de serviços e APIs

### Estrutura proposta

```text
catalog/
├── services/
│   └── service.identificador/
│       ├── metadata.yaml
│       ├── openapi.yaml
│       ├── integration-guide.md
│       └── examples/
└── apis/
    └── api.identificador/
        ├── metadata.yaml
        ├── openapi.yaml
        ├── integration-guide.md
        └── examples/
```

### Metadados de serviços

Cada `metadata.yaml` deverá conter, como proposta:

- `id`, `name`, `description`, `version`, `status`, `maintainer`
- `service_type`, `owner`, `availability`
- `documentation`
- `authentication`
- `data_classification`
- `apis`
- `policies`
- `references`
- `lifecycle`
- `updated_at`

O identificador deverá usar o namespace `service.*`, como `service.identity.sso`.

### Metadados de APIs

Cada `metadata.yaml` deverá conter, como proposta:

- `id`, `name`, `description`, `version`, `status`, `maintainer`
- `service_id`, `protocol`, `environment`
- `base_url`
- `openapi`
- `authentication`, `authorization`
- `data_classification`
- `rate_limits`
- `operations`
- `policies`, `references`
- `lifecycle`, `updated_at`

O identificador deverá usar o namespace `api.*`, como `api.production.orders`.

### OpenAPI e documentação

O contrato `openapi.yaml` deverá representar apenas interfaces aprovadas, não conter credenciais e não expor endpoints privados fora do escopo autorizado.

O `integration-guide.md` deverá explicar pré-requisitos, autenticação, autorização, fluxo recomendado, erros, dados, limites e pendências.

Os exemplos deverão usar dados fictícios e placeholders, sem credenciais ou endpoints presumidos.

### Informações ausentes

`base_url`, provedores de identidade, endpoints e credenciais desconhecidos deverão permanecer `null` ou não definidos. O assistente deverá indicar que a informação não está disponível e orientar consulta ao responsável apropriado.

### Validação futura

A validação deverá verificar identificadores únicos, namespaces, SemVer, status permitidos, referências existentes, consistência entre metadados e contratos e ausência de segredos.

## T09 — Definir critérios para templates de aplicações

Templates são modelos reutilizáveis para iniciar aplicações ou componentes compatíveis com os padrões do CDGF. Nesta etapa, nenhum template de aplicação será criado.

### O que torna um template aprovado

Um template só poderá ser registrado como `active` após atender a todos os critérios abaixo:

- possuir `id` único e estável no namespace `template`;
- possuir nome, descrição, versão SemVer, status e responsável pela manutenção;
- declarar o tipo de aplicação ou componente que pretende produzir;
- declarar todas as tecnologias utilizadas por identificador estável;
- utilizar apenas tecnologias cujo catálogo esteja com status `active` e contenha versões explicitamente aprovadas;
- utilizar apenas políticas aplicáveis, referenciando seus IDs estáveis;
- utilizar serviços e APIs apenas por referências aprovadas;
- incluir instruções de uso e pré-requisitos;
- indicar pendências, limitações e integrações opcionais;
- não conter credenciais, tokens, endpoints privados ou dados reais;
- não declarar automaticamente conformidade, segurança ou homologação;
- ser revisado por responsável técnico e pelo responsável pelos padrões aplicáveis;
- possuir evidências mínimas de funcionamento e manutenção reproduzível;
- manter compatibilidade com a versão mínima de Python definida na T01, quando aplicável;
- usar o gerenciador de dependências, estrutura e ferramentas aprovadas para o framework.

### Regras para stacks

O template não deve escolher ou promover uma stack por conta própria. A stack será formada exclusivamente por:

- linguagens com entradas aprovadas no catálogo de tecnologias;
- frameworks e bibliotecas com versões aprovadas;
- ferramentas compatíveis com os padrões registrados;
- políticas aplicáveis ao cenário;
- serviços e APIs aprovados pela organização.

Quando um catálogo não tiver a tecnologia necessária, o template deverá classificar o item como pendente e orientar consulta ao responsável apropriado. O template não poderá usar substitutos implícitos para burlar essa regra.

### Metadados mínimos

Cada futuro template deverá possuir:

- `id`, `name`, `description`, `version`, `status` e `maintainer`;
- `application_type`;
- `technologies`: IDs estáveis e versões aprovadas;
- `policies`: IDs estáveis das políticas aplicáveis;
- `services`: IDs estáveis dos serviços utilizados;
- `apis`: IDs estáveis das APIs utilizadas;
- `skills`: IDs estáveis das skills relacionadas;
- `prerequisites`;
- `usage`;
- `limitations`;
- `lifecycle`;
- `references`.

### Ciclo de vida

- `draft`: template em elaboração, não aprovado para uso corporativo.
- `active`: template revisado e aprovado.
- `deprecated`: template em descontinuação, com substituto indicado quando houver.
- `retired`: template retirado de uso.

### Validação futura

A implementação deverá validar formato, tipos, SemVer, identificadores únicos, status, referências existentes, versões aprovadas e ausência de credenciais ou dados sensíveis. Os templates em `draft` não deverão ser apresentados pelo MCP como aprovados.
