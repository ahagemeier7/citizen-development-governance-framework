# 1. Skills e políticas

## T03 — Definir o formato padrão de uma skill

Utilizar o arquivo `skills/skill_template.md` como referência oficial para a criação de novas skills dentro do CDGF.

Cada skill deverá possuir seu próprio diretório, contendo um arquivo `SKILL.md`, seguindo a especificação Agent Skills e as convenções de identificação, versionamento e metadados estabelecidas na T01.

O formato deverá contemplar:

- Metadados.
- Objetivo.
- Quando utilizar.
- Informações necessárias.
- Referências às políticas, catálogos e outras skills.
- Fluxo recomendado.
- Tratamento de informações ausentes, conflitos e exceções.
- Resultado esperado.
- Checklist de conclusão.
- Exemplos opcionais.

As skills deverão orientar atividades sem duplicar requisitos corporativos pertencentes às políticas ou especificações pertencentes aos catálogos.

As referências deverão utilizar os identificadores estáveis dos artefatos, independentemente da localização física dos arquivos.

O arquivo `skill_template.md` não deverá ser registrado ou disponibilizado pelo MCP como uma skill executável.

Nesta etapa, não implementar um mecanismo de geração automática de skills. O template deverá funcionar apenas como referência estrutural para criação manual ou assistida por IA.

## T04 — Escrever a skill principal de citizen development

A skill principal deverá coordenar o fluxo geral e orientar a consulta às skills especializadas, políticas e catálogos.

Sua decisão e estrutura estão registradas em `skills/citizen-development/SKILL.md`.

## T05 — Definir o formato e ciclo de vida das políticas

Cada política terá seu próprio arquivo YAML. Utilize `policies/policy_template.yaml` como referência estrutural para criá-la. O modelo contém apenas exemplos e não é uma política; não deve ser registrado ou disponibilizado pelo MCP como conteúdo corporativo aprovado.

Os campos `id`, `name`, `description`, `version`, `status` e `maintainer` registram os metadados básicos, seguindo as convenções da T01 e T02. O identificador da política é único, estável e independente do caminho, usando o namespace `policy`. A versão segue SemVer.

`scope.description` descreve a aplicabilidade. `requirements` contém os requisitos definidos pelo responsável apropriado, cada um com `id` estável e `description`; identificadores de requisitos não podem se repetir na mesma política. `references` relaciona, quando necessário, identificadores estáveis de outros artefatos; uma lista vazia indica ausência de referências.

### Ciclo de vida

- `draft`: conteúdo em elaboração, que não deve ser apresentado como aprovado.
- `active`: conteúdo revisado e aprovado pelo responsável apropriado.
- `deprecated`: conteúdo em descontinuação; indicar um substituto por identificador estável em `references`, quando houver.
- `retired`: conteúdo retirado de uso.

Propostas, revisão, aprovação e manutenção seguem o processo registrado na T02, sujeito à validação corporativa. O histórico e a revisão no Git são o mecanismo inicial de acompanhamento.

### Validação prevista

A validação deverá verificar os campos obrigatórios, a estrutura e os tipos, o formato dos identificadores, a versão SemVer, os status permitidos e a ausência de identificadores de requisitos duplicados dentro de uma política.

## T06 — Definir e priorizar skills especializadas

Skills especializadas deverão ser definidas conforme riscos e necessidades da organização. Não criar instruções corporativas fictícias.

A prioridade inicial e os temas sugeridos estão registrados no `README.md`; autenticação, arquitetura e integrações são candidatas iniciais.
