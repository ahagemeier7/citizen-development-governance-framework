# 3. Implementação do framework

## T10 — Projetar carregamento, validação, descoberta e resolução de conteúdo

### Objetivo e escopo

O **Citizen Development Governance Framework (CDGF)** disponibiliza conhecimento corporativo para assistentes de IA através de ferramentas MCP somente de leitura.

O core deve funcionar independentemente do protocolo MCP. Nesta etapa, não implementar:

- gateway;
- inventário de aplicações;
- aprovação operacional;
- envio de e-mails;
- CI/CD;
- integrações com sistemas corporativos.

Não inventar tecnologias aprovadas nem políticas corporativas.

### Estrutura proposta

```text
src/cdgf/
├── core/
│   ├── content_loader.py
│   ├── registry.py
│   ├── models.py
│   └── resolver.py
├── mcp_server/
│   ├── server.py
│   └── tools.py
└── config/
    └── settings.py
```

Os nomes internos podem evoluir sem alterar os identificadores públicos. Os conteúdos permanecem em `skills/`, `policies/` e `catalog/`.

Não reintroduzir a pasta global `templates/`:

- `skill_template.md` e os templates YAML são referências de autoria;
- não são artefatos consultáveis;
- assets de skills não são expostos automaticamente.

### Responsabilidades

#### `models.py` — contratos de dados

- Definir modelos Pydantic conforme os formatos já acordados:
  - skills (frontmatter e corpo Markdown);
  - políticas;
  - catálogos por categoria;
  - tecnologias individuais;
  - serviços;
  - especificações de APIs, quando seus formatos estiverem definidos.
- Validar:
  - tipos;
  - campos obrigatórios;
  - identificadores e namespaces;
  - versões SemVer dos artefatos;
  - status;
  - metadados contraditórios.
- Separar a versão do catálogo das versões das tecnologias e respeitar o esquema de versões de cada tecnologia.
- Validar a correspondência entre `category` e o ID `catalog.technology.<category>`.
- Usar identificadores de categoria em minúsculas, com hífens quando necessário.
- Rejeitar IDs duplicados dentro do catálogo.
- Verificar unicidade global e referências cruzadas pelo registry.
- Não acessar arquivos, MCP ou infraestrutura.
- Não criar modelos para funcionalidades fora do escopo atual.

#### `content_loader.py` — leitura segura

- Receber somente caminhos internos provenientes da descoberta controlada, nunca argumentos físicos fornecidos pelo cliente.
- Ler Markdown e YAML.
- Extrair frontmatter e interpretar YAML com carregador seguro, sem construção arbitrária de objetos.
- Rejeitar chaves YAML duplicadas.
- Impor limites razoáveis de tamanho.
- Tratar conteúdo malformado como erro.
- Validar:
  - raiz permitida;
  - tipo;
  - extensão;
  - caminho real.
- Impedir fuga por symlinks.
- Restringir a leitura aos diretórios e padrões de arquivos conhecidos.
- Excluir templates, `.gitkeep` e arquivos auxiliares não registráveis.
- Tratar arquivo ausente como erro de conteúdo, não como conteúdo vazio.
- Não decidir aprovação ou exposição.
- Utilizar o loader na inicialização, não a cada chamada MCP.

#### `registry.py` — descoberta e snapshot em memória

- Descobrir:
  - skills por `SKILL.md`;
  - políticas pelos padrões YAML definidos;
  - catálogos por `catalog/<categoria>/technologies.yaml`.
- Outros tipos exigem regra de descoberta e schema explícitos.
- Usar o loader e os modelos para construir um índice de objetos validados, indexados por ID estável.
- Guardar origem física apenas para diagnóstico interno.
- Indexar tanto o catálogo quanto suas tecnologias individuais.
- Fazer uma tecnologia herdar o contexto do catálogo:
  - categoria;
  - versão do documento;
  - demais metadados aplicáveis.
- Não duplicar registros da mesma tecnologia.
- Detectar:
  - IDs ausentes;
  - IDs duplicados globalmente;
  - namespaces incompatíveis;
  - categorias conflitantes.
- Validar referências cruzadas em uma segunda passagem, após indexar todos os artefatos.
- Detectar referências:
  - ausentes;
  - com tipos incompatíveis;
  - em ciclos.
- Não realizar expansão recursiva ilimitada.
- Permitir ciclos em referências meramente relacionadas, desde que não causem resolução infinita.
- Distinguir conteúdo existente de conteúdo publicável.
- Permitir que drafts e itens retirados constem no índice interno, mas não nas consultas normais.
- Manter snapshot consistente e somente leitura para consumidores.
- Não devolver referências mutáveis que permitam alterar o índice.
- No MVP, reconstruir o índice apenas na inicialização.
- Aplicar mudanças de arquivos somente após reiniciar o servidor.
- Não implementar watcher ou recarga dinâmica nesta etapa.
- Se um erro comprometer a integridade do conteúdo publicado:
  - falhar na inicialização;
  - emitir diagnóstico local;
  - não servir um snapshot parcialmente validado.
- Não publicar drafts.
- Tratar a validação de drafts separadamente, sem permitir colisões de IDs.

