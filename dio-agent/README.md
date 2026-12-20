# DIO Agent — Especialização AppSec

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me), agora especializado em Segurança de Aplicações (AppSec).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar sua carreira.

Neste projeto, o agente foi personalizado para atuar também na área de **Application Security (AppSec)**, auxiliando na identificação de vulnerabilidades, avaliação de riscos e orientação de medidas corretivas.

---

## Objetivo do projeto

Desenvolver uma especialização do DIO Agent voltada à segurança de aplicações, permitindo que ele:

- Identifique possíveis vulnerabilidades em códigos e aplicações.
- Explique os riscos e impactos de falhas de segurança.
- Avalie vulnerabilidades considerando impacto e probabilidade.
- Recomende medidas de correção.
- Oriente análises de segurança de forma didática e defensiva.
- Utilize referências como OWASP, CWE e MITRE ATT&CK quando aplicáveis.

## Personalizações realizadas

Para desenvolver a especialização AppSec, foram realizadas as seguintes alterações:

- **Persona:** adaptação da personalidade do agente para incorporar conhecimentos de segurança de aplicações.
- **Base de conhecimento:** inclusão de conceitos fundamentais de segurança, como a tríade CID, avaliação de riscos e boas práticas.
- **Nova skill:** criação da skill `vulnerability-analysis`, responsável por orientar análises de vulnerabilidades.
- **AGENTS.md:** atualização da tabela de skills para permitir o reconhecimento da nova habilidade.

## Skill desenvolvida

### Análise de vulnerabilidades — vulnerability-analysis

A skill orienta o agente na análise de segurança de aplicações, códigos, servidores e configurações de infraestrutura.

Seu processo contempla:

1. Compreensão do ambiente e do objetivo da análise.
2. Verificação de autorização e escopo.
3. Identificação de possíveis vulnerabilidades.
4. Avaliação de impacto, probabilidade e severidade.
5. Consulta a referências de segurança.
6. Recomendações de correção e validação.

A análise prioriza ambientes próprios ou autorizados e abordagens não destrutivas.

## Implementação prática: SQL Injection

Foi desenvolvido um laboratório em Python para demonstrar uma vulnerabilidade de SQL Injection e sua correção.

O projeto contém duas versões:

- `app_vulneravel.py`: demonstra uma implementação vulnerável, com consultas SQL construídas por interpolação direta de dados fornecidos pelo usuário.
- `app.py`: apresenta a implementação corrigida, utilizando consultas parametrizadas.

Também foram implementadas melhorias no armazenamento e na verificação de senhas, utilizando hash PBKDF2-HMAC-SHA256 e salt aleatório.

**Resultado:** a análise estática identificou a mitigação da falha de SQL Injection na versão corrigida e melhorias no tratamento de credenciais.

## Testes realizados

Foram realizados testes conversacionais para verificar o comportamento do agente:

**1. Análise de código**

- Comparação entre a versão vulnerável e a corrigida.
- Identificação da falha de SQL Injection.
- Avaliação de riscos residuais e recomendações.

**2. Reconhecimento da skill**

- Verificação da leitura do `AGENTS.md`.
- Reconhecimento e consulta ao `SKILL.md`.
- Consulta à base de conhecimento `security-basics.md`.

**3. Análise de servidor Ubuntu**

- Avaliação inicial dos riscos de um servidor exposto à internet.
- Identificação de possíveis riscos relacionados a SSH, firewall, portas e aplicação web.
- Solicitação de informações adicionais antes de recomendar comandos ou alterações.

Os testes do cenário Ubuntu foram realizados por meio de uma simulação conversacional, sem acesso a um servidor real.

## Estrutura do projeto

```text
dio-agent/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── .gitignore
│
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
│
├── skills/
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   └── vulnerability-analysis/
│       ├── README.md
│       └── SKILL.md
│
├── docs/
│   ├── glossary.md
│   └── youcom-mcp.md
│
├── app.py
└── app_vulneravel.py
```

Os bancos de dados locais são mantidos fora do versionamento por meio do `.gitignore`.

## Como utilizar

O projeto utiliza o harness Hermes para executar o agente.

1. Instale e configure o Hermes conforme sua documentação oficial.
2. Abra a pasta do projeto no ambiente utilizado pelo harness.
3. Inicie o agente.
4. Envie solicitações relacionadas à análise de segurança de aplicações, códigos ou infraestrutura.

O agente utiliza as instruções do projeto e a skill de análise de vulnerabilidades quando apropriado.

## Tecnologias e conceitos utilizados

- Python
- SQLite
- SQL Injection
- Consultas parametrizadas
- PBKDF2-HMAC-SHA256
- Engenharia de contexto para agentes de IA
- Skills e base de conhecimento
- OWASP
- CWE
- MITRE ATT&CK
- AppSec

## Sobre o projeto

Este projeto foi desenvolvido como uma especialização do DIO Agent, com o objetivo de explorar a utilização de agentes de Inteligência Artificial na área de Segurança de Aplicações.

A proposta é demonstrar como a personalização de agentes, por meio de instruções, skills e bases de conhecimento, pode direcionar seu comportamento para tarefas específicas de segurança.

---