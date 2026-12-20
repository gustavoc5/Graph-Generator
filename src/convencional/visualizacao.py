#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import numpy as np
from igraph import Graph, plot
from pathlib import Path



def verGrafo(matriz, nomeArq, tipo, valorado):
    pasta = Path(__file__).resolve().parents[2] / "plots"
    pasta.mkdir(parents=True, exist_ok=True)

    n = len(matriz)
    dirigido = tipo in (1, 21, 31)

    edges = []
    weights = []
    edge_labels = []

    for i in range(n):
        inicio = 0 if dirigido else i

        for j in range(inicio, n):
            cell = matriz[i][j]

            if isinstance(cell, list):
                for peso in cell:
                    edges.append((i, j))
                    weights.append(peso)
                    edge_labels.append(str(peso) if valorado else "")

            elif cell > 0:
                multiplicidade = (
                    int(cell)
                    if tipo in (20, 21, 30, 31) and not valorado
                    else 1
                )

                for _ in range(multiplicidade):
                    edges.append((i, j))
                    weights.append(cell if valorado else 1)
                    edge_labels.append(str(cell) if valorado else "")

    g = Graph(directed=dirigido)
    g.add_vertices(n)
    g.add_edges(edges)

    g.es["weight"] = weights
    g.es["label"] = edge_labels
    g.vs["label"] = g.vs.indices

    layout = g.layout("kk")

    plot(
        g,
        bbox=(600, 600),
        margin=60,
        layout=layout,
        edge_arrow_size=0.8,
        vertex_label_size=14,
        edge_label=edge_labels,
        target=str(pasta / f"{nomeArq}.png"),
    )
