#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pwl import geraGrafoPwl, tipoGrafo
# from distribuicao import validaDistribuicao  # Arquivo não existe
from visualizacao import visualizaGrafo
# from analise import analisa_grafo  # Arquivo não existe
from constants import TIPOS_GRAFOS, GAMMA_MIN, GAMMA_MAX
import random
import networkx as nx
from pathlib import Path


def main():
    print("Tipo de grafo:")
    for tipo, nome in TIPOS_GRAFOS.items():
        print(f"{tipo}: {nome}")
    
    tipo = int(input("Tipo: "))
    dirigido = tipo in [1, 21, 31]

    numV = int(input("Número de Vértices: "))
    
    seed = input("Semente (Opcional): ").strip()
    seed = int(seed) if seed else random.randint(0, 1000)
    
    gamma_input = input(f"Expoente (gamma) da distribuição (padrão aleatório entre {GAMMA_MIN} e {GAMMA_MAX}): ")
    gamma = float(gamma_input) if gamma_input else round(random.uniform(GAMMA_MIN, GAMMA_MAX), 2)
    
    arestas, G, graus = geraGrafoPwl(numV, gamma, dirigido, tipo, seed)

    print("Número de arestas no grafo final:", G.number_of_edges())
    tipo_detectado = tipoGrafo(G)
    print("Tipo solicitado:", tipo)
    print("Tipo detectado:", tipo_detectado)

    if tipo_detectado != tipo:
        print("ATENÇÃO: O grafo gerado NÃO corresponde ao tipo solicitado!")
    else:
        print("OK: O grafo gerado corresponde ao tipo solicitado.")

    # validaDistribuicao(graus, gamma)  # Função não existe
    visualizaGrafo(G, dirigido)
    
    # Salvar arquivo TXT com dados do grafo
    nome_tipo = TIPOS_GRAFOS[tipo]
    pasta = Path(__file__).resolve().parents[2] / "plots"
    pasta.mkdir(parents=True, exist_ok=True)

    nomeArq = str(
        pasta / f"{nome_tipo}-PwL-{numV}-{G.number_of_edges()}-{seed}-gamma{gamma:.2f}.txt"
    )

    with open(nomeArq, "w") as arquivo:
        arquivo.write(f"numV: {numV}, numA: {G.number_of_edges()}, gamma: {gamma:.3f}, seed: {seed}\n")
        arquivo.write(f"Tipo solicitado: {tipo} ({nome_tipo})\n")
        arquivo.write(f"Tipo detectado: {tipo_detectado}\n")
        arquivo.write(f"Power-law: gamma={gamma:.3f}\n\n")
        
        # Lista de arestas
        arquivo.write("=== LISTA DE ARESTAS ===\n")
        for i, (u, v) in enumerate(arestas):
            arquivo.write(f"{i+1}: ({u}, {v})\n")
        
        arquivo.write(f"\n=== LISTA DE ADJACÊNCIA ===\n")
        for node in sorted(G.nodes()):
            vizinhos = list(G.neighbors(node))
            arquivo.write(f"{node}: {vizinhos}\n")
            
        arquivo.write(f"\n=== DISTRIBUIÇÃO DE GRAUS ===\n")
        arquivo.write(f"Graus: {graus}\n")
        
    print(f"OK: Arquivo salvo: {nomeArq}")

    # analise = analisa_grafo(G)  # Função não existe

    # print("\n--- Comunidades ---")
    # print(f"Greedy: {analise['num_coms_greedy']} comunidades | Tam. médio: {analise['tam_medio_greedy']} | Maior: {analise['tam_maior_greedy']}")
    # print(f"LPA   : {analise['num_coms_lpa']} comunidades | Tam. médio: {analise['tam_medio_lpa']} | Maior: {analise['tam_maior_lpa']}")

    # print("\n--- Top‐5 nós por centralidade ---")
    # print(" Degree    :", analise["top5_degree"])
    # print(" PageRank  :", analise["top5_pagerank"])
    # print(" Closeness :", analise["top5_closeness"])


if __name__ == "__main__":
    main()
