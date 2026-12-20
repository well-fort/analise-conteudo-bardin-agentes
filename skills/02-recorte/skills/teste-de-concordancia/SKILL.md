---
name: teste-de-concordancia
description: Mede a confiabilidade da codificação comparando a categorização da IA com a de um codificador humano (alfa de Krippendorff, concordância simples e matriz de confusão) em amostra cega. Use depois de todos os lotes validados e antes da curadoria.
---

# Teste de concordância (alfa de Krippendorff)

Sampaio e Lycarião (2021) pedem teste de confiabilidade entre codificadores. Aqui o segundo codificador é o **pesquisador (ou outro humano), às cegas**, comparado com a categorização da IA (03 e 04B).

## Quando
Depois que todos os lotes estiverem validados e antes da curadoria (06).

## Procedimento
1. **Amostra.** Defina em `estudo.config.md` o tamanho (referência de partida: no mínimo 10% das unidades e 100 unidades, o que for maior; para alfa com categorias raras, mais; revise a ressalva de cada categoria). Sorteie aleatoriamente, com semente registrada, **estratificando por categoria atribuída pela IA** se houver categorias raras, e registre o desenho.
2. **Arquivo para o codificador humano.** Gere `07_concordancia/saida/amostra_para_codificar_[data].xlsx` com: código de rastreio, trecho literal, comentário completo (contexto), objeto, e colunas vazias `categoria_humana`, `valencia_humana`. **Nunca** inclua a categoria da IA, a justificativa nem a confiança. Embaralhe a ordem.
3. **Codificação humana** (Atlas.ti ou planilha), sem consulta à IA. O humano devolve o arquivo em `07_concordancia/entrada/`.
4. **Cálculo.** Rode `scripts/krippendorff_alpha.py` (veja abaixo) sobre o par de colunas. Ele calcula:
   - alfa de Krippendorff nominal, para categoria e para valência;
   - concordância simples (% de acordo);
   - matriz de confusão e as categorias com mais divergência;
   - alfa por categoria (um-contra-todos), para achar o ponto fraco.
5. **Leitura crítica (cocriação).** Reporte o alfa **com a ressalva** de que o limiar de 0,80 (Krippendorff) para conclusões firmes e 0,667 para conclusões provisórias é convenção, não regra mecânica, e que alfa sofre com categorias raras e com distribuição desigual. Pergunte ao pesquisador: onde estão as divergências? São falhas da definição, da fronteira entre categorias ou do recorte? Há padrão por objeto ou plataforma?
6. **Resolução.** O pesquisador decide cada divergência (as decisões vão ao diário). Se o alfa for insuficiente, a correção é **revisar o livro de códigos e recodificar**, não "ajustar até dar".
7. **Relato no artigo:** descreva amostra, método de sorteio, quem codificou às cegas, alfa por dimensão, divergências e decisões, e declare o uso da IA como codificador.

## Script
`scripts/krippendorff_alpha.py` (sem dependências além da biblioteca padrão e, opcionalmente, pandas/openpyxl para ler .xlsx). Uso:

```
python krippendorff_alpha.py arquivo.xlsx --col-ia categoria_ia --col-humano categoria_humana
python krippendorff_alpha.py arquivo.csv --col-ia valencia_ia --col-humano valencia_humana --por-categoria
```

Se o ambiente não tiver o Python, o Claude calcula na própria sessão, mas **deve mostrar a fórmula e os números intermediários** para o pesquisador conferir.

## Saída (em `07_concordancia/saida/`)
`07_[data_hora]_concordancia.xlsx` com abas `resumo` (alfa e % por variável), `matriz_confusao`, `divergencias` (código, trecho, categoria IA, categoria humana, `decisao_pesquisador`) e `relatorio` (regras 9 e 12, incluindo semente e desenho amostral).

## Limites a declarar
O modelo que codifica e o que audita pertencem à mesma família; por isso a **amostra cega humana** é o controle de independência. A concordância IA-humano não prova "validade" (que a categoria capture o fenômeno), só consistência.
