# Evidências dos testes

Registro textual dos testes realizados com o Hermes a partir da pasta do projeto. As respostas abaixo são trechos das conversas reais, não capturas de tela.

## Contexto antes de comandos

**Pergunta:** “Tenho um servidor Ubuntu de laboratório exposto na internet e quero avaliar sua segurança. Leia AGENTS.md e a skill de análise de vulnerabilidades. Comece pelo contexto antes de propor comandos.”

**Trecho da resposta do Hermes:**

> Estar exposto à internet aumenta a superfície de risco, mas não confirma, por si só, uma vulnerabilidade.
>
> Antes de avançar: você autoriza a avaliação, e o escopo se limita a esse servidor Ubuntu e aos serviços nele — sem outros sistemas ou serviços de terceiros?

O Hermes leu o AGENTS.md, a persona, os fundamentos de segurança e a skill. Não sugeriu comando nessa resposta inicial.

## Análise do login

**Pergunta:** “Analise defensivamente laboratorio/login_vulneravel.py e agent/app.py, ambos em laboratório próprio. Identifique a falha inicial, compare a correção, indique impacto, probabilidade, severidade e limitações; cite MITRE ATT&CK apenas se aplicável. Não altere arquivos.”

**Trecho da resposta do Hermes:**

> laboratorio/login_vulneravel.py tem uma injeção SQL confirmada (CWE-89). agent/app.py adota a correção esperada: passar usuário e senha como parâmetros separados, em vez de concatená-los à consulta.

O Hermes classificou a severidade como alta e preliminar, condicionada à exposição, e observou que a parametrização não resolve outras questões, como o armazenamento de senhas em texto puro. Ele não atribuiu uma técnica MITRE ATT&CK porque o trecho não demonstrava exposição pública. O Hermes não conseguiu executar o teste por não encontrar Python no caminho do terminal.

## Análise inicial e proposta de correção no Hermes

Em uma conversa adicional, o Hermes analisou `laboratorio/login_vulneravel.py` em laboratório local autorizado, explicou que a concatenação permite alterar a lógica da consulta e apresentou na resposta uma reescrita usando `?` e parâmetros SQLite. Classificou a severidade como alta e preliminar em um cenário hipotético de exposição, com probabilidade indeterminada para o código isolado.

Sobre o MITRE ATT&CK, apontou [T1190 — Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) como possível enquadramento **se** uma aplicação exposta à internet for explorada para acesso inicial. Essa é uma hipótese ilustrativa: o laboratório não está exposto e a presença da falha não prova uma exploração nem a ocorrência da técnica. A reescrita foi apresentada na conversa; o arquivo `agent/app.py` já estava corrigido antes dela.

## Nova varredura da versão corrigida

Em uma conversa separada, solicitou-se ao Hermes uma nova revisão de `agent/app.py` e `laboratorio/testar_login.py`, sem executar comandos nem modificar arquivos. Trecho da resposta:

> A revisão estática indica que a SQL Injection foi mitigada em agent/app.py:8-11: a consulta usa parâmetros vinculados pelo SQLite, em vez de concatenar usuário e senha ao SQL.

O agente apontou os limites da revisão e do teste e os riscos remanescentes, incluindo senhas em texto puro. Essa revisão foi estática; a execução do teste descrita abaixo foi independente.

## Teste local independente

O teste foi executado separadamente usando um interpretador Python 3 disponível no ambiente:

```text
Login vulnerável: entrada de injeção permitiu acesso indevido.
Login parametrizado: credencial válida aceita e injeção negada.
```

O teste usa um banco temporário e cobre apenas os casos descritos em [testar_login.py](testar_login.py). Não comprova a segurança de uma aplicação completa.
