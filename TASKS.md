# Tarefas do framework

Este arquivo acompanha a implementação do [CITIZEN_DEVELOPMENT_FRAMEWORK.md](./CITIZEN_DEVELOPMENT_FRAMEWORK.md). Vamos avançar uma tarefa por vez e revisar as decisões com o responsável pelo projeto antes de transformá-las em padrões.

**Status:** `Pendente` | `Em andamento` | `Concluída` | `Bloqueada`

> Nenhuma tecnologia, política corporativa, integração ou requisito abaixo deve ser tratado como aprovado até ser confirmado pelo responsável apropriado.

## 0. Alinhamento e convenções

- [x] **T01 - Definir convenções do repositório** (`Concluída`)
  - Decidir linguagem e SDK para o servidor MCP, estrutura de pacote, versão mínima de runtime e ferramentas de teste.
  - Definir convenções para identificadores, versões e metadados de skills, políticas e itens do catálogo.
  - **Resultado esperado:** decisões registradas e revisadas antes de iniciar a implementação do servidor.

- [x] **T02 - Definir o fluxo de aprovação e manutenção** (`Concluída`)
  - Identificar quem pode propor, revisar e aprovar conteúdo e como mudanças e itens obsoletos serão tratados.
  - **Resultado esperado:** processo acordado; não presumir papéis ou aprovações corporativas.

As decisões e o processo proposto estão registrados em [task_0.md](./tasks/task_0.md). A governança corporativa permanece sujeita à validação da organização; a conclusão destas tarefas não representa aprovação de conteúdo corporativo.

## 1. Skills e políticas

- [x] **T03 - Definir o formato padrão de uma skill** (`Concluída`)
  - Especificar quando usar, fluxo recomendado, referências a políticas/catálogos e como agir quando faltar informação.
  - **Resultado esperado:** estrutura reutilizável, sem duplicar regras que pertencem a políticas ou catálogos.

- [x] **T04 - Escrever a skill principal de citizen development** (`Concluída`)
  - Definir o fluxo geral do assistente e como ele consulta skills especializadas, políticas e catálogos.
  - **Resultado esperado:** `skills/citizen-development/SKILL.md`, revisado pelo responsável do projeto.

- [x] **T05 - Definir o formato e ciclo de vida das políticas** (`Concluída`)
  - Definir identificadores, versões, campos obrigatórios, validação e processo de aprovação.
  - Decisão sobre metadados: cada política terá no próprio arquivo YAML os campos `id`, `name`, `description`, `version`, `status` e `maintainer`, seguindo as convenções de identificador, SemVer e status da T01 e T02.
  - Formato e ciclo de vida registrados em [task_1.md](./tasks/task_1.md), com modelo em [policy_template.yaml](./policies/policy_template.yaml).
  - **Resultado esperado:** esquema acordado; requisitos reais serão adicionados somente quando fornecidos/aprovados por TI.

- [x] **T06 - Definir e priorizar skills especializadas** (`Concluída`)
  - Avaliar arquitetura, autenticação e integrações corporativas; decidir quais outras áreas são necessárias e em que ordem.
  - Sugestões de skills, prioridades iniciais e temas de políticas documentadas no [README.md](./README.md), para adaptação a cada organização.
  - **Resultado esperado:** escopo inicial priorizado; não criar instruções corporativas fictícias.

## 2. Catálogos e templates

- [x] **T07 - Definir o catálogo de tecnologias** (`Concluída`)
  - Acordar formato, metadados e processo para registrar tecnologias aprovadas.
  - **Resultado esperado:** estrutura pronta para receber dados aprovados, sem escolher tecnologias por conta própria.
  - Estrutura, template e catálogos vazios por categoria registrados em [task_2.md](./tasks/task_2.md).

- [x] **T08 - Definir o formato do catálogo de serviços e APIs** (`Concluída`)
  - Acordar metadados, especificações, guias de integração e tratamento de informações ausentes.
  - **Resultado esperado:** estrutura documentada; não inventar serviços, endpoints, provedores de identidade ou credenciais.
  - Formato separado para serviços e APIs registrado em [task_2.md](./tasks/task_2.md).

- [x] **T09 - Definir critérios para templates** (`Concluída`)
  - Acordar o que torna um template aprovado e quais stacks podem ser usados.
  - **Resultado esperado:** critérios definidos antes de criar um template de aplicação.
  - Critérios de aprovação, stacks, metadados e ciclo de vida registrados em [task_2.md](./tasks/task_2.md).

## 3. Implementação do framework

- [x] **T10 - Projetar carregamento, validação e resolução de conteúdo** (`Concluída`)
  - Definir como o framework carrega conteúdo aprovado por identificador estável e valida seus formatos.
  - **Resultado esperado:** desenho que rejeita identificadores desconhecidos e não expõe arquivos arbitrários ou segredos.
  - Desenho registrado em [task_3.md](./tasks/task_3.md).

- [ ] **T11 - Implementar operações MCP somente de leitura** (`Pendente`)
  - Implementar a superfície inicial de descoberta e recuperação de skills, políticas, catálogos, perfis e templates aprovados.
  - **Resultado esperado:** ferramentas pequenas e documentadas; sem executar operações em APIs corporativas.

- [ ] **T12 - Testar o funcionamento do MVP** (`Pendente`)
  - Validar o MVP ponta a ponta em um fluxo representativo de desenvolvimento assistido.
  - Verificar descoberta e recuperação de conteúdo aprovado, limites de acesso e ausência de execução em sistemas corporativos.
  - **Resultado esperado:** MVP demonstrado com um fluxo reproduzível e pendências documentadas.

- [ ] **T13 - Adicionar testes técnicos e documentação de uso** (`Pendente`)
  - Cobrir carregamento, validação, identificadores inválidos, comportamento das ferramentas e limites de acesso.
  - **Resultado esperado:** verificações reproduzíveis e documentação consistente com o comportamento implementado.

## Próxima tarefa

Começar por **T11 - Implementar operações MCP somente de leitura**.
