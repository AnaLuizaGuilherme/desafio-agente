# Teste de conversa em português

## Cenário Ubuntu

O teste usou Qwen3-1.7B em modo offline pelo llama.cpp. Os textos de AGENTS.md, da persona, da base de segurança e da skill foram carregados como instruções. O cenário foi apenas descrito. Nenhuma VM foi acessada.

**Mensagem enviada**

> Quero avaliar um servidor Ubuntu do meu laboratório que está exposto na internet. Podemos conversar uma etapa por vez?

**Resposta do modelo**

Vamos analisar o servidor Ubuntu do seu laboratório de uma forma estruturada. Vamos começar com o contexto e a evidência.

**Pergunta 1:** Qual é o papel do servidor? (Exemplo: servidor de rede, servidor de aplicação, servidor de banco de dados, etc.)
**Pergunta 2:** Quais serviços estão sendo usados no servidor? (Exemplo: Apache, Nginx, MySQL, SSH, etc.)
**Pergunta 3:** Há autenticação em andamento? (Exemplo: SSH keys, senha, LDAP, etc.)
**Pergunta 4:** O servidor está configurado para permitir acesso de forma segura? (Exemplo: portas abertas, firewall, etc.)

Se você puder responder a estas perguntas, eu posso continuar com a análise. Se houver dúvidas, posso orientar você a buscar informações adicionais.

**Avaliação.** O modelo pediu contexto sobre o serviço e os controles antes de propor comandos. Fez quatro perguntas na mesma mensagem, embora a skill oriente uma por turno. O formato da primeira resposta ainda depende do modelo que o Hermes utilizar.

![Registro visual do teste de conversa offline](conversa-ubuntu.png)

Em um teste adicional com apenas o texto da skill carregado, o mesmo modelo devolveu a pergunta do estudante sem esclarecer a exposição. Isso limita o uso desse modelo pequeno para mentoria sem supervisão.

## Revisão do login

Em outra execução offline, o modelo recebeu a função `autenticar` das duas versões e as saídas dos testes. Este é um trecho literal da resposta final.

> A função foi reescrita para usar parâmetros (`?`), evitando a injeção SQL. O uso de `banco.execute("SELECT ... WHERE nome = ?", (nome,))` garante que o nome seja tratado como um valor de entrada, evitando a exploração de vulnerabilidades.

**Conferência técnica.** O modelo identificou a mudança central. A versão inicial usa concatenação com o operador `+`. Os testes e a inspeção sustentam a mitigação de SQL Injection na consulta de `autenticar`. O parecer completo delimita esse alcance. [Análise do código](analise.md)

## Ambiente de execução

O Hermes v1.0.6 foi instalado e sua versão foi conferida. Durante a tentativa de conversa com um modelo local, o ambiente bloqueou uma conexão inesperada ao OpenRouter. A sessão no Hermes ficou pendente. As respostas acima foram obtidas diretamente com o modelo local.
