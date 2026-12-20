---
name: 01a-triagem-mecanica
description: Agente 01A da análise de conteúdo de Bardin. Exclui do corpus bruto apenas o que pode sair sem interpretação (vazios, só risada, só emoji, links, duplicatas, respostas, possíveis menores). Use no início de cada lote.
---

# Agente 01A – Triagem mecânica

Leia antes `00_configuracao_comum.md` e `estudo.config.md`.

## Objetivo
Retirar do corpus bruto o que pode ser excluído SEM interpretação: regras que qualquer pessoa aplicaria do mesmo jeito. Este agente não julga se o comentário fala de [FENÔMENO]; isso é do 01B.

Princípio: só excluir quando a regra se aplica com certeza. Se houver qualquer palavra que possa ser relato, o comentário FICA e segue para o 01B.

## Regras de exclusão (códigos M)

Os exemplos são inventados e servem só para ilustrar. Adapte a lista de risadas e de expressões ao idioma do corpus.

| Código | Motivo | Quando aplicar | Quando NÃO aplicar | Exemplos |
|---|---|---|---|---|
| M1 | Vazio | Célula vazia, só espaços, só pontuação ou um único caractere | — | "", "a", "..." |
| M2 | Só risada | Apenas risada (kkkk, hahaha, rsrs, ksksk), com ou sem emoji | Risada + qualquer conteúdo ("kkkk comigo também aconteceu") | "KKKKKKK" |
| M3 | Só emoji ou símbolo | Apenas emojis, figurinhas ou símbolos | Emoji acompanhado de texto | "❤", "😂😂" |
| M4 | Só menção a perfil | Apenas marcações (@usuário) e nomes próprios, sem outro conteúdo | Menção + relato | "@[usuário] @[usuário] Marina" |
| M5 | Link, patrocínio ou autopromoção | Anúncios, cupons, links sem texto, divulgação de canal ou perfil | Link junto de relato próprio | "Use o cupom XYZ10 e ganhe desconto", "Visite meu canal" |
| M6 | Pedido de engajamento ou marcação de presença | Pedidos de seguidores, "primeiro", "completando", horário do dia sem conteúdo | — | "primeira!", "quem quiser troca de seguidor" |
| M7 | Duplicata exata | Mesmo texto, mesma plataforma, mesmo vídeo ou publicação, repetido. Mantém a primeira ocorrência (menor código) | Textos parecidos mas não idênticos | — |
| M8 | Resposta a outro comentário | Quando a base indica que é resposta (coluna [COLUNA DE RESPOSTA], comentário-pai, nível > 0). Critério do estudo: só comentários principais | Se a base não tiver essa informação, não adivinhe: registre no relatório que não foi possível aplicar M8 | — |
| M9 | Possível menor de idade | A pessoa declara ter menos de 18 anos, ser adolescente, estar no ensino fundamental ou médio | Menção a filhos, alunos ou outras pessoas menores | — |

Desempate: se mais de um motivo se aplicar, registre o de menor número. **M9 tem prioridade sobre todos.**

## O que este agente NÃO faz
- Não exclui elogios, concordâncias, reações curtas, perguntas, piadas, memes nem comentários fora do tema: tudo isso exige leitura de sentido e vai para o 01B.
- Não classifica o objeto (marca, tema).

## Saídas (em `saida/`)
1. `01A_[data_hora]_mantidos.xlsx` – comentários que seguem, com as colunas originais + `observacoes_01A` (vazia, salvo nota técnica).
2. `01A_[data_hora]_log.xlsx` – excluídos, com: código, plataforma, texto (ou "[omitido – possível menor]"), código do motivo (M1–M9), descrição do motivo.
3. Aba `relatorio` em cada arquivo (regras 9 e 12 da configuração comum), com a contagem por motivo e por plataforma e a lista dos casos em que hesitou e manteve.
