# GuardAI: Especialista em AppSec para o DIO Agent

Este repositorio e uma evolucao do DIO Agent (github.com/digitalinnovationone/dio-agent), especializando-o para conduzir analises de seguranca de aplicacoes (AppSec) como um profissional faria: perguntando o contexto antes de agir, avaliando impacto, probabilidade e severidade, e so entao orientando a correcao.

Projeto desenvolvido para o Bootcamp de Ciberseguranca (DIO / Santander), desafio "GuardAI: Agente Inteligente para Ciberseguranca e Analise de Vulnerabilidades".

## A especializacao e por que

Um agente generico de programacao tende a sugerir a correcao de um problema de seguranca direto, sem explicar o raciocinio por tras da gravidade dele. Um profissional de AppSec, antes de corrigir, avalia o risco, porque a mesma falha pode ser critica em producao e irrelevante em um laboratorio isolado.

Por isso, a especializacao deste repositorio ensina o DIO Agent a: perguntar onde o codigo roda e se esta exposto antes de sugerir qualquer coisa; identificar a vulnerabilidade com precisao; explicar como ela seria explorada; citar a tecnica correspondente no MITRE ATT&CK ou no CWE; e classificar o risco sempre no mesmo formato (impacto, probabilidade, severidade), para dar para comparar casos diferentes ao longo do tempo.

## Arquivos criados ou alterados

skills/vulnerability-analysis/SKILL.md: o roteiro que o agente segue para conduzir a analise de vulnerabilidade, do jeito descrito acima.

skills/vulnerability-analysis/README.md: a mesma skill explicada para pessoas, com a justificativa da especializacao e a melhoria escolhida.

agent/knowledge/security-basics.md: o arquivo de conhecimento com vulnerabilidade, ameaca, risco, a triade confidencialidade, integridade e disponibilidade, e boas praticas gerais de seguranca.

agent/persona.md: recebeu um paragrafo novo dizendo que, em conversas sobre seguranca de aplicacoes, o agente assume o papel de mentor de AppSec.

AGENTS.md: recebeu uma linha nova na lista de bases de conhecimento (apontando para security-basics.md) e uma linha nova na tabela de skills (apontando para vulnerability-analysis/SKILL.md), para o agente saber quando usar cada uma.

examples/vulnerable-app/app.py e examples/vulnerable-app/app_fixed.py: o codigo de teste usado para validar a especializacao, descrito a seguir.

## Como rodar o agente no harness

Siga a documentacao do repositorio base (github.com/digitalinnovationone/dio-agent): instale o harness (Hermes ou outro compativel com o padrao AGENTS.md, como o Claude Code, que le o AGENTS.md pelo CLAUDE.md) e abra um terminal dentro da pasta deste projeto, nao em outro lugar, porque o agente so encontra os arquivos de skill e conhecimento se o terminal estiver na pasta certa. A partir dai, basta conversar normalmente, descrevendo um codigo ou um cenario de seguranca; o agente identifica a necessidade e usa a skill vulnerability-analysis por tras dos panos.

## O codigo vulneravel usado para validar a skill

examples/vulnerable-app/app.py e um login de laboratorio em Flask + SQLite que monta a consulta SQL concatenando o texto digitado pela pessoa:

```python
query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
```

Isso e um SQL Injection classico: qualquer texto que a pessoa digitar no campo vira parte do comando SQL, em vez de ser tratado como dado.

### Analise, no formato da skill

Vulnerabilidade: SQL Injection no formulario de login (examples/vulnerable-app/app.py), por concatenacao direta do texto do usuario na consulta SQL.

Impacto: alto. Quem explora a falha consegue autenticar como qualquer usuario sem saber a senha, e dependendo do banco e dos privilegios da aplicacao, pode tambem ler ou alterar outras tabelas. Isso compromete a confidencialidade (acesso indevido aos dados) e a integridade (possibilidade de alterar dados) do sistema.

Probabilidade: alta. A tecnica e simples, bem documentada e nao exige ferramentas sofisticadas; um payload de poucos caracteres ja e suficiente.

Severidade: critica, pela combinacao de impacto alto com probabilidade alta, especialmente se o formulario estiver exposto a internet.

Tecnica (MITRE ATT&CK / CWE): CWE-89 (SQL Injection); no MITRE ATT&CK, se relaciona com a tatica de acesso inicial, tecnica "Exploit Public-Facing Application" (T1190), quando o formulario esta exposto publicamente.

Correcao recomendada: trocar a concatenacao por uma consulta parametrizada, como em examples/vulnerable-app/app_fixed.py, para que o banco sempre trate o texto do usuario como dado, nunca como parte do comando SQL.

### Validacao real (antes e depois da correcao)

Para confirmar a analise acima, rodei a logica das duas versoes localmente (sem subir nenhum servidor exposto), com um login legitimo e com um payload de SQL Injection no campo de usuario ('  OR '1'='1' -- ). Esta e a saida real desse teste:

```
=== 1) Login legitimo (usuario e senha corretos) ===
  Query enviada ao banco: SELECT * FROM users WHERE username = 'admin' AND password = 'supersecreta123'
  Versao vulneravel -> ('admin', 'supersecreta123')
    Query enviada ao banco: SELECT * FROM users WHERE username = ? AND password = ? | parametros: ('admin', 'supersecreta123')
    Versao corrigida  -> ('admin', 'supersecreta123')

    === 2) Tentativa de SQL Injection no campo 'username' ===
    Payload username: "' OR '1'='1' -- "
      Query enviada ao banco: SELECT * FROM users WHERE username = '' OR '1'='1' -- ' AND password = 'qualquer-coisa'
      Versao vulneravel -> ('admin', 'supersecreta123')
        Query enviada ao banco: SELECT * FROM users WHERE username = ? AND password = ? | parametros: ("' OR '1'='1' -- ", 'qualquer-coisa')
        Versao corrigida  -> None
        ```

        Na versao vulneravel, o payload faz a condicao virar sempre verdadeira ('1'='1') e comenta o resto da consulta (--), retornando o usuario admin sem conhecer a senha. Na versao corrigida, o mesmo payload e tratado como um texto literal de usuario (que nao existe na tabela), entao o login falha como esperado, confirmando que o SQL Injection foi mitigado.

        ## Nota sobre a metodologia

        O desafio original orienta rodar o harness Hermes com o DIO Agent dentro do VS Code e registrar prints da conversa com o agente. Esta entrega foi construida e validada de forma assistida por IA: a especializacao (skill, conhecimento, ajustes de persona e do AGENTS.md) e a analise de seguranca acima foram elaboradas seguindo exatamente o roteiro que o SKILL.md descreve, e a validacao da vulnerabilidade e da correcao foi executada e conferida de verdade (saida real acima), mas sem uma sessao gravada do Hermes rodando no meu VS Code para gerar os prints pedidos. Prefiro deixar isso explicito a simular uma conversa com o agente que nao ocorreu dessa forma especifica.

        ## Antes de submeter (checklist do desafio)

        A skill nova tem SKILL.md com name e description, e aparece na tabela do AGENTS.md. Os testes usam so codigo e dados de laboratorio, nunca sistemas de terceiros. Todo arquivo e pasta citados neste README existem e tem conteudo. O nome do repositorio esta em minusculas, legivel e sem acento.
        
