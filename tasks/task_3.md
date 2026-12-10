3. Implementação do framework
T10 — Projetar carregamento, validação, descoberta e resolução de conteúdo
Objetivo e escopo
O Citizen Development Governance Framework (CDGF) disponibiliza conhecimento corporativo para assistentes de IA através de ferramentas MCP somente de leitura. O core deve funcionar independentemente do protocolo MCP. Nesta etapa, não implementar gateway, inventário de aplicações, aprovação operacional, envio de e-mails, CI/CD ou integrações com sistemas corporativos. Não inventar tecnologias aprovadas nem políticas corporativas.
Estrutura proposta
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
Os nomes internos podem evoluir sem alterar os identificadores públicos. Os conteúdos permanecem em skills/, policies/ e catalog/. Não reintroduzir a pasta global templates/; skill_template.md e templates YAML são referências de autoria, não artefatos consultáveis. Assets de skills não são expostos automaticamente.
Responsabilidades
models.py — contratos de dados
- Definir modelos Pydantic conforme os formatos já acordados: skills (frontmatter e corpo Markdown), políticas, catálogos por categoria, tecnologias individuais, serviços e especificações de APIs quando seus formatos estiverem definidos.
- Validar tipos, campos obrigatórios, identificadores e namespaces, versões SemVer dos artefatos, status e metadados contraditórios. Separar versão do catálogo e versões das tecnologias; respeitar o esquema de versões de cada tecnologia.
- Validar a correspondência entre category e o ID catalog.technology.<category>. Usar identificadores de categoria em minúsculas, com hífens quando necessário.
- Rejeitar IDs duplicados dentro do catálogo. A unicidade global e as referências cruzadas são verificadas pelo registry.
- Não acessar arquivos, MCP ou infraestrutura. Não criar modelos para funcionalidades fora do escopo atual.
content_loader.py — leitura segura
- Receber somente caminhos internos provenientes da descoberta controlada, nunca argumentos físicos fornecidos pelo cliente.
- Ler Markdown e YAML, extrair frontmatter e interpretar YAML com carregador seguro (sem construção arbitrária de objetos). Rejeitar chaves YAML duplicadas, impor limites razoáveis de tamanho e tratar conteúdo malformado como erro.
- Validar raiz permitida, tipo, extensão e caminho real; impedir fuga por symlinks. Restringir a leitura aos diretórios e padrões de arquivos conhecidos. Excluir templates, .gitkeep e arquivos auxiliares não registráveis.
- Arquivo ausente é erro de conteúdo, não conteúdo vazio. Não decidir aprovação ou exposição.
- O loader será utilizado na inicialização, não a cada chamada MCP.
registry.py — descoberta e snapshot em memória
- Descobrir skills por SKILL.md, políticas pelos padrões YAML definidos e catálogos por catalog/<categoria>/technologies.yaml; outros tipos exigem regra de descoberta e schema explícitos.
- Usar o loader e os modelos para construir um índice de objetos já validados, indexados por ID estável. Guardar origem física apenas para diagnóstico interno.
- Indexar tanto o catálogo quanto suas tecnologias individuais. Uma tecnologia herda o contexto do catálogo (categoria, versão do documento e demais metadados aplicáveis). Não duplicar registros de uma mesma tecnologia.
- Detectar IDs ausentes, duplicados globalmente, namespaces incompatíveis e categorias conflitantes.
- Validar referências cruzadas em uma segunda passagem, após indexar todos os artefatos. Detectar referências ausentes, tipos incompatíveis e ciclos; não realizar expansão recursiva ilimitada. Referências meramente relacionadas podem formar ciclos, desde que não causem resolução infinita.
- Distinguir conteúdo existente de conteúdo publicável. Drafts e itens retirados podem constar no índice interno, mas não nas consultas normais.
- Manter snapshot consistente, somente leitura para consumidores. Não devolver referências mutáveis que permitam alterar o índice.
- No MVP, reconstruir o índice apenas na inicialização. Mudanças de arquivos só entram em vigor após reiniciar o servidor. Não implementar watcher ou recarga dinâmica agora.
- Se um erro comprometer a integridade do conteúdo publicado, falhar na inicialização, com diagnóstico local; não servir um snapshot parcialmente validado. Drafts não devem ser publicados; sua validação pode ser tratada separadamente, sem permitir colisões de IDs.
resolver.py — consultas e regras de exposição
- Receber IDs estáveis ou parâmetros semânticos explicitamente definidos (por exemplo, category), nunca paths.
- Consultar exclusivamente o snapshot validado em memória; não reler arquivos durante consultas.
- Validar formato de argumentos, existência, tipo e status, além do contexto de exposição definido pelo servidor.
- Separar status de publicação do catálogo e status de aprovação de cada tecnologia. Um catálogo ativo pode conter registros não aprovados; não apresentá-los como opções autorizadas. Uma tecnologia só é candidata a recomendação se o catálogo e o registro estiverem ativos e a aprovação e as condições aplicáveis permitirem seu uso. Não tratar lista de versões aprovada vazia como autorização irrestrita; exclusões prevalecem. Não inferir compatibilidade quando o esquema de versões não puder ser interpretado.
- Retornar dados e versão do artefato, sem caminhos internos. Para tecnologias individuais, incluir a versão do catálogo de origem.
- Resolver referências registradas e compatíveis com o contexto; reportar pendências de forma explícita, sem inventar dados.
- Aplicar os mesmos critérios de exposição em listagens e consultas individuais.
mcp_server/server.py e tools.py
- server.py: montar as dependências, carregar o registry e iniciar o servidor com o SDK oficial MCP.
- tools.py: declarar funções, descrições e schemas de entrada e saída, delegando a lógica ao resolver. Não implementar leitura direta de arquivos nessas funções.
- config/settings.py: definir a raiz de conteúdo e configurações internas; não aceitar raiz fornecida pelo chamador MCP.
Fluxo de inicialização
1. Carregar configuração e regras de descoberta.
2. Localizar apenas arquivos candidatos permitidos.
3. Ler e interpretar conteúdo com o loader.
4. Validar os modelos Pydantic.
5. Indexar catálogos e tecnologias individuais, além dos demais artefatos.
6. Validar unicidade global e referências cruzadas.
7. Publicar o snapshot em memória somente após validação bem-sucedida.
8. Iniciar atendimento MCP.
Descoberta dinâmica e parâmetros das ferramentas MCP
O assistente não deve depender de conhecer a estrutura física ou os namespaces internos. O MCP publica nomes, descrições e schemas dos parâmetros de suas ferramentas. O cliente pode descobrir categorias e IDs em tempo de execução. As descrições orientam a escolha do modelo, mas não garantem invocação.

