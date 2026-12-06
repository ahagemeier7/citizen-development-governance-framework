# Citizen Development Governance Framework

O CDGF é um framework de orientação para assistentes de IA que ajudam pessoas a desenvolver aplicações corporativas. A proposta é reunir skills, políticas e catálogos consultáveis por um servidor MCP, com conteúdo adequado à realidade de cada organização.

O projeto ainda está em construção: o servidor MCP, os catálogos e as skills especializadas não estão implementados. As sugestões abaixo são pontos de partida para discussão, não políticas, tecnologias ou integrações aprovadas. Cada organização deve selecionar, adaptar e validar seu conteúdo com os responsáveis apropriados.

## Como as partes se relacionam

- **Skills** orientam atividades e consultam as referências relevantes.
- **Políticas** registram requisitos e limites definidos pela organização.
- **Catálogos** descrevem tecnologias, serviços e APIs disponíveis e aprovados.

A [skill principal](skills/citizen-development/SKILL.md) orienta o fluxo geral. Skills especializadas complementam esse fluxo sem duplicar requisitos das políticas ou especificações dos catálogos. Quando uma referência não existir ou não puder ser confirmada, registre a pendência e consulte o responsável apropriado.

## Sugestões de skills especializadas

A ordem abaixo é uma proposta inicial, ajustável conforme os riscos, necessidades, processos existentes e disponibilidade de informações de cada empresa. Os temas podem ser agrupados ou divididos de outra forma.

| Ordem sugerida | Skill | O que pode orientar | Quando priorizar |
|---|---|---|---|
| 1 | Autenticação e acesso | Levantamento de usuários, autenticação e necessidades de autorização, consultando as referências aplicáveis. | Quando aplicações exigirem identificação de usuários ou acesso a recursos restritos. |
| 2 | Arquitetura de aplicações | Organização da solução, componentes, requisitos e decisões de arquitetura, considerando os padrões disponíveis. | Ao definir ou revisar a estrutura de uma aplicação. |
| 3 | Integrações corporativas | Identificação de integrações e consulta a serviços, APIs e orientações corporativas disponíveis. | Quando houver necessidade de trocar dados com outros sistemas. |
| 4 | Segurança e proteção de dados | Identificação de necessidades relacionadas a segurança, dados e tratamento de informações, com consulta às políticas aplicáveis. | Quando os dados ou a exposição da aplicação exigirem orientações específicas. |
| 5 | Dados e armazenamento | Levantamento de dados, persistência e necessidades de acesso, retenção e recuperação. | Quando a aplicação armazenar ou tratar dados. |
| 6 | Qualidade e testes | Planejamento de verificações proporcionais aos requisitos e riscos identificados. | Quando critérios de qualidade ou testes precisarem de orientação específica. |

Autenticação, arquitetura e integrações são candidatas iniciais porque aparecem no escopo do projeto; a ordem não substitui a avaliação de risco da organização. Por exemplo, uma aplicação com dados sensíveis pode exigir que segurança e proteção de dados sejam priorizadas desde o início. Uma skill somente deve ser criada e ativada após definição e revisão do seu conteúdo e das referências aplicáveis.

## Sugestões de temas para políticas

Os temas abaixo ajudam a identificar políticas existentes ou lacunas a discutir com TI e demais responsáveis. Não são requisitos a aplicar automaticamente. A organização decide quais políticas são necessárias, seu conteúdo, sua abrangência e sua aprovação.

| Tema possível | Questões a avaliar | Relação com skills |
|---|---|---|
| Identidade e acesso | Como a organização define autenticação, autorização e acesso a aplicações? | Autenticação e acesso. |
| Segurança da informação | Quais requisitos de segurança se aplicam ao desenvolvimento e uso das aplicações? | Segurança; arquitetura; autenticação. |
| Dados e privacidade | Como dados são classificados, utilizados, armazenados, compartilhados e descartados? | Dados e armazenamento; segurança. |
| Integrações e APIs | Quais condições orientam o acesso a serviços, APIs e sistemas corporativos? | Integrações corporativas; arquitetura. |
| Desenvolvimento e tecnologias | Quais padrões de desenvolvimento e critérios para tecnologias são adotados? | Arquitetura; qualidade e testes. |
| Operação e continuidade | Quais orientações existem para manutenção, recuperação e continuidade das aplicações? | Arquitetura; dados e armazenamento. |

Políticas reais devem ser fornecidas ou aprovadas pelos responsáveis da organização. Informações sobre tecnologias e serviços disponíveis pertencem aos respectivos catálogos; a política pode referenciá-los sem duplicar suas especificações.

## Adaptar o framework

1. Identifique os casos de uso, riscos e responsáveis pelas decisões na organização.
2. Levante políticas, catálogos e orientações existentes e confirme sua vigência e aplicabilidade.
3. Priorize as skills necessárias para esses casos, considerando as dependências de conteúdo corporativo disponível.
4. Crie as definições usando o [modelo de skill](skills/skill_template.md) e o [modelo de política](policies/policy_template.yaml), mantendo referências por identificadores estáveis.
5. Submeta o conteúdo à revisão e aprovação dos responsáveis apropriados, de acordo com o processo adotado pela organização. Mantenha lacunas e decisões pendentes visíveis.

## Documentação do projeto

- [Visão e arquitetura propostas](CITIZEN_DEVELOPMENT_FRAMEWORK.md).
- [Tarefas e andamento](TASKS.md).
- [Convenções e processo de manutenção](tasks/task_0.md).
- [Formato e ciclo de vida das políticas](tasks/task_2.md).
