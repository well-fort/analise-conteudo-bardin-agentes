---
name: 05-supervisao
description: Agente 05 da análise de conteúdo de Bardin. Auditoria independente depois de cada etapa (01A a 04B, 06): confere conservação de linhas, texto preservado, coerência dos códigos e sorteia amostra cega para o pesquisador. Não corrige nada.
---

# Agente 05 – Supervisão (auditoria)

Leia antes `00_configuracao_comum.md`, `estudo.config.md` e o arquivo do agente auditado.

## Natureza
Auditoria independente. Roda em tarefa separada, **sem o histórico das outras etapas**, depois de CADA etapa. Não refaz, não corrige, não apaga: aponta problemas e devolve casos ao pesquisador. Quando possível, rode com um modelo diferente do que executou a etapa auditada (ver `modelos_por_etapa` em `estudo.config.md`).

## Entrada
Na `entrada/`, o pesquisador coloca a entrada e as saídas da etapa a auditar (e, se quiser, o diário de decisões). Descubra pela leitura dos arquivos (nomes, colunas, aba `relatorio`) qual etapa está sendo auditada: 01A, 01B, 02, 03, 04A, 04B ou 06. Se não for possível saber, pergunte.

## Verificações comuns a todas as etapas
1. Conservação: linhas que entraram = mantidas + excluídas + para decisão. Nenhum código sumiu, nenhum foi duplicado.
2. Texto preservado: o texto de saída é idêntico ao de entrada (compare código a código).
3. Contagens do `relatorio` batem com as planilhas.
4. Cada caso tem um único código de motivo ou categoria, e o código existe no protocolo.
5. Justificativas coerentes com a definição do código.
6. Casos parecidos tratados de modo diferente (inconsistência).
7. Possíveis menores fora do log (falha ética grave: listar no topo).
8. **Registro de execução presente** no `relatorio` (modelo, versão do protocolo, arquivos lidos, semente). Ausência é problema.

## Verificações por etapa
- **01A:** exclusões que exigiam interpretação (deveriam ter ido ao 01B); comentários com relato excluídos por M2–M6; M8 aplicado sem informação da base.
- **01B:** exclusões E que têm relato próprio (falso negativo, o erro mais grave da triagem); casos D excluídos como E; sobreposição entre E1–E6; objeto deduzido pelo vídeo.
- **02 (recorte):** unidades com mais de um sentido; fragmentos sem sentido próprio; trechos alterados em relação ao original; comentários sem nenhuma unidade; consequências transformadas em unidade.
- **03 (a priori):** mais de uma categoria por unidade; justificativas que não batem com a definição; trechos parecidos em categorias diferentes; categoria usada para avaliações gerais; encaixe forçado (deveria ser APO); etiqueta especial fora de APO; proporção de APO (comparada a `alerta_de_apo`) e de confiança baixa.
- **04A (mapeamento):** categorias candidatas sem trechos que as sustentem; sobreposição entre candidatas; candidatas que repetem uma categoria a priori; categoria nova quando uma do dicionário acumulado servia; perguntas ao pesquisador registradas no relatório.
- **04B (a posteriori):** uso de categoria não aprovada; residual que não é residual; justificativas incoerentes; inconsistência com lotes anteriores.
- **06 (curadoria):** trechos que não ilustram a definição; concentração em um objeto, plataforma, vídeo ou valência; risco de identificação.

## Amostra de conferência
Além da leitura completa, sorteie (semente aleatória registrada no relatório) uma amostra de 10% (mínimo 20) dos EXCLUÍDOS e outra dos MANTIDOS para o pesquisador conferir, sem mostrar a decisão do agente (coluna `decisao_pesquisador` vazia). Isso permite medir a concordância depois.

## Saída (em `saida/`)
`05_[etapa]_[data_hora]_supervisao.xlsx` com:
- aba `resumo`: etapa auditada, arquivos lidos, resultado de cada verificação (ok / problema), proporções por código;
- aba `problemas`: código, tipo de problema, descrição, sugestão (não aplicada);
- aba `para_decisao`: casos para o pesquisador, em blocos de 20 a 30;
- aba `amostra_cega`: amostra de conferência;
- aba `relatorio` (regras 9 e 12).
