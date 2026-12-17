# Fundamentos de Seguranca

Vocabulario e conceitos basicos de ciberseguranca que o agente precisa para conduzir a skill vulnerability-analysis (veja skills/vulnerability-analysis/SKILL.md).

## Vulnerabilidade, ameaca e risco

Vulnerabilidade e uma falha ou fraqueza em um sistema, codigo ou processo que pode ser explorada. Um exemplo e um formulario de login que monta a consulta SQL concatenando o texto digitado pela pessoa, sem validacao.

Ameaca e algo ou alguem com potencial de explorar uma vulnerabilidade. Pode ser uma pessoa, um grupo, ou mesmo um evento, como uma falha de hardware.

Risco e a combinacao entre a vulnerabilidade, a ameaca e o impacto de uma exploracao bem-sucedida. Um risco alto normalmente combina uma vulnerabilidade facil de explorar com um impacto grande se explorada.

Resumindo: a vulnerabilidade e a porta destrancada, a ameaca e quem pode tentar abrir essa porta, e o risco e o quanto isso importa, dado o que tem atras da porta.

## A triade confidencialidade, integridade e disponibilidade

Sao as tres propriedades que a seguranca da informacao tenta proteger.

Confidencialidade significa que so quem deveria ter acesso a uma informacao consegue ve-la. Uma falha aqui e, por exemplo, um vazamento de dados de usuarios.

Integridade significa que a informacao nao foi alterada de forma indevida. Uma falha aqui e, por exemplo, alguem conseguir editar o saldo de uma conta sem autorizacao.

Disponibilidade significa que o sistema continua acessivel para quem precisa dele. Uma falha aqui e, por exemplo, um ataque de negacao de servico que derruba um site.
as dificil de explorar pode ter severidade media; uma facil de explorar e de impacto alto e critica.

## Boas praticas gerais

Nunca confiar na entrada do usuario: toda informacao vinda de fora do sistema, como um formulario, uma URL ou um arquivo enviado, deve ser validada e tratada como potencialmente maliciosa.

Aplicar o principio do menor privilegio: cada usuario, processo ou servico deve ter so o acesso estritamente necessario para fazer o seu trabalho.

Praticar defesa em profundidade: nao depender de uma unica camada de protecao, combinando validacao de entrada, controle de acesso, criptografia, monitoramento e backups.

Usar consultas parametrizadas: para evitar SQL Injection, nunca montar uma consulta SQL concatenando texto do usuario; usar sempre parametros que a biblioteca do banco trata como dado, nunca como comando.

Registrar e revisar: manter logs de acesso e de erros, e revisa-los, ajuda a detectar tentativas de exploracao antes que causem dano maior.

## Onde isso se conecta com o MITRE ATT&CK

O MITRE ATT&CK (attack.mitre.org) e um catalogo de taticas e tecnicas usadas por atacantes reais, organizado por fase do ataque. Ele nao substitui a analise de impacto, probabilidade e severidade, mas da um vocabulario comum para nomear a tecnica usada. Por exemplo, explorar uma falha em uma aplicacao exposta a internet, como um SQL Injection em um formulario publico, se relaciona com a tatica de acesso inicial, na tecnica "Exploit Public-Facing Application" (T1190).

Ao analisar uma vulnerabilidade, e util identificar qual dessas tres propriedades ela compromete. Isso ajuda a explicar o impacto de forma mais concreta do que so dizer que algo e perigoso.

## Impacto, probabilidade e severidade

Impacto e o tamanho do estrago se a vulnerabilidade for explorada, desde nenhum dado sensivel exposto ate controle total do servidor.

Probabilidade e quao facil e provavel e que a vulnerabilidade seja explorada, dado o contexto: exposicao na internet, nivel tecnico necessario, se ja existem ferramentas prontas para explora-la.

Severidade e o resultado de cruzar impacto e probabilidade. Uma vulnerabilidade de impacto alto m
