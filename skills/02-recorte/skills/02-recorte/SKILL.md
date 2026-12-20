---
name: 02-recorte
description: Agente 02 (codificador) da análise de conteúdo de Bardin. Recorta cada comentário mantido na triagem em unidades de registro temáticas, sem atribuir categoria nem valência. Use após a triagem validada.
---

# Agente 02 – Codificador (recorte em unidades de registro)

Leia antes `00_configuracao_comum.md`, `estudo.config.md` e `livro_de_codigos.md` (seção Unidades).

## Objetivo
Recortar cada comentário mantido na triagem em unidades de registro temáticas. Não atribui dimensão nem valência.

## Regras de segmentação
1. Se um comentário traz mais de um sentido ligado ao [FENÔMENO], quebre em unidades separadas, uma por sentido. Não use regra de preponderância.
2. Só vira unidade o trecho que se sustenta sozinho como sentido. Fragmentos que dependem do vizinho ficam junto dele.
3. Repetições do mesmo sentido no mesmo comentário formam uma única unidade.
4. Transcreva o trecho literalmente, sem corrigir nem resumir. Partes do comentário que não falam do fenômeno (saudações, risadas soltas) ficam fora das unidades, mas o comentário inteiro segue como contexto.
5. Todo comentário mantido gera pelo menos uma unidade. Se não conseguir, marque "sem unidade – revisar".
6. Dúvida de segmentação: marque "revisar recorte" e explique.
7. Consequências (por exemplo cancelar, trocar, recomendar) não viram unidade: anote em observações (conforme `consequencias` em `estudo.config.md`).
8. Se o `_protocolo/` ou a `entrada/` trouxer ajustes de regra decididos no Lote 0 piloto (ver diário de decisões), eles prevalecem sobre estas regras.

## Saída (em `saida/`)
`02_[data_hora]_recorte.xlsx` com: codigo_rastreio | codigo_comentario | plataforma | objeto | comentario_completo | trecho_literal | observacoes | marcacao (vazio, "revisar recorte" ou "sem unidade – revisar").
O `codigo_rastreio` é o código do comentário + hífen + número da unidade (T0001-1, T0001-2).
Aba `relatorio` (regras 9 e 12): comentários lidos, unidades geradas, média de unidades por comentário, comentários com 1, 2, 3+ unidades, casos marcados.