#### `resolver.py` — consultas e regras de exposição

- Receber:
  - IDs estáveis;
  - parâmetros semânticos explicitamente definidos, como `category`.
- Nunca receber paths.
- Consultar exclusivamente o snapshot validado em memória.
- Não reler arquivos durante consultas.
- Validar:
  - formato dos argumentos;
  - existência;
  - tipo;
  - status;
  - contexto de exposição definido pelo servidor.
- Separar:
  - status de publicação do catálogo;
  - status de aprovação de cada tecnologia.
- Um catálogo ativo pode conter registros não aprovados.
- Não apresentar registros não aprovados como opções autorizadas.
- Uma tecnologia só é candidata a recomendação quando:
  - o catálogo estiver ativo;
  - o registro estiver ativo;
  - a aprovação estiver concedida;
  - as condições aplicáveis permitirem seu uso.
- Não tratar uma lista vazia de versões aprovadas como autorização irrestrita.
- Fazer prevalecer as exclusões.
- Não inferir compatibilidade quando o esquema de versões não puder ser interpretado.
- Retornar:
  - dados;
  - versão do artefato.
- Não retornar caminhos internos.
- Para tecnologias individuais, incluir a versão do catálogo de origem.
- Resolver referências registradas e compatíveis com o contexto.
- Reportar pendências explicitamente, sem inventar dados.
- Aplicar os mesmos critérios de exposição em listagens e consultas individuais.

#### `mcp_server/server.py` e `mcp_server/tools.py`

**`server.py`**

- Montar as dependências.
- Carregar o registry.
- Iniciar o servidor com o SDK oficial MCP.

**`tools.py`**

- Declarar funções, descrições e schemas de entrada e saída.
- Delegar a lógica ao resolver.
- Não implementar leitura direta de arquivos nessas funções.

#### `config/settings.py`

- Definir a raiz de conteúdo e configurações internas.
- Não aceitar raiz fornecida pelo chamador MCP.

### Fluxo de inicialização

1. Carregar configuração e regras de descoberta.
2. Localizar apenas arquivos candidatos permitidos.
3. Ler e interpretar conteúdo com o loader.
4. Validar os modelos Pydantic.
5. Indexar catálogos e tecnologias individuais, além dos demais artefatos.
6. Validar unicidade global e referências cruzadas.
7. Publicar o snapshot em memória somente após validação bem-sucedida.
8. Iniciar atendimento MCP.

### Descoberta dinâmica e parâmetros das ferramentas MCP

O assistente não deve depender de conhecer a estrutura física ou os namespaces internos.

O MCP publica:

- nomes;
- descrições;
- schemas dos parâmetros de suas ferramentas.

O cliente pode descobrir categorias e IDs em tempo de execução. As descrições orientam a escolha do modelo, mas não garantem invocação.

### Contratos propostos

> A implementação das ferramentas pode ficar para a tarefa correspondente.

| Ferramenta | Entrada | Retorno |
| --- | --- | --- |
| `list_technology_categories` | Nenhuma | Categorias ativas com `category`, `name`, `description` e `catalog_id` |
| `get_technology_catalog` | `category: str` | Catálogo ativo, versão e registros com status, aprovação, versões e restrições claramente identificados |
| `get_approved_technologies` | `category: str` | Opções aprovadas e condicionais explicitamente diferenciadas, sem presumir que condições foram satisfeitas |
| `list_skills` | Nenhuma | IDs, nomes, descrições e versões de skills ativas |
| `get_skill` | `skill_id: str` | Skill ativa |
| `list_policies` | Nenhuma | IDs, nomes, descrições e versões de políticas ativas |
| `get_policy` | `policy_id: str` | Política ativa |

As listagens devem ser geradas pelo registry, não por uma lista fixa no código.

- O catálogo completo pode incluir registros não aprovados para informar restrições.
- A ferramenta de opções aprovadas não deve incluir proibidos, não avaliados ou experimentais como opções ordinárias.
- Categorias vazias podem ser retornadas com lista vazia, indicando ausência de opções aprovadas.

Exemplo ilustrativo de retorno de `list_technology_categories()`:

```json
{
  "categories": [
    {
      "category": "api",
      "name": "API Technologies",
      "description": "Tecnologias para desenvolvimento de APIs",
      "catalog_id": "catalog.technology.api"
    }
  ]
}
```

O modelo passa o valor `api` para `get_technology_catalog(category="api")`.

A descrição dessa ferramenta deve informar:

- consulte `list_technology_categories` quando não conhecer a categoria;
- use exatamente a categoria retornada;
- não invente valores.

#### Tradução conceitual no resolver

```python
def resolve_technology_catalog(self, category: str):
    validate_category(category)  # valida sintaxe, sem normalização ambígua
    artifact_id = f"catalog.technology.{category}"
    return self.resolve(
        artifact_id,
        expected_type="technology-catalog",
    )
```

Este trecho é pseudocódigo de contrato, não implementação pronta.

- A interpolação forma somente um ID, nunca um caminho.
- O registry garante que o ID e a categoria do YAML sejam coerentes.
- Categorias desconhecidas retornam erro controlado, orientando uma nova descoberta.

