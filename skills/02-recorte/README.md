# Análise de conteúdo de Bardin com agentes

Conjunto de *skills* para o Claude executar, **com validação humana em cada etapa**, uma análise de conteúdo categorial (Bardin, 2016; Sampaio e Lycarião, 2021) de um corpus de comentários: triagem, recorte, categorização a priori e a posteriori, supervisão, teste de concordância e curadoria.

O núcleo é **genérico**: qualquer corpus de comentários e qualquer livro de códigos. O repositório traz só a estrutura do método e modelos em branco; nenhum dado, tema ou livro de códigos de estudo específico.

> O repositório publica o **método**. O **corpus** e tudo o que deriva dele ficam fora (veja `.gitignore` e a seção Dados e ética).

## O que há aqui

| Skill | Para quê |
|---|---|
| `onboarding` | 12 perguntas em 4 rodadas; cria `_protocolo/` e a estrutura de pastas |
| `livro-de-codigos` | Constrói o livro de códigos a partir da teoria, em cocriação |
| `lote-0-piloto` | Piloto de ≈30 comentários: pesquisador × IA, divergências, ajustes |
| `configuracao-comum` | Regras comuns, pastas, fluxo, ética, registro de execução |
| `01a`, `01b`, `02`, `03`, `04a`, `04b`, `05`, `06` | Os agentes de cada etapa |
| `teste-de-concordancia` | Alfa de Krippendorff em amostra cega (script incluído) |
| `controle-de-lotes` | Controle de lotes e diário de decisões |
| `agendamento` | Cria uma tarefa agendada por agente, com prompt curto |

## Fluxo

Lote 0 (piloto) → por lote: 01A → 05 → 01B → 05 → 02 → 05 → 03 → 05 → 04A → 05 → 04B → 05 → (todos os lotes) → concordância → 06 → 05.
O pesquisador move o resultado validado de uma etapa para a `entrada/` da seguinte: é o ponto de validação humana.

## Instalação

**Como marketplace (GitHub):** em Personalizar > Plugins > Adicionar > Adicionar marketplace, informe `SEU-USUARIO/analise-conteudo-bardin-agentes`.
**Ou** envie o repositório como .zip pela opção de enviar plugin. (Os caminhos de menu podem mudar; confira na documentação do aplicativo.)

Antes de publicar, troque `SEU-USUARIO` em `.claude-plugin/plugin.json` e em `CITATION.cff`.

## Como usar

1. Abra o chat no **aplicativo desktop do Claude**, no computador onde está a pasta do estudo, e adicione a pasta.
2. Peça: "configurar a análise de conteúdo de Bardin" (skill `onboarding`).
3. Rode o Lote 0. Só depois agende os agentes.

## Limites (leia antes de adotar)

- **As tarefas rodam no computador do pesquisador** e precisam da pasta conectada. Pastas do Google Drive não são montadas no ambiente de nuvem.
- **Não foi validado em estudos de terceiros.** Foi derivado de um fluxo usado em um estudo específico; trate como ponto de partida a ser calibrado no Lote 0.
- O agente de supervisão (05) é da mesma família de modelos que executa as etapas: isso **enfraquece a independência**. Use, se possível, outro modelo e mantenha a amostra cega humana.
- A IA classifica; **quem interpreta e decide é o pesquisador**. Casos duvidosos voltam para ele.
- Alfa de Krippendorff mede consistência, não validade da categoria.

## Dados e ética

- **Não publique o corpus**, nem trechos reconhecíveis: comentários podem ser localizados por busca na plataforma, e há termos de uso e a LGPD. Este repositório não contém dados de nenhum estudo.
- Possíveis menores são sempre excluídos e não aparecem em saída alguma além do log.
- Nunca tente reidentificar autores. Trate as pessoas do corpus como sujeitos, não como objetos: avalie se cabe parecer ou dispensa de comitê de ética (Resolução CNS 510/2016) para o seu caso.
- **Declare o uso de IA** na seção de método, com a validação humana, o modelo, as datas e a versão do protocolo (todo relatório gerado registra esses dados).

## Licença e citação

Todo o conteúdo do repositório (instruções, modelos, script e documentação) é licenciado sob MIT. Veja `LICENSE` e `CITATION.cff`.

## Referências de base

Bardin, L. (2016). *Análise de conteúdo*. Edições 70. · Sampaio, R. C.; Lycarião, D. (2021). *Análise de conteúdo categorial: manual de aplicação*. ENAP. · Sampaio, R. C. et al. (2022). · Confira os dados completos nas fontes antes de citar.
