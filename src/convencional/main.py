#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pathlib import Path
import random
import math
import sys

if __package__:
    from .gerador import geraDataset, verificaAresta
    from .utils import (
        criaMatrizAdjacencias,
        criaMatrizAdjacenciasValorada,
        criaListaAdjacencias,
        escreveMatrizParaArquivo,
    )
    from .visualizacao import verGrafo
    from .constants import (
        TIPOS_GRAFOS,
        GERACAO,
        DENSIDADE,
        PESO_MIN_PADRAO,
        PESO_MAX_PADRAO,
    )
else:
    from gerador import geraDataset, verificaAresta
    from utils import (
        criaMatrizAdjacencias,
        criaMatrizAdjacenciasValorada,
        criaListaAdjacencias,
        escreveMatrizParaArquivo,
    )
    from visualizacao import verGrafo
    from constants import (
        TIPOS_GRAFOS,
        GERACAO,
        DENSIDADE,
        PESO_MIN_PADRAO,
        PESO_MAX_PADRAO,
    )


def main():
    while True:
        print("\nTipos de grafo disponíveis:")
        for k, v in TIPOS_GRAFOS.items():
            print(f"  {k}: {v}")

        tipo = int(input("Tipo Grafo: "))
        numV = int(input("Número de Vértices: "))

        numComp = input(
            "Número de componentes conexas (padrão 0): "
        ).strip()
        numComp = int(numComp) if numComp else 0

        if numComp > 1:
            fator = input(
                "0-Aleatório 1-Parcial 2-Balanceado: "
            ).strip()
            fator = int(fator) if fator else random.randint(0, 2)
        else:
            fator = 0

        print("\nPreferência de densidade:")
        for k, v in DENSIDADE.items():
            print(f"  {k}: {v}")

        densPref = int(
            input("Escolha [0/1/2] (padrão 0): ") or 0
        )

        valorado = (
            input("O grafo será valorado? (y/n): ")
            .strip()
            .lower() == "y"
        )

        if valorado:
            minPeso = input(
                f"Peso mínimo das arestas (padrão = {PESO_MIN_PADRAO}): "
            ).strip()

            maxPeso = input(
                f"Peso máximo das arestas (padrão = {PESO_MAX_PADRAO}): "
            ).strip()

            minPeso = (
                int(minPeso) if minPeso.isdigit() else PESO_MIN_PADRAO
            )

            maxPeso = (
                int(maxPeso) if maxPeso.isdigit() else PESO_MAX_PADRAO
            )

        minA, maxA = verificaAresta(tipo, numV, numComp, fator)

        if tipo == 0 or tipo == 20:
            g_max = numV * (numV - 1) / 2
        elif tipo == 1 or tipo == 21:
            g_max = numV * (numV - 1)
        elif tipo == 30:
            g_max = numV * (numV - 1) / 2 + numV
        elif tipo == 31:
            g_max = numV * (numV - 1) + numV

        lowA = minA
        highA = None if math.isinf(maxA) else int(maxA)

        if g_max == 0 and densPref in (1, 2):
            raise ValueError(
                "Não é possível definir uma preferência de densidade."
            )

        if densPref == 1:
            limite = math.floor(0.2 * g_max)
            highA = (
                limite if highA is None else min(highA, limite)
            )

        elif densPref == 2:
            lowA = max(lowA, math.ceil(0.8 * g_max))

        if highA is not None and lowA > highA:
            raise ValueError(
                "A preferência de densidade é incompatível "
                "com os parâmetros informados."
            )

        if highA is None:
            print(f"\nO número de arestas deve ser ≥ {lowA}.")
        else:
            print(
                f"\nO número de arestas deve estar entre "
                f"{lowA} e {highA}."
            )

        numA = int(input("Número de Arestas: "))

        if numA < lowA or (highA is not None and numA > highA):
            raise ValueError(
                f"Número de arestas {numA} fora do intervalo "
                f"[{lowA},{highA if highA is not None else '∞'}]"
            )

        seed = input("Semente (Não obrigatório): ").strip()
        seed = int(seed) if seed else random.randint(0, 1000)

        n = input("Número de datasets: ").strip()
        n = int(n) if n else 1

        datasets = geraDataset(
            tipo, numV, numA, seed, n, numComp, fator
        )

        for i, dataset in enumerate(datasets):
            nomeArq = (
                f"{TIPOS_GRAFOS[tipo]}-{GERACAO[fator][0]}-"
                f"{numV}-{numA}-{seed}-{i+1}-{numComp}"
            )

            pasta = Path(__file__).resolve().parents[2] / "plots"
            pasta.mkdir(parents=True, exist_ok=True)

            arq = str(pasta / f"{nomeArq}.txt")

            if valorado:
                matriz = criaMatrizAdjacenciasValorada(
                    dataset, numV, tipo, minPeso, maxPeso
                )
            else:
                matriz = criaMatrizAdjacencias(
                    dataset, numV, tipo
                )

            listaAdj = criaListaAdjacencias(matriz)

            totalArestas = len(dataset)

            if g_max > 0:
                densidade = totalArestas / g_max
                print(f"Densidade (|E|/g_max): {densidade:.3f}")
            else:
                print("Densidade: indefinida.")

            escreveMatrizParaArquivo(
                matriz, listaAdj, arq, numV, numA, seed, i + 1
            )

            verGrafo(matriz, nomeArq, tipo, valorado)

        if input(
            "\nDigite 'y' para gerar novamente, "
            "qualquer outra tecla para sair: "
        ).strip().lower() != "y":
            break

    print("\nPrograma encerrado.")
    sys.exit(0)


if __name__ == "__main__":
    main()
