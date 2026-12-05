# 0. Alinhamento e convenções

## T01 — Definir convenções do repositório

### Stack tecnológica

- A linguagem utilizada para o desenvolvimento do framework será Python, com versão mínima 3.12.
- Será utilizado o SDK oficial MCP para Python, adotando uma versão estável no momento da implementação.
- O gerenciamento de dependências será realizado utilizando uv, com `pyproject.toml` e `uv.lock`.
- A estrutura do pacote Python seguirá o padrão src layout, utilizando `src/cdgf/`.
- Para testes automatizados, será utilizado Pytest.
- Para testes funcionais e de integração com assistentes de IA, será utilizado inicialmente o plano pessoal do ChatGPT, respeitando as funcionalidades disponíveis.
- O MCP Inspector poderá ser utilizado para testes independentes do cliente de IA.

### Convenções de conteúdo

- O versionamento do framework e de seus artefatos seguirá o padrão Semantic Versioning (SemVer).
- Mudanças incompatíveis deverão incrementar a versão MAJOR, adições compatíveis deverão incrementar a versão MINOR e correções deverão incrementar a versão PATCH.
- As skills deverão seguir a especificação oficial Agent Skills, utilizando arquivos `SKILL.md` com instruções em Markdown.
- Metadados estruturados, políticas, tecnologias, linguagens de programação e informações do catálogo deverão utilizar arquivos YAML.
- Os schemas de metadados deverão ser validados utilizando Pydantic.
- Os artefatos deverão possuir identificadores únicos, semânticos e estáveis, independentes da localização física dos arquivos.
- Os identificadores deverão utilizar letras minúsculas, namespaces separados por pontos e hífens para nomes compostos.

Exemplos de identificadores:

- `skill.security.authentication`
- `policy.security.authentication`
- `technology.language.python`
- `technology.framework.react`
- `api.production.orders`
- `service.identity.sso`

Os metadados deverão possuir, inicialmente, os seguintes campos, conforme aplicabilidade ao tipo de artefato:

- Identificador.
- Nome.
- Descrição.
- Versão.
- Status.
- Responsável pela manutenção.
- Referências a outros artefatos, quando necessário.

A definição detalhada dos schemas será realizada durante a implementação dos respectivos componentes, respeitando as especificações oficiais aplicáveis.

## T02 — Definir o fluxo de aprovação e manutenção

### Objetivo do framework

O Citizen Development Governance Framework terá como objetivo orientar e padronizar o desenvolvimento de aplicações corporativas por meio de assistentes de IA, disponibilizando conhecimentos, instruções, políticas, tecnologias aprovadas, templates e especificações de integração através de um servidor MCP.

O framework não terá como responsabilidade executar ou gerenciar processos administrativos de aprovação e homologação de aplicações.

### Governança do conteúdo

Como processo proposto, sujeito à validação corporativa:

- Colaboradores poderão propor novas tecnologias, padrões de desenvolvimento, melhorias e necessidades de integração.
- O setor de TI será responsável por revisar e aprovar os conteúdos corporativos disponibilizados pelo framework.
- O setor de TI será responsável pela manutenção das skills, políticas, catálogos e demais especificações.
- As alterações serão controladas inicialmente pelo histórico e pelos mecanismos de revisão do repositório Git.
- Os artefatos poderão possuir os status `draft`, `active`, `deprecated` e `retired`.
- Conteúdos obsoletos deverão ser identificados e, quando possível, apresentar alternativas ou referências aos conteúdos que os substituem.
- Conteúdos em elaboração não deverão ser apresentados como padrões corporativos aprovados.

### Orientação para desenvolvimento de aplicações

O framework deverá disponibilizar instruções para que os assistentes de IA possam orientar os colaboradores durante o desenvolvimento de aplicações.

O fluxo recomendado deverá contemplar:

1. Entendimento da necessidade de negócio.
2. Identificação do objetivo da aplicação e dos setores envolvidos.
3. Levantamento dos requisitos funcionais e não funcionais.
4. Consulta às skills, políticas e tecnologias aprovadas.
5. Identificação das necessidades de autenticação, segurança, armazenamento e integração.
6. Definição de uma arquitetura compatível com os padrões corporativos.
7. Elaboração de uma documentação básica da aplicação.
8. Elaboração de um checklist de conformidade com os padrões corporativos.
9. Orientação sobre a necessidade de revisão ou aprovação pelo setor de TI, quando aplicável.
10. Orientação para o desenvolvimento seguindo os padrões definidos.

O checklist terá caráter orientativo e não representará uma homologação formal da aplicação.

Caso uma tecnologia, integração ou requisito não esteja previsto nos padrões corporativos, o assistente deverá indicar a necessidade de consultar o setor de TI, sem presumir a aprovação.

### Limites de responsabilidade

Nesta etapa, o framework deverá funcionar exclusivamente como uma camada de conhecimento, orientação e descoberta de padrões corporativos.

Não fazem parte do escopo inicial:

- Envio de e-mails para aprovação.
- Gerenciamento de solicitações de homologação.
- Inventário de aplicações homologadas.
- Controle do estado de aprovação de aplicações.
- Bloqueio do desenvolvimento de aplicações.
- Gestão de usuários e permissões de aplicações.
- Implementação do gateway de integrações.
- Integrações operacionais com sistemas corporativos.
- Infraestrutura de publicação e CI/CD.

O servidor MCP deverá disponibilizar inicialmente ferramentas de leitura e consulta aos conteúdos do framework.

A arquitetura deverá permitir futuras extensões, sem implementar antecipadamente funcionalidades que não fazem parte do escopo atual.

As orientações fornecidas pelo framework não substituem mecanismos corporativos de segurança, autorização ou aprovação formal.'