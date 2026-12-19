# 🛡️ DIO Agent — Especialização em Cibersegurança (Análise Defensiva)

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) transformando-o em um **mentor de cibersegurança** capaz de conduzir análises de vulnerabilidades de forma estruturada, didática e defensiva — sem entregar respostas prontas.

---

## 🎯 Especialização do Agente e Motivação

No repositório base, o **DIO Agent** atua como um mentor educacional para estudantes da [DIO](https://dio.me). Neste projeto, ele foi especializado para atuar também como **mentor de Segurança da Informação (AppSec / Análise Defensiva)**.

**Por quê?**
Modelos genéricos costumam responder dúvidas de segurança despejando comandos ou correções prontas sem entender o ambiente. Um profissional de segurança, ao contrário, **investiga o contexto primeiro**, avalia **impacto, probabilidade e severidade**, explica o risco envolvido e orienta medidas defensivas adequadas ao nível do estudante e ao ambiente (laboratório vs. produção).

Todo o aprendizado do agente foi feito **apenas com arquivos Markdown** (sem treinamento de modelo), seguindo a arquitetura de skills, base de conhecimento e persona do DIO Agent.

---

## 📂 Arquivos Criados e Alterados

| Arquivo | Tipo | Descrição |
|---------|------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro passo a passo da skill `vulnerability-analysis` (com `name` e `description`), definindo coleta de contexto, explicação conceitual, análise de risco, investigação, recomendações defensivas e regras. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Documentação humana explicando o objetivo e o fluxo da skill de análise de vulnerabilidades. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento com fundamentos de Segurança da Informação: vulnerabilidade, ameaça, risco, tríade CID (Confidencialidade, Integridade e Disponibilidade) e boas práticas. |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionada a seção **Especialização em Segurança**, orientando postura de mentor, perguntas antes de responder e foco em boas práticas defensivas. |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registrada a base `agent/knowledge/security-basics.md`, a nova linha na tabela de **Skills** (`skills/vulnerability-analysis/SKILL.md`) e a seção **Security Skills**. |
| [`agent/app.py`](agent/app.py) | Criado | Exemplo prático em Python (autenticação SQLite) evoluído de consulta vulnerável a SQL Injection para versão corrigida com **consultas parametrizadas**, hash **PBKDF2-HMAC-SHA256** com salt e comparação em tempo constante. |
| [`docs/images/`](docs/images/) | Criado | Capturas de tela comprovando os testes reais do agente no Hermes. |

---

## 🚀 Melhoria Escolhida

Como evolução além do roteiro básico, foram implementadas:

1. **Formato padronizado de análise de risco:** a skill `vulnerability-analysis` estrutura a avaliação sempre com **Resumo**, **Conceito**, **Impacto**, **Probabilidade**, **Severidade** (Baixa, Média, Alta, Crítica), **Investigação**, **Correção** e **Aprendizado**, facilitando comparar cenários diferentes.
2. **Postura socrática e defensiva:** o agente evita presumir vulnerabilidades ou despejar comandos antes de mapear o cenário (ambiente de laboratório, serviços expostos, tipo de acesso e necessidade de backup/snapshot).
3. **Validação prática em código (`agent/app.py`):** aplicação do fluxo de análise e correção de SQL Injection utilizando queries parametrizadas e boas práticas de armazenamento de credenciais.

---

## 🖥️ Como Rodar no Harness (Hermes)

> ⚠️ **Importante:** abra o terminal **dentro da pasta raiz do projeto** (onde está o arquivo `AGENTS.md`). Se o Hermes for iniciado em outro diretório, ele não carregará as instruções e skills deste repositório.

### 1. Instale um harness compatível

Siga a documentação oficial do harness de sua preferência (nos testes deste projeto foi utilizado o **Hermes** no terminal do VS Code):

| Harness | Documentação oficial |
|---------|----------------------|
| Hermes (utilizado nos testes) | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### 2. Clone este repositório e entre na pasta

```bash
git clone https://github.com/GabrielNunes688/dio-agent-seguranca.git
cd dio-agent-seguranca
```

### 3. Inicie o Hermes na pasta do projeto

```bash
hermes
```

### 4. Experimente conversar com o agente

Exemplo de prompt para testar a skill `vulnerability-analysis`:

```text
Quero analisar uma vulnerabilidade.
Tenho um servidor Ubuntu de laboratório exposto na internet para hospedar um site de testes e acesso via SSH.
Não sei por onde começar. Me guie como mentor antes de sugerir comandos.
```

---

## 📸 Evidências dos Testes (Hermes no VS Code)

### 1. Inicialização do Hermes e cenário do servidor Ubuntu

![Início do Hermes no terminal do VS Code](docs/images/print-01-inicio-hermes.png)

### 2. Resposta inicial e perguntas de contexto

![Resposta inicial sobre o servidor Ubuntu](docs/images/print-02-resposta-inicial.jpg)

![Diagnóstico inicial do agente como mentor](docs/images/print-05-mentor-diagnostico.jpg)


### 3. Condução como mentor (o que já sabemos, o que descobrir e verificações defensivas)

![Perguntas de contexto feitas pelo agente](docs/images/print-03-perguntas-contexto.png)

![Três primeiras verificações defensivas e próximos passos](docs/images/print-06-mentor-verificacoes.jpg)

![Prompt solicitando condução como mentor](docs/images/print-04-prompt-mentor.jpg)

---

## 🗂️ Estrutura do Repositório

```text
dio-agent-seguranca/
├── README.md                              Este guia e documentação do desafio
├── AGENTS.md                              Definição central do agente (lida pelo harness)
├── CLAUDE.md                              Atalho para o Claude Code
├── agent/
│   ├── app.py                             Exemplo de autenticação segura (SQLite + PBKDF2 + query parametrizada)
│   ├── persona.md                         Personalidade, tom e especialização em segurança
│   └── knowledge/
│       ├── dio-platform.md                Contexto sobre a plataforma DIO
│       ├── learning-experiences.md        Experiências educacionais da DIO
│       └── security-basics.md             Fundamentos de segurança, tríade CID e boas práticas
├── skills/
│   ├── README.md                          Guia de criação de skills
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                       Skill de análise defensiva de vulnerabilidades
│   │   └── README.md                      Resumo e fluxo da skill
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── web-search/SKILL.md
│   ├── portfolio-review/SKILL.md
│   └── ai-builder-path/SKILL.md
└── docs/
    ├── glossary.md                        Glossário de termos
    ├── youcom-mcp.md                      Como conectar a busca do You.com
    └── images/                            Prints de evidência dos testes no Hermes
```

---

## 📚 Créditos

Projeto desenvolvido como parte do desafio da **DIO** sobre especialização de agentes de IA com arquivos, a partir do repositório base [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).
