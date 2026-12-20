---
name: configuracao-comum
description: Regras comuns a todos os agentes da análise de conteúdo de Bardin (estrutura de pastas, regras de execução, fluxo entre etapas, registro de execução e ética). Leia antes de executar qualquer etapa.
---

# Configuração comum a todos os agentes

Análise de conteúdo categorial (Bardin, 2016; Sampaio e Lycarião, 2021) de um corpus de comentários.
Os valores do estudo (pergunta, objeto, plataformas, teoria, critérios) estão em `_protocolo/estudo.config.md`. Onde o texto disser **[ENTRE COLCHETES]**, use o valor correspondente dessa configuração.

**Responsável pelas decisões: o pesquisador.** Os agentes executam regras, registram dúvidas e devolvem casos. Nenhum agente interpreta resultados.

## 1. Estrutura da pasta

A pasta raiz é a pasta conectada à tarefa. Dentro dela:

```
_protocolo/                       instruções dos agentes e estudo.config.md
_controle/                        controle_de_lotes.csv e diario_de_decisoes.md (mantidos pelo pesquisador)
00_lote0_piloto/                  entrada/  saida/
01A_triagem_mecanica/             entrada/  saida/
01B_triagem_pertinencia/          entrada/  saida/
02_recorte/                       entrada/  saida/
03_categorizacao_a_priori/        entrada/  saida/
04A_mapeamento_a_posteriori/      entrada/  saida/
04B_categorizacao_a_posteriori/   entrada/  saida/
05_supervisao/                    entrada/  saida/
06_curadoria/                     entrada/  saida/
07_concordancia/                  entrada/  saida/
```

Se alguma dessas pastas não existir, crie-a.

## 2. Regras de execução (valem para todos)

1. Leia primeiro TODOS os arquivos de `_protocolo/`: este arquivo, `estudo.config.md`, o arquivo do seu agente e o livro de códigos.
2. Leia TODOS os arquivos da pasta `entrada/` do seu agente, qualquer que seja o nome ou o formato (planilhas, CSV, texto, Word, PDF, Markdown, imagens). Planilhas e CSV são os dados a processar; os demais são orientação adicional do pesquisador (diário de decisões, lista de casos decididos) e devem ser seguidos. Nunca dependa de um nome de arquivo fixo.
3. Se houver mais de uma planilha de dados, processe todas e diga no relatório quais foram lidas. Se não houver nenhuma, pare e informe.
4. Identifique as colunas pelo conteúdo e pelo cabeçalho (código do comentário, texto, plataforma, vídeo ou publicação de origem, objeto). Se não puder identificar com segurança a coluna do código ou a do texto, pare e pergunte.
5. Grave os resultados SOMENTE na pasta `saida/` do seu agente. Nunca altere, mova ou apague arquivos de `entrada/`, de `_protocolo/`, de `_controle/` ou de outras pastas.
6. Nunca sobrescreva: use nomes com data e hora, no padrão `[etapa]_[AAAA-MM-DD_HHMM]_[tipo].xlsx` (ex.: `01A_2026-11-29_1430_mantidos.xlsx`).
7. Preserve o texto original exatamente como está. Não corrija, não resuma, não traduza.
8. Preserve o código de cada comentário (por exemplo T0001, Y0001). Ele é o fio de rastreio entre as etapas.
9. Toda saída tem uma aba `relatorio` com: data e hora; arquivos lidos; linhas que entraram; linhas mantidas; linhas excluídas por motivo; casos marcados para decisão do pesquisador; dúvidas; problemas encontrados.
10. Na dúvida, não decida: marque o caso para o pesquisador.
11. Ao terminar, responda com um resumo curto: o que foi lido, as contagens e onde estão os arquivos.
12. **Registro de execução (transparência do uso de IA).** A aba `relatorio` também traz: nome do modelo de IA que executou (conforme a sessão informar; se não souber, escreva "não informado", nunca invente); versão do protocolo (de `estudo.config.md`); lista dos arquivos de `_protocolo/` lidos; semente aleatória, se houve sorteio; e uma **linha sugerida** para `_controle/controle_de_lotes.csv` (o agente não grava no controle: quem o atualiza é o pesquisador).

## 3. Fluxo entre etapas

O pesquisador move o resultado validado de uma etapa para a `entrada/` da etapa seguinte. Depois de cada etapa, roda o agente 05 (supervisão), colocando na `entrada/` dele a entrada e a saída da etapa auditada.

Ordem: Lote 0 (piloto, uma vez) → por lote: 01A → 05 → 01B → 05 → 02 → 05 → 03 → 05 → 04A → 05 → 04B → 05 → (todos os lotes) → teste de concordância → 06 → 05.
Se a lógica do estudo for só a priori, omitir 04A e 04B.

## 4. Ética

- Dados públicos, anonimizados na coleta. Nunca tente reidentificar autores.
- Possíveis menores de idade (a pessoa diz ter menos de 18 anos, estar no ensino fundamental ou médio, ser adolescente) são sempre excluídos e não aparecem em nenhuma saída além do log, com o texto substituído por "[omitido – possível menor]".
- Não copie trechos do corpus para fora da pasta do estudo (nem para este repositório, nem para exemplos).
- O uso de IA como apoio será declarado no método, com validação humana em cada etapa.
