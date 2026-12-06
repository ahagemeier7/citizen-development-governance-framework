# T05 — Formato e ciclo de vida das políticas

## Formato

Cada política terá seu próprio arquivo YAML. Utilize `policies/policy_template.yaml` como referência estrutural para criá-la. O modelo contém apenas exemplos e não é uma política; não deve ser registrado ou disponibilizado pelo MCP como conteúdo corporativo aprovado.

Os campos `id`, `name`, `description`, `version`, `status` e `maintainer` registram os metadados básicos, seguindo as convenções da T01 e T02. O identificador da política é único, estável e independente do caminho, usando o namespace `policy`. A versão segue SemVer. `scope.description` descreve a aplicabilidade. `requirements` contém os requisitos definidos pelo responsável apropriado, cada um com `id` estável e `description`; identificadores de requisitos não podem se repetir na mesma política. `references` relaciona, quando necessário, identificadores estáveis de outros artefatos; uma lista vazia indica ausência de referências.

## Ciclo de vida

- `draft`: conteúdo em elaboração, que não deve ser apresentado como aprovado.
- `active`: conteúdo revisado e aprovado pelo responsável apropriado.
- `deprecated`: conteúdo em descontinuação; indicar um substituto por identificador estável em `references`, quando houver.
- `retired`: conteúdo retirado de uso.

Propostas, revisão, aprovação e manutenção seguem o processo registrado na T02, sujeito à validação corporativa. O histórico e a revisão no Git são o mecanismo inicial de acompanhamento. Os dados específicos de quem aprovou e quando serão definidos junto ao processo corporativo. A aprovação desta estrutura não aprova nenhuma política corporativa.

## Validação prevista

A validação deverá verificar os campos obrigatórios, a estrutura e os tipos, o formato dos identificadores, a versão SemVer, os status permitidos e a ausência de identificadores de requisitos duplicados dentro de uma política. A implementação do schema e da validação com Pydantic será tratada nas etapas de implementação; validar o formato não equivale a aprovar o conteúdo.