Contratos propostos (a implementação das ferramentas pode ficar para a tarefa correspondente):
Ferramenta	Entrada	Retorno
list_technology_categories	nenhuma	Categorias ativas, com category, name, description e catalog_id
get_technology_catalog	category: str	Catálogo ativo, versão e registros com status, aprovação, versões e restrições claramente identificados
get_approved_technologies	category: str	Opções aprovadas e condicionais explicitamente diferenciadas, sem presumir que condições foram satisfeitas
list_skills	nenhuma	IDs, nomes, descrições e versões de skills ativas
get_skill	skill_id: str	Skill ativa
list_policies	nenhuma	IDs, nomes, descrições e versões de políticas ativas
get_policy	policy_id: str	Política ativa


As listagens devem ser geradas pelo registry, não por uma lista fixa no código. O catálogo completo pode incluir registros não aprovados para informar restrições; a ferramenta de opções aprovadas não deve incluir proibidos, não avaliados ou experimentais como opções ordinárias. Categorias vazias podem ser retornadas com lista vazia, indicando ausência de opções aprovadas.

Exemplo ilustrativo de retorno de list_technology_categories():
{"categories": [{"category": "api", "name": "API Technologies", "description": "Tecnologias para desenvolvimento de APIs", "catalog_id": "catalog.technology.api"}]}
O modelo passa o valor api para get_technology_catalog(category="api"). A descrição dessa ferramenta deve dizer: consulte list_technology_categories quando não conhecer a categoria; use exatamente a categoria retornada; não invente valores.

Tradução conceitual no resolver:
def resolve_technology_catalog(self, category: str):
    validate_category(category)  # valida sintaxe, sem normalização ambígua
    artifact_id = f"catalog.technology.{category}"
    return self.resolve(artifact_id, expected_type="technology-catalog")
Esse trecho é pseudocódigo de contrato, não implementação pronta. O método resolve consulta o índice e aplica as regras de exposição. A interpolação forma somente um ID, nunca um caminho. O registry garante que o ID e a categoria do YAML sejam coerentes. Categorias desconhecidas retornam erro controlado, orientando uma nova descoberta.