Uma nova pasta `catalog/artificial-intelligence/technologies.yaml`, com metadados válidos e status ativo, aparecerá na descoberta após reiniciar o servidor, sem mudanças no Python.

Novos tipos de artefato, diferentemente de novas categorias, exigem registro explícito e schema.

### Status e referências

- `draft`: não expor em consultas normais.
- `active`: disponível para consulta, sujeito a regras adicionais de exposição e aprovação.
- `deprecated`: não retornar por padrão; eventual consulta específica deve apresentar aviso e substituto, quando houver.
- `retired`: não apresentar como disponível.

Não implementar ferramentas de histórico no MVP.

Validar referências quanto a:

- existência;
- tipo;
- status na resolução.

Uma referência indisponível ou ausente deve gerar pendência ou erro controlado, nunca ser substituída por inferência.

A aprovação de tecnologias continua externa ao framework.

- Status de conteúdo não autentica nem autoriza usuários.

### Erros e segurança

Categorias de erro público:

- `unknown_id`;
- `invalid_id`;
- `invalid_artifact`;
- `missing_reference`;
- `artifact_not_active`;
- `access_denied`;
- `internal_load_error`.

Pode-se acrescentar `unknown_category` para tornar a descoberta mais clara.

Respostas MCP não devem conter:

- paths absolutos;
- stack traces;
- credenciais;
- conteúdo não autorizado;
- detalhes do filesystem.

Logs locais devem ser protegidos e redigidos para não registrar segredos.

- Validar campos proibidos.
- Manter credenciais fora dos conteúdos.
- Verificações automatizadas não garantem ausência de segredos em texto livre.
- Autenticação de acesso remoto é uma responsabilidade separada e necessária antes de expor conteúdo corporativo.
- Não presumir que instruções do modelo ou o status ativo ofereçam segurança de acesso.

### Testes e critérios de aceite

#### Modelos

- Tipos inválidos.
- Namespaces.
- Versões.
- Status.
- Conflitos de metadados.

#### Loader

- YAML e Markdown válidos e inválidos.
- Arquivo ausente.
- Chaves duplicadas.
- Paths fora da raiz.
- Symlinks de fuga.

#### Registry

- Descoberta controlada.
- Exclusão de templates.
- IDs duplicados.
- Categorias novas.
- Indexação de tecnologias individuais.
- Validação de referências.
- Falha segura de inicialização.

#### Resolver

- IDs desconhecidos.
- Tipos incompatíveis.
- Status não publicáveis.
- Referências ausentes e ciclos.
- Filtragem de aprovações e versões.
- Ausência de caminhos nas respostas.

#### Descoberta

- Listar categorias reais e consultar com o valor retornado.
- Criar uma nova categoria sem alteração de código.
- Fazer categoria desconhecida ou malformada gerar erro seguro.

#### Snapshot

- Consultas não releem arquivos.
- Alterações só aparecem após reconstrução na inicialização.
- Consumidores não modificam objetos do índice.

#### Execução dos testes

- Testar o core com Pytest, sem servidor MCP.
- Quando a superfície MCP for implementada:
  - testar descoberta e chamadas com cliente oficial ou Inspector;
  - testar com ChatGPT, se disponível.

### Ordem sugerida de implementação

1. `models.py` — contratos existentes.
2. `content_loader.py` — leitura segura.
3. `registry.py` — snapshot e descoberta.
4. `resolver.py` — consultas e regras de exposição.
5. Testes do core.
6. Superfície MCP em tarefa correspondente.

### Resultado esperado

Desenho aprovado para um core determinístico, extensível e independente de MCP, que:

- carrega conteúdo validado na inicialização;
- permite descoberta dinâmica;
- permite consultas por identificadores;
- não expõe arquivos internos.

Este documento consolida decisões propostas para a T10 e não representa implementação realizada.

## T11 — Implementar operações MCP somente de leitura

Esta tarefa está pendente.

A superfície inicial deverá permitir descoberta e recuperação de:

- skills;
- políticas;
- catálogos;
- perfis;
- templates aprovados.

As operações não deverão executar ações em APIs corporativas ou sistemas de produção.

## T12 — Testar o funcionamento do MVP

Esta tarefa está pendente.

O teste deverá validar o MVP ponta a ponta em um fluxo representativo de desenvolvimento assistido, sem executar operações em APIs corporativas ou sistemas de produção.

Os testes deverão verificar:

- descoberta e recuperação do conteúdo aprovado;
- comportamento de identificadores conhecidos e desconhecidos;
- limites de acesso;
- consistência entre skills, políticas e catálogos consultados;
- apresentação clara de pendências e informações ausentes;
- ausência de ações administrativas ou operacionais em sistemas corporativos.

O resultado esperado é um fluxo reproduzível, demonstrável e com pendências registradas.

## T13 — Adicionar testes técnicos e documentação de uso

Esta tarefa está pendente.

Os testes deverão cobrir:

- carregamento e validação;
- identificadores inválidos;
- comportamento das ferramentas;
- limites de acesso;
- consistência entre implementação e documentação.
