### T07 — Definir o catálogo de tecnologias

O catálogo de tecnologias do CDGF deverá ser organizado por categorias, utilizando um único arquivo `technologies.yaml` dentro de cada diretório de categoria.

Cada arquivo deverá conter os metadados gerais do catálogo e uma lista de tecnologias cadastradas, com seus respectivos metadados, versões aprovadas, condições e restrições de utilização.

Utilizar o arquivo `catalog/technology_catalog_template.yaml` como referência estrutural para a criação dos catálogos.

**Requisitos:**

- Utilizar um schema YAML compartilhado entre todas as categorias.
- Permitir múltiplas tecnologias dentro de cada arquivo.
- Manter identificadores únicos e estáveis para cada tecnologia.
- Versionar cada catálogo de forma independente, utilizando SemVer.
- Separar o versionamento do catálogo das versões aprovadas das tecnologias.
- Permitir referências a políticas, skills e outros itens do catálogo.
- Permitir a criação de novas categorias sem necessidade de alteração no código do servidor MCP.
- Excluir o arquivo de template do mecanismo de descoberta de catálogos.
- Manter a pasta `integrations/` destinada às especificações de integrações corporativas, com formato próprio a ser definido posteriormente.

Nesta etapa, criar somente a estrutura de diretórios, o template YAML e os arquivos `technologies.yaml` com suas respectivas listas de tecnologias vazias.

Não selecionar tecnologias, presumir aprovações ou definir versões autorizadas por conta própria.

O processo de manutenção e aprovação deverá respeitar as convenções estabelecidas nas tarefas T01 e T02.

O objetivo é permitir que o assistente de IA consulte futuramente todas as tecnologias aprovadas para uma determinada categoria através do servidor MCP.