### T03 — Definir o formato padrão de uma skill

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

As skills deverão orientar a execução de atividades, sem duplicar requisitos corporativos pertencentes às políticas ou especificações pertencentes aos catálogos.

As referências deverão utilizar os identificadores estáveis dos artefatos, independentemente da localização física dos arquivos.

O arquivo `skill_template.md` não deverá ser registrado ou disponibilizado pelo MCP como uma skill executável.

Remover a pasta `templates/` da estrutura inicial do framework e atualizar as documentações e referências existentes, verificando previamente se existem dependências dessa pasta.

Nesta etapa, não implementar um mecanismo de geração automática de skills. O template deverá funcionar apenas como referência estrutural para a criação manual ou assistida por IA de novas skills.