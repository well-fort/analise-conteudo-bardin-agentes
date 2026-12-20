---
name: lote-0-piloto
description: Roda o Lote 0, piloto de cerca de 30 comentários, para testar triagem, recorte, categorização e livro de códigos antes de escalar. Pesquisador e IA codificam, comparam divergências e ajustam as regras. Use antes do primeiro lote real.
---

# Lote 0 – piloto (≈ 30 comentários)

O piloto existe para **descobrir onde as regras falham antes de gastar o corpus inteiro**. Nada do piloto entra nos resultados finais, a menos que o pesquisador decida e registre.

## Preparação
1. Peça à pessoa que coloque em `00_lote0_piloto/entrada/` uma amostra de cerca de 30 comentários do corpus, **sorteada** (registre a semente e o método de sorteio), cobrindo todas as plataformas e objetos. Se for possível, incluir alguns casos difíceis de propósito (curtos, ambíguos, longos, com humor).
2. Confira se há possíveis menores (exclua) e se os textos estão anonimizados.

## Procedimento (cada passo termina com validação humana)
1. **Codificação independente.** O pesquisador recorta e categoriza os 30 comentários **sem ver** a saída da IA (em Atlas.ti ou planilha), na pasta `00_lote0_piloto/entrada/humano/`.
2. **Execução da IA.** Rode 01A → 01B → 02 → 03 sobre a mesma amostra (as saídas ficam em `00_lote0_piloto/saida/`, uma subpasta por etapa, com o registro de execução).
3. **Comparação.** Produza `00_lote0_piloto/saida/lote0_[data_hora]_divergencias.xlsx` com, por comentário: decisão do pesquisador × decisão da IA, em cada etapa (triagem, nº de unidades, trechos, categoria, valência). Aba `resumo`: % de concordância simples por etapa, número de divergências por tipo.
4. **Diagnóstico das divergências** (cocriação). Para cada grupo de divergências pergunte: "A regra estava ambígua, o exemplo faltava, o livro de códigos tem categorias sobrepostas, ou a IA errou?". Classifique em: (a) ajustar a regra; (b) acrescentar exemplo ou regra de fronteira; (c) erro da IA, sem mudança; (d) divergência legítima de interpretação, que o pesquisador decide.
5. **Ajustes registrados.** Cada mudança vai para `_controle/diario_de_decisoes.md` (data, regra, decisão, motivo) e sobe a **versão do protocolo** em `estudo.config.md` (ex.: 0.1 → 0.2). Reescreva os arquivos de `_protocolo/` afetados.
6. **Repetição.** Se a concordância de recorte ou categoria estiver baixa (referência de partida: abaixo de 80% de concordância simples, a calibrar), repita o piloto com **outros 30** comentários. Quando estável, o pesquisador declara o piloto encerrado no diário.
7. **Calibração do alerta de APO** com a proporção observada.
8. Só depois, libere o Lote 1.

## O que o piloto não prova
Trinta comentários não estimam proporções do corpus nem provam confiabilidade: o piloto calibra as regras. A confiabilidade é medida depois, no teste de concordância (skill `teste-de-concordancia`).

## Registro
Anote no controle de lotes (`_controle/controle_de_lotes.csv`) a linha do Lote 0 com status "piloto".
