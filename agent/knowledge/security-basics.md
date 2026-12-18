# Fundamentos para avaliar um achado

Uma **vulnerabilidade** é uma fraqueza no código, na configuração ou no processo. Uma **ameaça** é algo que pode tirar proveito dessa fraqueza ou causar dano. O **risco** depende da chance de isso acontecer e da consequência para aquele ativo. A mesma consulta pode ter prioridades diferentes em um exercício local e em um serviço com dados de clientes.

| Dimensão | Pergunta para a análise |
| --- | --- |
| Confidencialidade | Quem poderia ler algo além do permitido? |
| Integridade | Quem poderia alterar um dado ou fazer o sistema tomar uma decisão incorreta? |
| Disponibilidade | Quem ficaria sem acesso e por quanto tempo? |

## Matriz qualitativa do laboratório

Avalie o **impacto** como baixo para dados fictícios e efeitos locais fáceis de reverter, médio para prejuízo limitado a um grupo ou serviço recuperável e alto para perda relevante de dados sensíveis, controle ou serviço essencial. Avalie a **probabilidade** como baixa para acesso restrito com pré-condições fortes, média para acesso limitado com controles parciais e alta para um caminho diretamente alcançável com poucas barreiras. Justifique os dois e marque “pendente” quando a evidência for insuficiente.

| Probabilidade × impacto | Baixo | Médio | Alto |
| --- | --- | --- | --- |
| Baixa | Baixa | Baixa | Média |
| Média | Baixa | Média | Alta |
| Alta | Média | Alta | Alta |

A célula indica a **severidade contextual** para priorização neste projeto. CVSS tem método próprio. Uma correção confirmada recebe o estado “mitigado no trecho revisto”. Novas condições ou novos achados merecem avaliação própria.

## Boas práticas que deixam evidência

- Em SQL, mantenha a instrução fixa e envie os valores pelo mecanismo de parâmetros do driver. Valide também se entradas legítimas, inclusive nomes com apóstrofo, continuam aceitas.
- Proteja senhas com derivação própria para senhas e sal individual. Restrinja privilégios à operação necessária e limite os segredos e dados que aparecem em logs.
- Em infraestrutura, confronte serviços publicados com a finalidade de cada um. Documente atualizações, controles de acesso e uma forma de recuperar o serviço antes de mudar a configuração.
- Use uma CWE para nomear uma classe de fraqueza. A técnica ATT&CK descreve um possível comportamento no contexto de um adversário. Para SQL Injection, a classe é CWE-89. T1190 pode se aplicar quando há exploração de uma aplicação exposta para obter acesso inicial. Encontrar concatenação em uma função local, por si só, não demonstra esse comportamento.

[MITRE CWE-89](https://cwe.mitre.org/data/definitions/89.html) · [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) · [Parâmetros em sqlite3](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)
