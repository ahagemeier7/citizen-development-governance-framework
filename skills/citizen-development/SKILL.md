---
name: citizen-development
description: Use quando uma pessoa solicitar orientação para planejar, desenvolver ou evoluir uma aplicação corporativa com citizen development, inclusive sobre requisitos, arquitetura, segurança e integrações.
metadata:
  id: skill.citizen-development
  version: "0.1.0"
  status: active
  maintainer: a-definir
---

# Citizen development

## Objetivo

Orientar o desenvolvimento de aplicações corporativas a partir da necessidade de negócio, coordenando a consulta ao conteúdo aplicável do framework e deixando claras as decisões, limitações e pendências.

## Quando utilizar

Utilize esta skill ao ajudar alguém a conceber, planejar, implementar ou modificar uma aplicação corporativa. Adapte as etapas ao estágio e ao escopo da solicitação; não exija que o usuário repita informações já fornecidas.

## Informações necessárias

- **Essenciais:** problema e objetivo de negócio, resultado desejado, pessoas ou setores envolvidos e escopo da solicitação.
- **Conforme a atividade:** requisitos funcionais e não funcionais, dados tratados, usuários e acesso, necessidades de armazenamento e integração, restrições e sistemas existentes.
- **Opcionais:** preferências, prazo e outras informações úteis para escolher entre alternativas. Preferências não substituem padrões corporativos aplicáveis.

Peça as informações essenciais que estiverem ausentes e procure as demais conforme forem necessárias. Não solicite senhas, tokens ou outros segredos.

## Referências do framework

Identifique, por descoberta no framework, as políticas, tecnologias, serviços, APIs, templates e skills especializadas aplicáveis à solicitação. Consulte os artefatos disponíveis pelos seus identificadores estáveis e confira versão, status e aplicabilidade. Registre os identificadores e versões efetivamente consultados no resultado, quando relevantes.

Arquitetura, autenticação, segurança, dados e integrações são exemplos de assuntos a investigar, não uma lista de artefatos existentes ou aprovados. As definições e identificadores específicos serão disponibilizados nas respectivas etapas do projeto. Não presuma nomes de ferramentas MCP: use as capacidades de descoberta e consulta disponíveis no ambiente.

## Fluxo recomendado

1. Entenda a necessidade de negócio, o objetivo, os usuários e setores envolvidos. Confirme o escopo e o resultado esperado com o usuário quando houver dúvida relevante.
2. Levante os requisitos funcionais e não funcionais pertinentes, incluindo dados, acesso, segurança, armazenamento e integrações. Diferencie fatos fornecidos, hipóteses e pontos em aberto.
3. Descubra e consulte as políticas, os catálogos e as skills especializadas aplicáveis. Use o conteúdo vigente e aprovado conforme o estado disponível; conteúdo em elaboração não é padrão aprovado. Se uma skill especializada estiver disponível e for pertinente, siga suas orientações e volte a integrar seu resultado ao fluxo geral.
4. Identifique tecnologias e serviços autorizados apenas quando houver evidência nas fontes consultadas. Para integrações, consulte as especificações disponíveis e, quando houver orientação corporativa aplicável, considere o gateway de integrações. Não pressuponha acesso direto a recursos protegidos.
5. Proponha uma arquitetura e um plano de desenvolvimento proporcionais ao pedido e sustentados pelas referências disponíveis. Identifique alternativas e decisões que dependam de confirmação; não apresente uma escolha não verificada como padrão corporativo.
6. Prepare a documentação básica pertinente: objetivo, escopo, requisitos, arquitetura, dados e integrações envolvidos, decisões, referências e pendências. Ajuste a profundidade à atividade solicitada.
7. Elabore um checklist orientativo com os requisitos aplicáveis encontrados e as verificações que ainda dependem de evidência. Indique quando consultar TI para revisão ou aprovação, sem afirmar que o checklist constitui homologação.
8. Oriente ou continue o desenvolvimento das partes para as quais há informação suficiente. Apresente o resultado, as referências usadas, hipóteses, limitações e próximos passos ao usuário.

## Informações ausentes, conflitos e exceções

- Quando faltar informação de negócio essencial, peça esclarecimento e avance nas partes independentes quando possível.
- Quando uma política, tecnologia, serviço, API ou skill aplicável não estiver disponível ou não puder ser verificado, informe a lacuna e oriente a consulta ao TI. Continue o trabalho independente e marque como pendentes as decisões dependentes.
- Não invente políticas, tecnologias aprovadas, serviços, endpoints, provedores de identidade, credenciais ou permissões. Uma proposta genérica ou hipótese não é aprovação corporativa.
- Se fontes aplicáveis divergirem, apresente o conflito e consulte o responsável apropriado; não resolva a divergência presumindo qual regra prevalece. Para exceções, oriente a consulta ao responsável, sem conceder aprovação.
- Não declare conformidade, autorização ou homologação sem evidência suficiente. O framework fornece orientação e descoberta, sem substituir controles ou processos formais da organização.

## Resultado esperado

Orientação ou artefatos adequados à solicitação, acompanhados de documentação básica, referências efetivamente consultadas e suas versões quando relevantes, decisões e hipóteses, checklist orientativo e pendências que exijam informações ou revisão do TI.

## Checklist de conclusão

- [ ] A necessidade, o escopo e os envolvidos foram considerados.
- [ ] Os requisitos relevantes e as informações ausentes foram identificados.
- [ ] As fontes aplicáveis disponíveis foram consultadas e suas referências registradas quando relevantes.
- [ ] As escolhas propostas distinguem evidências, hipóteses e decisões pendentes.
- [ ] A documentação e o checklist orientativo são proporcionais à solicitação.
- [ ] Limitações, conflitos e necessidade de consulta ao TI foram comunicados quando aplicáveis.
- [ ] Nenhuma aprovação, autorização ou homologação foi presumida.