Uma nova pasta catalog/artificial-intelligence/technologies.yaml, com metadados válidos e status ativo, aparecerá na descoberta após reiniciar o servidor, sem mudanças no Python. Novos tipos de artefato, diferentemente de novas categorias, exigem registro explícito e schema.
Status e referências
- draft: não expor em consultas normais.
- active: disponível para consulta, sujeito a regras adicionais de exposição e aprovação.
- deprecated: não retornar por padrão; eventual consulta específica deve apresentar aviso e substituto, quando houver.
- retired: não apresentar como disponível.
Não implementar ferramentas de histórico no MVP. Validar referências quanto à existência e ao tipo; verificar status na resolução. Referência indisponível ou ausente deve gerar pendência ou erro controlado, nunca ser substituída por inferência. A aprovação de tecnologias continua externa ao framework. Status de conteúdo não autentica nem autoriza usuários.
Erros e segurança
Categorias de erro público: unknown_id, invalid_id, invalid_artifact, missing_reference, artifact_not_active, access_denied, internal_load_error; pode-se acrescentar unknown_category para tornar a descoberta mais clara.

Respostas MCP não devem conter paths absolutos, stack traces, credenciais, conteúdo não autorizado ou detalhes do filesystem. Logs locais devem ser protegidos e redigidos para não registrar segredos. Validar campos proibidos e manter credenciais fora dos conteúdos; verificações automatizadas não garantem ausência de segredos em texto livre. Autenticação de acesso remoto é uma responsabilidade separada e necessária antes de expor conteúdo corporativo; não presumir que instruções do modelo ou o status ativo oferecem segurança de acesso.
Testes e critérios de aceite
- Modelos: tipos inválidos, namespaces, versões, status e conflitos de metadados.
- Loader: YAML/Markdown válidos e inválidos, arquivo ausente, chaves duplicadas, paths fora da raiz e symlinks de fuga.
- Registry: descoberta controlada, exclusão de templates, IDs duplicados, categorias novas, indexação de tecnologias individuais, validação de referências e falha segura de inicialização.
- Resolver: IDs desconhecidos, tipos incompatíveis, status não publicáveis, referências ausentes e ciclos; filtragem de aprovações e versões; ausência de caminhos nas respostas.
- Descoberta: listar categorias reais e consultar com o valor retornado; nova categoria sem alteração de código; categoria desconhecida ou malformada gera erro seguro.
- Snapshot: consultas não releem arquivos; alterações só aparecem após reconstrução na inicialização; consumidores não modificam objetos do índice.
- Testar o core com Pytest sem servidor MCP. Quando a superfície MCP for implementada, testar descoberta e chamadas com cliente oficial/Inspector e, se disponível, ChatGPT.
Ordem sugerida de implementação
1. models.py — contratos existentes.
2. content_loader.py — leitura segura.
3. registry.py — snapshot e descoberta.
4. resolver.py — consultas e regras de exposição.
5. Testes do core.
6. Superfície MCP em tarefa correspondente.
Resultado esperado: desenho aprovado para um core determinístico, extensível e independente de MCP, que carrega conteúdo validado na inicialização, permite descoberta dinâmica e consultas por identificadores sem expor arquivos internos. Este documento consolida decisões propostas para a T10; não representa implementação realizada.

## T11 — Implementar operações MCP somente de leitura

Esta tarefa está pendente. A superfície inicial deverá permitir descoberta e recuperação de skills, políticas, catálogos, perfis e templates aprovados.

As operações não deverão executar ações em APIs corporativas ou sistemas de produção.

## T12 — Testar o funcionamento do MVP

Esta tarefa está pendente. O teste deverá validar o MVP ponta a ponta em um fluxo representativo de desenvolvimento assistido, sem executar operações em APIs corporativas ou sistemas de produção.

Os testes deverão verificar:

- descoberta e recuperação do conteúdo aprovado;
- comportamento de identificadores conhecidos e desconhecidos;
- limites de acesso;
- consistência entre skills, políticas e catálogos consultados;
- apresentação clara de pendências e informações ausentes;
- ausência de ações administrativas ou operacionais em sistemas corporativos.

O resultado esperado é um fluxo reproduzível, demonstrável e com pendências registradas.

## T13 — Adicionar testes técnicos e documentação de uso

Esta tarefa está pendente. Os testes deverão cobrir:

- carregamento e validação;
- identificadores inválidos;
- comportamento das ferramentas;
- limites de acesso;
- consistência entre implementação e documentação.
