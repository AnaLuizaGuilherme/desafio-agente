# BellaSec · Mentora de segurança de aplicações

**BellaSec** é a agente de cibersegurança de **Ana Luiza Guilherme**. A mentora ajuda quem está começando em AppSec a responder três perguntas antes de corrigir código ou mudar uma configuração. Qual ativo está exposto? Que evidência sustenta o achado? Como verificar se a mudança resolveu o problema?

A melhoria escolhida é uma **matriz de impacto e probabilidade**. Ela produz uma severidade contextual e mantém o parecer comparável entre casos. Se faltarem dados, a agente registra a dúvida e faz uma pergunta. Toda a especialização está em Markdown.

## Rode no Hermes pelo VS Code

1. Instale o Hermes para o seu sistema e configure o provedor de modelo com `hermes setup`. No Windows, o terminal WSL também permite seguir o fluxo Linux. [Instalação oficial](https://hermes-agent.nousresearch.com/docs/getting-started/installation/)
2. No terminal integrado do VS Code, execute os comandos abaixo. Se baixou o ZIP, extraia e abra a pasta que contém o arquivo `AGENTS.md`.
3. Inicie a conversa com “Tenho uma VM Ubuntu de laboratório exposta na internet. O que devo revisar primeiro?”. Observe que informação a mentora pede antes de indicar qualquer comando.

```bash
git clone https://github.com/AnaLuizaGuilherme/desafio-agente.git
cd desafio-agente
hermes
```

## Laboratório de login

O [app.py](app.py) cria uma conta fictícia em SQLite na memória do processo. Cada execução começa com um banco vazio. Com Python 3 e SQLite disponíveis, use um segundo terminal na raiz do projeto.

```bash
python app.py
python -m unittest -v test_app
```

Na [versão inicial](evidencias/app-antes.py.txt), o sobrenome D'Ávila gerava erro de sintaxe no login. A versão corrigida envia o sobrenome como parâmetro e aceita a conta com a senha correta. Para repetir a revisão no Hermes, peça que examine `autenticar` nas duas versões, avalie o risco para o banco local e explique o que mudaria se a mesma consulta fosse usada em uma aplicação pública.

| O que conferir | Onde encontrar |
| --- | --- |
| Perguntas sobre a VM e revisão do login com modelo offline, com limites observados | [Registro da conversa](evidencias/conversa.md) |
| Diagnóstico, classe CWE-89, relação condicional com ATT&CK T1190 e risco residual | [Análise do login](evidencias/analise.md) |
| Resultado observado com o mesmo sobrenome nas duas versões | [Antes e depois](evidencias/comparacao.txt) |
| Quatro testes de regressão e saída da execução | [Testes](test_app.py) · [Resultado](evidencias/testes.txt) |
| Roteiro da mentora e exemplo de conversa para o estudante | [SKILL.md](skills/vulnerability-analysis/SKILL.md) · [Guia da skill](skills/vulnerability-analysis/README.md) |
| Conceitos de segurança, tríade e matriz qualitativa | [Base de conhecimento](agent/knowledge/security-basics.md) |
| Tom de mentoria e regra que ativa a skill | [Persona](agent/persona.md) · [AGENTS.md](AGENTS.md) |

[Registro visual dos testes, capturado antes da adoção do nome BellaSec](evidencias/validacao-login.png)

---

## Guia da BellaSec

> Mentoria em segurança de aplicações por Ana Luiza Guilherme.

A **BellaSec** é uma agente de IA que acompanha você na sua jornada de estudos. Ela conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, sua mentora está pronta para conversar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde a agente roda. A agente é a mentora, e o harness é a sala onde vocês se encontram. A mesma mentora atende em salas diferentes, por isso a BellaSec funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade da agente, descrita em um guia passo a passo. Você não precisa chamar a skill: a agente percebe o que você precisa e usa a certa sozinha.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe a BellaSec e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/AnaLuizaGuilherme/desafio-agente.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `desafio-agente`; pelo .zip, `desafio-agente-main`). O harness lê esse arquivo sozinho, e a agente já sabe quem é: BellaSec, sua mentora de cibersegurança.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor a agente ajuda.

---

## 🧩 As skills da agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Conduz uma revisão defensiva e valida a correção | "O que preciso saber para avaliar a exposição desta VM?" |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: a agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha a BellaSec atualizada

A BellaSec evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para a própria agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
desafio-agente/
├── README.md                Este guia
├── AGENTS.md                Definição da agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom da agente
│   └── knowledge/           O que a agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

Ana Luiza Guilherme desenvolveu a BellaSec para o desafio de cibersegurança da DIO, a partir da estrutura do [DIO Agent](https://github.com/digitalinnovationone/dio-agent).
