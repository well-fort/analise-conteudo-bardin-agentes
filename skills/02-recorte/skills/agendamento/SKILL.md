---
name: agendamento
description: Cria as tarefas agendadas (uma por agente da análise de Bardin) com prompts curtos, ligadas à pasta do estudo. Começa por uma etapa e oferece as demais. Use depois do Lote 0 validado.
---

# Agendamento das tarefas dos agentes

## Princípios
- **Um prompt curto por agente.** Toda a lógica está em `_protocolo/` (fonte única). O prompt só aponta para a pasta e para o arquivo do agente.
- **Sem horário (manuais).** Os agentes rodam por disparo do pesquisador, porque ele valida cada etapa antes da seguinte. Não crie cron, a menos que a pessoa peça.
- **As tarefas precisam do computador do pesquisador e da pasta conectada** (o Google Drive não é montado no ambiente de nuvem). Diga isso à pessoa antes de criar.
- **Comece por uma etapa** (normalmente 01A) e ofereça as outras depois que a primeira rodar bem. Se a pessoa quiser todas, crie as oito.
- Peça o caminho da pasta raiz e confirme-o com `device_list_dir` antes de criar.
- Use o recurso de criar tarefa agendada da sessão (ferramentas `create_trigger`); confirme quais existem com ToolSearch. Não use cron local (CronCreate).
- Ao confirmar, diga se as execuções pedirão aprovação e que o pesquisador pode mudar isso nas configurações da tarefa, se a organização permitir.

## Modelo do prompt (substituir `{{PASTA_CORPUS}}`, `{{AGENTE}}`, `{{PASTA_ETAPA}}`)

```
Você é o Agente {{AGENTE}} da análise de conteúdo de Bardin.
Pasta raiz do estudo: {{PASTA_CORPUS}}
(Para replicar em outro computador, troque só este caminho.)

1. Leia TODOS os arquivos de _protocolo/ (00_configuracao_comum.md, estudo.config.md, livro_de_codigos.md e o arquivo do seu agente).
2. Leia TODOS os arquivos de {{PASTA_ETAPA}}/entrada/, qualquer que seja o nome ou formato.
3. Execute a etapa conforme o protocolo.
4. Grave os resultados SOMENTE em {{PASTA_ETAPA}}/saida/, com data e hora no nome. Nunca altere _protocolo/, entrada/ nem outras pastas. Nunca sobrescreva.
5. Registre no relatório: modelo usado, versão do protocolo, arquivos lidos e semente (se houver).
Na dúvida, não decida: marque o caso para o pesquisador. Ao final, responda com um resumo curto: o que leu, contagens e onde estão os arquivos.
```

Agente 04A: acrescente "Faça as perguntas ao pesquisador antes e depois do mapeamento, como manda o protocolo, e aguarde as respostas."

## Tabela de agentes
| Agente | {{AGENTE}} | {{PASTA_ETAPA}} |
|---|---|---|
| 01A | 01A – Triagem mecânica | 01A_triagem_mecanica |
| 01B | 01B – Triagem de pertinência | 01B_triagem_pertinencia |
| 02 | 02 – Codificador (recorte) | 02_recorte |
| 03 | 03 – Categorização a priori | 03_categorizacao_a_priori |
| 04A | 04A – Mapeamento a posteriori | 04A_mapeamento_a_posteriori |
| 04B | 04B – Categorização a posteriori | 04B_categorizacao_a_posteriori |
| 05 | 05 – Supervisão | 05_supervisao |
| 06 | 06 – Curadoria | 06_curadoria |
| 07 | 07 – Concordância | 07_concordancia |

Observação: o 05 deve rodar em tarefa separada e, quando possível, com modelo diferente do da etapa auditada.

## Depois de criar
Liste as tarefas criadas (nome, pasta, manual). Lembre: o fluxo é o da configuração comum, seção 3, e o pesquisador move os arquivos validados de uma etapa para a `entrada/` da seguinte. Registre a criação no diário de decisões.
