# Configuração do estudo (fonte única dos valores do estudo)

versao_protocolo: 0.1
data_versao: AAAA-MM-DD

## Estudo
pergunta_de_pesquisa: "..."
fenomeno: "..."            # preenche [FENÔMENO] nos agentes
base_teorica: "..."        # autores, ano
criterio_de_pertinencia: "relato de experiência própria com o objeto do estudo"

## Corpus
plataformas: [..]
prefixo_dos_codigos: {plataforma: prefixo}   # ex.: PlataformaA: A, PlataformaB: B
periodo_de_coleta: "..."
anonimizacao: "..."
somente_comentarios_principais: sim          # M8

## Objetos
objetos: [..]
variacoes_aceitas: {objeto: [grafias]}

## Codificação
usa_valencia: sim
etiquetas_especiais: [..]
consequencias: "não codificadas; vão para observações"
alerta_de_apo: "calibrar no Lote 0"   # proporção que aciona aviso
abordagem: "a priori + a posteriori"  # ou "só a priori"

## Rigor
amostra_de_concordancia: "mínimo 10% e 100 unidades (a confirmar)"
segundo_codificador: "..."
semente_de_sorteio: "..."

## Execução
modelos_por_etapa: {01A: "...", 01B: "...", 02: "...", 03: "...", 04A: "...", 04B: "...", 05: "... (de preferência diferente)", 06: "..."}
tamanho_dos_lotes: "..."

## Ética
parecer_ou_dispensa: "..."
excluidos_alem_de_menores: "..."
