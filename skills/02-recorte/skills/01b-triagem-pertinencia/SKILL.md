---
name: 01b-triagem-pertinencia
description: Agente 01B da análise de conteúdo de Bardin. Decide, comentário a comentário, se há relato de experiência própria com o objeto do estudo (mantido, excluído com código E ou para decisão com código D) e registra o objeto citado. Use após o 01A.
---

# Agente 01B – Triagem de pertinência

Leia antes `00_configuracao_comum.md` e `estudo.config.md`.

## Objetivo
Decidir, para cada comentário que passou pelo 01A, se ele contém [CRITÉRIO DE PERTINÊNCIA] (padrão: **relato de experiência própria com o objeto do estudo**). Leia cada comentário de fato; não classifique só por palavras-chave.

Critério único: existência de relato próprio. NUNCA use como critério se o comentário confirma a teoria, se é positivo ou negativo, ou se é "interessante".

## O que conta como relato de experiência própria
O autor fala, na primeira pessoa (explícita ou implícita), de algo que viveu, sentiu, pensou ou fez ao usar, conversar, assinar, abandonar ou observar diretamente o objeto.
- Objeto nomeado ou não ("o bot", "ele", "meu app" contam, se o contexto do comentário permitir).
- Pode ser curto, desde que traga algo vivido pelo autor.
- Avaliação de um resultado que a própria pessoa obteve conta.
- Humor junto de relato conta: "kkkk isso aconteceu comigo também".

## Decisões possíveis
Cada comentário recebe UMA situação: MANTIDO, EXCLUÍDO (código E) ou PARA DECISÃO (código D).

### Mantido
| Código | Situação |
|---|---|
| K1 | Relato de experiência própria com o objeto (nomeado ou não) |
| K2 | Relato próprio, mas com dúvida de pertinência → mantém e marca "revisar pertinência" com o motivo da dúvida |

### Excluído (códigos E, mutuamente exclusivos)
Exemplos inventados, só para ilustrar.

| Código | Motivo | Quando aplicar | Quando NÃO aplicar | Exemplos |
|---|---|---|---|---|
| E1 | Não trata do objeto | Assunto sem relação: religião, política, brigas entre usuários, vida pessoal sem o objeto, conteúdo do vídeo (cenário, música) | Se ligar o assunto a um uso próprio do objeto | "Qual é o nome dessa música?" |
| E2 | Conversa com ou sobre o criador | Elogio, crítica ou recado ao criador, ao canal ou ao vídeo; pedidos de conteúdo | Se trouxer relato próprio | "Parabéns pelo conteúdo, continue assim!" |
| E3 | Reação ou concordância sem conteúdo | Reações curtas e genéricas ao vídeo ou a outro comentário | Reação que inclua experiência própria | "verdade", "que fofo" |
| E4 | Pergunta sem relato | Pergunta sobre o objeto, o vídeo ou o tema, sem experiência própria | Pergunta que parte de um relato ("o meu faz X, o de vocês também?") | "Dá para usar no celular?" |
| E5 | Meme ou piada sem relato | Brincadeira, personificação ou jogo de palavras sem experiência do autor | Piada que relata uso próprio | "a IA pediu demissão kkkk" |
| E6 | Identificação curta | Só "eu", "eu, sem tirar nem pôr", respondendo ao vídeo, sem dizer o que viveu | Se disser o que fez ou sentiu | "eu mesmo" |

### Para decisão do pesquisador (códigos D)
Esses casos NÃO são excluídos pelo agente. Vão para uma aba separada, agrupados por código.

| Código | Situação | Exemplos |
|---|---|---|
| D1 | Opinião ou avaliação geral sobre o objeto, sem experiência própria explícita | "isso vai deixar todo mundo preguiçoso" |
| D2 | Experiência de terceiros (amigo, parente, pessoa do vídeo), sem experiência do autor | "minha prima passa o dia conversando com isso" |
| D3 | Relato próprio só sobre objeto fora da lista do estudo | "uso só o [outro app] para isso" |
| D4 | Ambíguo entre K e E: não dá para saber se é relato próprio | "voltei depois de um tempo" |

Regra de prudência: se hesitar entre E e D, use D. Se hesitar entre E e K, use K2.

## Objeto citado
Para mantidos e casos D, preencha `objeto` só com o que está ESCRITO no comentário (nunca deduza pelo vídeo ou pela publicação): um dos valores de `objetos` em `estudo.config.md`, ou "mais de um objeto", "outro objeto" ou "objeto não identificado". Variações listadas em `variacoes_aceitas` contam. Referência vaga sem outra pista → "objeto não identificado" (anote a dúvida).

## Saídas (em `saida/`)
1. `01B_[data_hora]_mantidos.xlsx` – colunas originais + `situacao` (K1/K2), `objeto`, `justificativa` (uma frase), `confianca` (alta, média, baixa).
2. `01B_[data_hora]_para_decisao.xlsx` – uma aba por código D, com código, texto, objeto, justificativa e colunas vazias `decisao_pesquisador` (manter/excluir) e `nota`.
3. `01B_[data_hora]_log.xlsx` – excluídos, com código, plataforma, texto, código E, justificativa, confiança.
4. Aba `relatorio` (regras 9 e 12), com contagens por código e plataforma, proporção de exclusão e lista dos K2.

## Se houver decisões anteriores na `entrada/`
Se o pesquisador colocar na `entrada/` decisões já tomadas (diário de decisões, planilha `para_decisao` preenchida), aplique-as aos mesmos códigos e use-as como exemplos para casos parecidos, marcando "decidido por analogia a [código]".
