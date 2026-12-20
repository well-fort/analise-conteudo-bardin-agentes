#!/usr/bin/env python3
"""Alfa de Krippendorff (nominal) para dois codificadores, sem dados faltantes.

Uso:
  python krippendorff_alpha.py ARQUIVO.(xlsx|csv) --col-ia COL --col-humano COL [--por-categoria]

Ler .xlsx exige openpyxl. .csv usa só a biblioteca padrão (separador ; ou ,).
Não modifica nenhum arquivo.
"""
import argparse
import csv
import sys
from collections import Counter


def ler_pares(caminho, col_a, col_b):
    pares = []
    if caminho.lower().endswith((".xlsx", ".xlsm")):
        try:
            import openpyxl
        except ImportError:
            sys.exit("Instale openpyxl (pip install openpyxl) ou exporte para .csv")
        wb = openpyxl.load_workbook(caminho, read_only=True, data_only=True)
        ws = wb.worksheets[0]
        linhas = list(ws.iter_rows(values_only=True))
        cab = [str(c).strip() if c is not None else "" for c in linhas[0]]
        corpo = linhas[1:]
    else:
        with open(caminho, newline="", encoding="utf-8-sig") as f:
            amostra = f.read(4096)
            f.seek(0)
            delim = ";" if amostra.count(";") > amostra.count(",") else ","
            leitor = list(csv.reader(f, delimiter=delim))
        cab = [c.strip() for c in leitor[0]]
        corpo = leitor[1:]
    for c in (col_a, col_b):
        if c not in cab:
            sys.exit(f"Coluna '{c}' não encontrada. Colunas: {cab}")
    ia, hu = cab.index(col_a), cab.index(col_b)
    for r in corpo:
        a = r[ia] if ia < len(r) else None
        b = r[hu] if hu < len(r) else None
        a = "" if a is None else str(a).strip()
        b = "" if b is None else str(b).strip()
        if a == "" or b == "":
            continue  # unidade sem as duas codificações: fora do cálculo
        pares.append((a, b))
    return pares


def alfa_nominal(pares):
    """Krippendorff nominal, 2 codificadores, sem faltantes."""
    n_unidades = len(pares)
    if n_unidades == 0:
        return None
    n = 2 * n_unidades  # total de valores pareáveis
    contagem = Counter()
    coincid = Counter()
    for a, b in pares:
        contagem[a] += 1
        contagem[b] += 1
        coincid[(a, b)] += 1
        coincid[(b, a)] += 1  # cada unidade contribui 1/(m-1)=1 para cada ordem
    # Do = discordâncias observadas / n ; De = discordâncias esperadas
    discord_obs = sum(v for (c, k), v in coincid.items() if c != k)
    do = discord_obs / n
    de = sum(contagem[c] * contagem[k] for c in contagem for k in contagem if c != k) / (n * (n - 1))
    if de == 0:
        return 1.0 if do == 0 else None  # sem variação nas categorias
    return 1 - do / de


def concordancia_simples(pares):
    return sum(1 for a, b in pares if a == b) / len(pares)


def matriz(pares):
    cats = sorted({x for p in pares for x in p})
    cont = Counter(pares)
    return cats, cont


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("arquivo")
    ap.add_argument("--col-ia", required=True)
    ap.add_argument("--col-humano", required=True)
    ap.add_argument("--por-categoria", action="store_true")
    a = ap.parse_args()

    pares = ler_pares(a.arquivo, a.col_ia, a.col_humano)
    if not pares:
        sys.exit("Nenhum par completo encontrado.")
    alfa = alfa_nominal(pares)
    print(f"Unidades comparadas: {len(pares)}")
    print(f"Concordância simples: {concordancia_simples(pares):.3f}")
    print("Alfa de Krippendorff (nominal): " + ("indefinido (sem variação)" if alfa is None else f"{alfa:.3f}"))

    cats, cont = matriz(pares)
    print("\nMatriz de confusão (linhas = IA, colunas = humano)")
    print("\t" + "\t".join(cats))
    for r in cats:
        print(r + "\t" + "\t".join(str(cont.get((r, c), 0)) for c in cats))

    if a.por_categoria:
        print("\nAlfa por categoria (um contra todos)")
        for c in cats:
            bin_pares = [("sim" if x == c else "nao", "sim" if y == c else "nao") for x, y in pares]
            v = alfa_nominal(bin_pares)
            n_c = sum(1 for x, y in pares if x == c or y == c)
            print(f"  {c}: " + ("indefinido" if v is None else f"{v:.3f}") + f"  (unidades com a categoria em algum codificador: {n_c})")
    print("\nLimiares de Krippendorff (0,667 provisório; 0,800 firme) são convenções: leia com a distribuição das categorias.")


if __name__ == "__main__":
    main()
