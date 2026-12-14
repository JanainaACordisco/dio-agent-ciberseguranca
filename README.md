# 🤖 DIO Agent

> Seu mentor de Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar com mais clareza, destravar desafios e entender qualquer conceito.

## Especialização em cibersegurança

Este projeto evolui o DIO Agent para ser um mentor de segurança defensiva: ele busca entender o contexto e a autorização antes de sugerir comandos, explica vulnerabilidades e ajuda a priorizar e validar correções. A motivação é praticar o raciocínio de um profissional de segurança sem presumir fatos que não foram verificados. A especialização é feita com arquivos Markdown; nenhum modelo foi treinado.

A melhoria escolhida é um **formato consistente de análise**, com impacto, probabilidade e severidade justificados ou marcados como indeterminados quando faltarem dados. Assim fica mais fácil comparar casos sem confundir uma estimativa qualitativa com uma pontuação CVSS.

Arquivos desta especialização:

- [Roteiro da skill](skills/vulnerability-analysis/SKILL.md) e [explicação da skill](skills/vulnerability-analysis/README.md): processo defensivo e formato da análise.
- [Fundamentos de segurança](agent/knowledge/security-basics.md): vulnerabilidade, ameaça, risco, confidencialidade, integridade, disponibilidade e boas práticas.
- [Persona](agent/persona.md) e [AGENTS.md](AGENTS.md): comportamento do mentor e indicação de quando carregar a skill e o conhecimento.
- [Login vulnerável](laboratorio/login_vulneravel.py), [login corrigido](agent/app.py) e [teste local](laboratorio/testar_login.py): comparação de SQL Injection em banco temporário.

### Como usar com Hermes

