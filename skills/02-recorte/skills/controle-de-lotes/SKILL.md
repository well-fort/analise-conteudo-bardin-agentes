---
name: controle-de-lotes
description: Mantém o controle de lotes e o diário de decisões da análise de conteúdo de Bardin (qual lote está em qual etapa, quem validou, versão do protocolo, modelo usado, decisões do pesquisador). Use ao iniciar, concluir ou retomar um lote.
---

# Controle de lotes e diário de decisões

Dois arquivos em `_controle/`, de propriedade do **pesquisador**. Os agentes não gravam neles: sugerem a linha no `relatorio` de cada saída e o pesquisador (ou o Claude, a pedido, nesta skill) a registra.

## `controle_de_lotes.csv`
Uma linha por lote e etapa. Colunas (modelo em `templates/controle_de_lotes.csv`):

`lote;etapa;data_execucao;modelo;versao_protocolo;arquivo_entrada;arquivo_saida;n_entrada;n_mantidos;n_excluidos;n_para_decisao;supervisao_ok;validado_por;data_validacao;observacoes`

Regras:
- Status de lote: piloto, em andamento, validado, fechado.
- `supervisao_ok` = sim só depois que o pesquisador resolveu os problemas do agente 05 da etapa.
- Um lote só avança de etapa se a anterior tiver `validado_por` preenchido.
- Conservação: `n_entrada = n_mantidos + n_excluidos + n_para_decisao` (confira ao registrar; se não fechar, não registre e investigue).
- `versao_protocolo` registra a versão em vigor na execução. Lotes processados com versões diferentes precisam ser sinalizados: mudar o livro de códigos depois de codificar exige decidir se os lotes anteriores serão recodificados.

## `diario_de_decisoes.md`
Entradas curtas, em ordem cronológica, no formato:

```
## AAAA-MM-DD – [lote/etapa] – [título curto]
- Caso ou regra: ...
- Decisão: ...
- Motivo (uma ou duas frases): ...
- Efeito: [só este caso | regra nova | nova versão do protocolo X.Y]
```

O diário alimenta os agentes: decisões do pesquisador colocadas na `entrada/` do agente seguinte (ou o arquivo inteiro) são seguidas como orientação (regra 2 da configuração comum). Isso é a **memória do estudo**, também usada na seção de método do artigo.

## O que o Claude faz nesta skill, a pedido
- Ler os `relatorio` das saídas novas e propor a linha para o controle (o pesquisador confirma).
- Resumir o estado: "Lote 2: 03 validado; falta 05 e 04A".
- Listar lotes que usaram versões antigas do protocolo.
- Redigir, a partir do diário, o parágrafo de método sobre ajustes e decisões (sem inventar nada que não esteja registrado).
