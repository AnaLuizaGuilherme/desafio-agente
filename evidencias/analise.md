# Revisão do login SQLite

## Qual é a falha?

Em `autenticar`, a [versão inicial](app-antes.py.txt) concatena o nome digitado à cláusula `WHERE`. Assim, o analisador SQL interpreta parte da entrada como sintaxe. Um sobrenome perfeitamente legítimo, como D'Ávila, já basta para revelar o defeito. Em um sistema alcançável, a manipulação da consulta poderia mudar quais registros ela devolve. Nesta implementação ainda existe uma comparação de senha depois da busca. A revisão não demonstrou acesso a uma conta alheia.

| Campo | Avaliação da versão inicial |
| --- | --- |
| Contexto e evidência | Uma pessoa opera o programa no terminal. O banco vive na memória do processo, só contém uma conta fictícia e desaparece ao sair. O nome chega por concatenação a `banco.execute`. |
| Impacto | Baixo neste laboratório. Um nome válido impede o login e interrompe a sessão, afetando a disponibilidade local. |
| Probabilidade | Alta para essa falha funcional quando uma pessoa cadastra um nome com apóstrofo. A entrada chega diretamente à consulta. |
| Severidade contextual | Média para o cenário de interrupção acima, pela célula alta × baixo. A probabilidade de uma invasão externa é uma pergunta diferente e o programa só recebe entrada local. |
| Correção | O [app.py](../app.py) usa uma instrução fixa com `nome = ?` e envia o nome em uma tupla. O driver trata inclusive o apóstrofo como parte do valor. A verificação da senha continua após a busca. |
| Validação e risco residual | O mesmo cadastro que gerava erro passou a autenticar. Os testes verificam também a recusa de senha incorreta e de conta desconhecida, além dos argumentos entregues ao driver. A mitigação foi confirmada para a consulta revisada. |

A classe da falha é **CWE-89**. A técnica **T1190 — Exploit Public-Facing Application** seria pertinente se uma aplicação acessível pela internet fosse explorada para obter acesso inicial. O programa deste repositório roda em um terminal local. [CWE-89](https://cwe.mitre.org/data/definitions/89.html) · [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/)

## O que foi executado

O cadastro e o login foram repetidos em dois bancos temporários distintos, com o mesmo sobrenome e a mesma senha fictícia. A saída está na [comparação antes e depois](comparacao.txt). Os [resultados dos quatro testes](testes.txt) vêm de `python -m unittest -v test_app`. O teste do contrato inspeciona a chamada ao driver e os três testes funcionais usam SQLite real em memória.

## O que mudaria numa aplicação pública?

Se esse código fosse usado em uma API pública, seria preciso verificar quais parâmetros atingem essa consulta, quais dados o processo consegue ler e quais decisões dependem do registro retornado. Dados pessoais ou privilégios mais amplos podem elevar o impacto. A matriz permanece pendente para esse cenário até conhecer as condições reais.
