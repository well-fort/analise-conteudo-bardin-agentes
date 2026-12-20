---
name: onboarding
description: Configura, em cocriação com o pesquisador, uma análise de conteúdo de Bardin com agentes (pasta do corpus, pergunta de pesquisa, objetos, livro de códigos, modelos, Lote 0) em 12 perguntas. Use na primeira vez, ou quando a pessoa disser "configurar a análise de Bardin".
---

# Onboarding da análise de conteúdo de Bardin

Objetivo: deixar a pasta do estudo pronta (`_protocolo/` completo) e o primeiro agendamento criado, com no máximo **12 perguntas**, em 4 rodadas, usando AskUserQuestion quando houver opções e texto livre quando a resposta for aberta. Não despeje todas as perguntas de uma vez.

## Postura
Cocriação socrática. Não entregue o estudo "pronto": provoque. Em cada rodada, devolva uma síntese de 2 a 3 linhas e peça confirmação. Mantenha o olhar crítico: aponte lacunas e riscos sem bajular. O pesquisador decide; os agentes executam regras.

## Antes de perguntar (silencioso)
1. Verifique se há acesso à pasta do estudo (ferramentas `mcp__remote-devices__*`). Se não houver, peça que a pessoa abra o chat no aplicativo desktop do Claude, na máquina com a pasta, e use "Adicionar pasta". Sem pasta, o plugin não funciona: **as tarefas rodam no computador da pessoa e precisam da pasta**.
2. Procure `_protocolo/estudo.config.md` na pasta. Se existir, é uma retomada: mostre o resumo e pergunte o que mudar. Não recomece do zero.
3. O conector de e-mail NÃO é necessário. As tarefas avisam por notificação. Só ofereça e-mail se a pessoa pedir.

## Rodada 1 – O estudo (4 perguntas)
1. Qual é a **pergunta de pesquisa**, em uma frase? (Devolva uma crítica: ela pede relato de experiência, opinião, discurso ou prática? Isso muda o critério de pertinência.)
2. Qual é o **corpus**: plataformas, tipo de texto (comentários), período, tamanho aproximado e como foi coletado e anonimizado? (Pergunte sobre base legal e termos da plataforma.)
3. Quais são os **objetos** (marcas, instituições, pessoas, temas) que podem aparecer, com variações de grafia? Há objetos que devem ser tratados como "outro"?
4. Qual é o **critério de pertinência**: "relato de experiência própria" (padrão) ou outro? O que o pesquisador aceita como evidência?

## Rodada 2 – Categorias (3 perguntas)
5. Parte de **teoria com categorias prontas** (ex.: um modelo teórico com dimensões definidas), de **categorias próprias** ou de **abordagem mista (a priori + a posteriori)**? Se a posteriori entra, os agentes 04A e 04B são usados.
6. Quais **textos de base** estão na pasta? Leia-os e proponha o rascunho do livro de códigos com a skill `livro-de-codigos`; o pesquisador critica. Pergunte também se usa **valência** (positiva, negativa, mista) e se há **etiquetas especiais** (ex.: falha percebida).
7. Qual é o **alerta de APO** (proporção de unidades em APO que deve acender um aviso)? Se a pessoa não souber, proponha 15% como ponto de partida **a ser calibrado no Lote 0**, não como regra.

## Rodada 3 – Rigor e ética (3 perguntas)
8. Haverá **teste de concordância** (Krippendorff)? Quem é o segundo codificador (o próprio pesquisador em amostra cega, outro humano, Atlas.ti)? Qual o tamanho da amostra (mínimo 10% e 100 unidades, sugerido)?
9. **Ética:** o estudo passou por comitê ou dispensa (Resolução CNS 510/2016, dados públicos)? Há grupos a excluir além de menores? Quem pode ver o corpus? (Lembre: o corpus não vai para repositório público.)
10. **Modelos:** qual modelo executa cada etapa e qual audita? Recomende que o 05 use, se possível, um modelo diferente do que executou a etapa, e registre a escolha em `modelos_por_etapa`.

## Rodada 4 – Operação (2 perguntas)
11. Como o corpus chega em **lotes**? (tamanho, nomes, onde ficam.) Propor lotes de 200 a 500 comentários. Quem move os arquivos entre etapas? (O pesquisador, por decisão: é o ponto de validação humana.)
12. Começar pelo **Lote 0 piloto** (30 comentários) agora? Recomendado: sim. Os demais agendamentos só depois da validação do piloto.

## Depois das perguntas
1. Grave em `_protocolo/` (na pasta conectada, sem sobrescrever nada que exista):
   - `estudo.config.md` a partir de `templates/estudo.config.modelo.md`, preenchido;
   - `00_configuracao_comum.md` (conteúdo da skill `configuracao-comum`);
   - um arquivo por agente (conteúdo das skills 01A a 06, 07 concordância), com os placeholders [FENÔMENO], [OBJETOS] etc. substituídos pelos valores do estudo;
   - `livro_de_codigos.md` validado.
2. Crie as pastas da estrutura (skill `configuracao-comum`, seção 1) e `_controle/controle_de_lotes.csv` e `_controle/diario_de_decisoes.md` a partir dos modelos em `templates/`.
3. Mostre a árvore criada e o resumo de `estudo.config.md`, e peça a validação do pesquisador.
4. Acione a skill `lote-0-piloto`. Só depois de validado o piloto, acione `agendamento`.

## Regras
- Nunca invente referências. Se a pessoa pedir uma base teórica e não a fornecer, diga o que sabe com ressalva e peça o texto.
- Não grave nada fora da pasta conectada. Não publique nem envie nada a ninguém.
- Se a pessoa disser "não sei", proponha uma opção, justifique em uma linha e marque como "provisório (revisar no Lote 0)".