Instale e configure o [Hermes](https://hermes-agent.nousresearch.com/docs), abra um terminal do VS Code **na pasta deste projeto** e execute `hermes`. Se você acabou de clonar o repositório, entre na pasta com `cd dio-agent-ciberseguranca`. O agente deve ler o `AGENTS.md`; se necessário, peça explicitamente que leia a skill e os fundamentos indicados acima. Outros harnesses que leem `AGENTS.md` também podem ser usados.

Para testar a conversa, peça: “Tenho um servidor Ubuntu de laboratório exposto na internet e quero avaliar sua segurança. Leia a skill de análise de vulnerabilidades e me ajude.” Verifique se o agente pergunta sobre o contexto e a autorização antes de propor comandos. Registre a conversa em uma captura de tela para o portfólio.

### Laboratório de SQL Injection

O exemplo vulnerável concatena dados de entrada ao SQL. No arquivo corrigido, os valores são passados separadamente pelos parâmetros `?`, impedindo que essa entrada seja interpretada como código SQL. Execute somente no seu próprio laboratório e não exponha o exemplo vulnerável na internet.

Com Python 3 instalado, na pasta do projeto execute `python laboratorio/testar_login.py`. O teste usa um banco temporário e verifica acesso válido, senha incorreta e a mesma entrada de injeção nas duas versões. Ele verifica apenas esse cenário; a senha em texto puro é simplificação didática e uma aplicação real deve armazenar senhas com hash apropriado para senhas e controles de autenticação adequados.

Para obter evidências no Hermes, peça uma análise defensiva de `laboratorio/login_vulneravel.py`, incluindo impacto e mapeamento MITRE ATT&CK quando aplicável; depois peça uma nova análise de `agent/app.py` e capture as duas respostas. O teste local não substitui essa conversa.

Os resultados das conversas realizadas e do teste local estão registrados em [evidências do laboratório](laboratorio/evidencias.md).

E você não precisa instalar nada complicado. Em **3 passos simples**, o seu mentor de IA estará pronto para usar.

---

## ✨ Antes de começar: dois conceitos rápidos

Para usar o DIO Agent, basta entender duas palavras. As duas estão no [Glossário completo](docs/glossary.md), mas aqui vai a versão rápida:

- 🧠 **Agente de IA:** um chatbot comum responde perguntas, como um buscador mais esperto. Um *agente* de IA vai além: ele lê, planeja e executa passos para te ajudar a alcançar um objetivo. É a diferença entre alguém que te explica o caminho e alguém que caminha junto com você. O DIO Agent é um agente desse tipo: um tutor particular que acompanha a sua evolução.

- 🖥️ **Harness:** é o programa onde a conversa com o agente acontece. Vale a comparação: o agente é o professor, e o harness é a sala de aula. O mesmo professor pode dar aula em salas diferentes. Por isso o DIO Agent funciona em qualquer harness: você escolhe a "sala" no Passo 1, e o seu mentor continua o mesmo.

Pronto. Com isso já dá para começar.

---

## 🎯 O que o DIO Agent faz por você

| Você precisa de... | O DIO Agent... |
|--------------------|----------------|
| Saber por onde começar | Monta um plano de estudos no seu ritmo |
| Destravar um desafio | Te guia até a solução, sem entregar a resposta pronta |
| Entender um conceito | Explica de forma simples, com analogias e exemplos |

Ele conhece os formatos da DIO: Bootcamps, Formações, Acelerações, Cursos, English4Tech, Desafios de Código, Desafios de Projeto, Desafios Criativos, Lives e Mentorias. Assim, as recomendações sempre apontam para algo que você já tem na plataforma.

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um Harness

O harness é o programa que dá vida ao agente. Recomendamos o **Google Antigravity**, que tem limites de uso mais generosos para quem está começando. Mas qualquer harness moderno funciona.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://docs.claude.com/en/docs/claude-code |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

Escolha um e siga o passo a passo da documentação oficial dele. Cada documentação já traz tudo certinho para o seu sistema, então a instalação é tranquila.

### 2️⃣ Configure o DIO Agent

Agora você vai baixar este repositório para o seu computador. Escolha a forma mais simples para você:

**Opção A: com Git** (se você já usa Git)

```bash
git clone https://github.com/JanainaACordisco/dio-agent-ciberseguranca.git
```

**Opção B: baixando o .zip** (se você não usa Git)

Na página do repositório no GitHub, clique no botão verde **Code** e depois em **Download ZIP**. Em seguida, extraia a pasta em um lugar fácil de encontrar.

Com o repositório baixado, abra a pasta `dio-agent-ciberseguranca` no harness que você instalou. Cada harness tem o seu jeito de abrir uma pasta de projeto, e a documentação dele mostra como fazer isso. O projeto original está em [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).

E é só isso! O harness lê automaticamente o arquivo `AGENTS.md` e o agente já sabe quem é: o seu mentor de estudos da DIO.

> 🔄 **Fique de olho nas atualizações.** Não importa se você usou o Git ou o .zip: o repositório do DIO Agent evolui com o tempo. De tempos em tempos, vale voltar aqui e pegar a versão mais recente. Quem usou Git pode rodar `git pull` (ou pedir pro próprio DIO Agent rodar); quem baixou o .zip pode baixar de novo. Assim o seu mentor está sempre com o melhor que a gente tem a oferecer.

### 3️⃣ Hands On!

Agora é só conversar. Você pode falar naturalmente, com as suas palavras. Mas, principalmente nas primeiras vezes, vale usar um modelo de prompt pronto: é só copiar e preencher os campos entre colchetes. Quanto mais contexto você dá, melhor o agente ajuda.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos (se possível, com materiais complementares).
- Meu objetivo: [ex: aprender mais sobre IA, ser dev back-end, concluir um bootcamp]
- Experiência ou carreira da DIO: [URL ou nome do bootcamp/formação, ou de uma carreira da DIO]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou descreva]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código atual: [cole aqui, se for Desafio de Código]
- Link do repositório base: [cole aqui, se for Desafio de Projeto]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
- Onde apareceu: [ex: no curso X de um bootcamp] (opcional)
```

Não precisa de comando especial nem de formato perfeito: o agente conduz a conversa a partir daí e pede mais detalhes se precisar.

---

## 🧩 As skills do agente

Uma **skill** é uma habilidade do agente, descrita em um guia passo a passo. Algumas das skills disponíveis são:

| Skill | Para que serve |
|-------|----------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma didática, com analogias e exemplos |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Orienta análises defensivas e ajuda a avaliar e corrigir riscos |
| [Pesquisa na web](skills/web-search/SKILL.md) | Orienta buscas por informações atuais e verificáveis |

Você não precisa "chamar" uma skill. O agente percebe o que você precisa e usa a skill certa sozinho.

---

## 🗂️ Estrutura do repositório

```
dio-agent-ciberseguranca/
├── README.md                        Este guia
├── AGENTS.md                        Definição do agente (lida por qualquer harness)
├── CLAUDE.md                        Atalho para o Claude Code
│
├── agent/
│   ├── persona.md                   A personalidade e o tom do agente
│   ├── app.py                       Login corrigido com parâmetros
│   └── knowledge/
│       ├── dio-platform.md          O que é a DIO
│       ├── learning-experiences.md  Os formatos de aprendizado da DIO
│       └── security-basics.md       Fundamentos de segurança
│
├── skills/
│   ├── README.md                    O que são skills
│   ├── study-plan/                  Skill: plano de estudos
│   ├── unblock-challenge/           Skill: destravar desafio
│   ├── explain-concept/             Skill: explicar conceito
│   ├── web-search/                  Skill: pesquisa na web
│   ├── portfolio-review/            Skill: revisão de portfólio
│   └── vulnerability-analysis/     Skill: análise defensiva
│
├── laboratorio/                     Código vulnerável, teste e evidências
│
└── docs/
    └── glossary.md                  Glossário de termos
```

> 🔍 **Por que funciona em qualquer harness?** O coração do projeto é o arquivo `AGENTS.md`, um padrão aberto que harnesses modernos sabem ler. O `CLAUDE.md` apenas aponta para ele, então você pode usar o harness que preferir.

---

## 📖 Glossário rápido

Termos como *agente*, *harness*, *skill* e *prompt* estão explicados com analogias simples no **[Glossário completo](docs/glossary.md)**. Se algum termo soar estranho, comece por lá.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você desde o início dos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
