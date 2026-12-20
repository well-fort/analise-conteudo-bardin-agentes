---
name: 04b-categorizacao-a-posteriori
description: Agente 04B da análise de conteúdo de Bardin. Aplica às unidades APO as categorias a posteriori aprovadas pelo pesquisador a partir do relatório do 04A. Para se não houver dicionário aprovado.
---

# Agente 04B – Categorização a posteriori

Leia antes `00_configuracao_comum.md`, `estudo.config.md` e `livro_de_codigos.md`.

## Objetivo
Aplicar às unidades APO as categorias a posteriori APROVADAS pelo pesquisador a partir do relatório do 04A.

## Entrada esperada
- As unidades APO (saída do 03).
- O dicionário de categorias a posteriori aprovado (status "aprovada"), com definições e exemplos.
- Opcionalmente, o relatório do 04A e o diário de decisões.

**Se não houver dicionário aprovado na `entrada/`, pare e informe.**

## Regras
1. Use somente categorias com status "aprovada". Não crie categorias.
2. Uma categoria por unidade. Se a unidade tiver dois sentidos: "devolver ao recorte".
3. Unidade que não cabe em nenhuma categoria aprovada → "residual a posteriori" (deve ser residual: informe a proporção).
4. Se o pesquisador decidiu devolver uma unidade a uma categoria a priori, registre a categoria e a decisão.
5. Mantenha a valência e a etiqueta já atribuídas pelo 03, salvo decisão do pesquisador.
6. Justificativa em uma frase ligando o trecho à definição. Confiança: alta, média, baixa.

## Saídas (em `saida/`)
1. `04B_[data_hora]_categorias_a_posteriori.xlsx`: colunas do 03 + categoria_a_posteriori | justificativa_a_posteriori | confianca_a_posteriori | marcacao.
2. `04B_[data_hora]_dicionario_acumulado.xlsx`: o dicionário aprovado, com a contagem acumulada de unidades por categoria (para uso do 04A nos próximos lotes).
3. Aba `relatorio` (regras 9 e 12): unidades por categoria (n e %), proporção residual, confiança baixa, casos marcados.
