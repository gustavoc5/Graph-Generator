#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import numpy as np
import random
import networkx as nx
from constants import (
    TIPOS_DIRIGIDOS, TIPOS_MULTIGRAFOS, TIPOS_PSEUDOGRAFOS,
    GRAU_MIN_PADRAO, GAMMA_MIN, GAMMA_MAX
)


def gerarGrausZipf(n, gamma, kMin=GRAU_MIN_PADRAO, kMax=None):
    """
    Gera uma lista de graus seguindo distribuição Zipf (power-law).
    
    A distribuição Zipf é uma forma específica de power-law onde a probabilidade
    de um grau k é proporcional a k^(-gamma). Esta implementação garante que
    todos os graus gerados estejam dentro dos limites especificados.
    
    Args:
        n (int): Número de vértices (tamanho da lista de graus)
        gamma (float): Expoente da distribuição power-law (tipicamente 2.0-3.0)
        kMin (int): Grau mínimo permitido (padrão: GRAU_MIN_PADRAO)
        kMax (int): Grau máximo permitido (padrão: n-1)
    
    Returns:
        list: Lista de n graus seguindo distribuição Zipf
        
    Note:
        - gamma > 1 para que a distribuição seja bem definida
        - kMin deve ser >= 1 para grafos válidos
        - kMax deve ser <= n-1 para grafos simples
        
    Example:
        >>> gerarGrausZipf(100, 2.5)
        [3, 1, 2, 1, 4, 1, 2, 1, 1, ...]  # 100 graus com gamma=2.5
    """
    if kMax is None:
        kMax = n - 1
    
    graus = []
    tentativas_max = n * 10  # Evita loop infinito em casos extremos
    tentativas = 0
    
    while len(graus) < n and tentativas < tentativas_max:
        k = np.random.zipf(gamma)
        if kMin <= k <= kMax:
            graus.append(k)
        tentativas += 1
    
    # Se não conseguiu gerar suficientes, completa com grau mínimo
    while len(graus) < n:
        graus.append(kMin)
    
    return graus


def geraGrausPwl(n, gamma, kMin=GRAU_MIN_PADRAO, kMax=None, desequilibrado=False):
    """Gera graus para grafos power-law, com opção de graus desequilibrados para grafos dirigidos."""
    if desequilibrado:
        graus_out = gerarGrausZipf(n, gamma, kMin, kMax)
        graus_in = gerarGrausZipf(n, gamma, kMin, kMax)
        return graus_out, graus_in
    else:
        return gerarGrausZipf(n, gamma, kMin, kMax)


def ajustaGrausDirigidos(graus_out, graus_in):
    """
    Ajusta graus de entrada e saída para que tenham a mesma soma.
    
    Para grafos dirigidos válidos, a soma dos graus de saída deve ser igual
    à soma dos graus de entrada. Esta função ajusta os graus adicionando
    unidades aleatoriamente até que as somas sejam iguais.
    
    Args:
        graus_out (list): Lista de graus de saída dos vértices
        graus_in (list): Lista de graus de entrada dos vértices
    
    Returns:
        tuple: (graus_out_ajustado, graus_in_ajustado) com somas iguais
        
    Note:
        - Modifica as listas in-place para eficiência
        - Mantém a distribuição power-law aproximada
        - Escolhe vértices aleatoriamente para ajuste
        
    Example:
        >>> graus_out = [3, 2, 4, 1]  # soma = 10
        >>> graus_in = [2, 3, 2, 2]   # soma = 9
        >>> ajustaGrausDirigidos(graus_out, graus_in)
        ([3, 2, 4, 1], [2, 3, 2, 3])  # ambas somam 10
    """
    graus_out = list(graus_out)
    graus_in = list(graus_in)
    
    soma_out = sum(graus_out)
    soma_in = sum(graus_in)
    diff = soma_out - soma_in

    if diff != 0:
        # Determina qual lista precisa ser ajustada
        target = graus_in if diff > 0 else graus_out
        abs_diff = abs(diff)
        
        # Escolhe vértices aleatoriamente para adicionar graus
        indices = np.random.choice(len(target), abs_diff, replace=True)
        for idx in indices:
            target[idx] += 1
    
    return graus_out, graus_in

def corrigeLacos(arestas):
    """Remove laços por troca de extremidades, preservando os graus."""
    for i, (u, v) in enumerate(arestas):
        if u != v:
            continue

        j = next(
            (j for j, (a, b) in enumerate(arestas)
             if a != u and b != u),
            None
        )

        if j is None:
            raise nx.NetworkXUnfeasible(
                "Sequência incompatível com ausência de laços."
            )

        a, b = arestas[j]
        arestas[i], arestas[j] = (u, b), (a, u)

def constroiGrafoDirigido(graus, tipo, n):
    """
    Constrói grafo dirigido usando algoritmo de stub matching.
    
    O stub matching é um algoritmo clássico para gerar grafos com sequência
    de graus específica. Funciona criando "stubs" (pontas de arestas) para
    cada vértice e conectando-os aleatoriamente.
    
    Args:
        graus: Lista de graus ou tupla (graus_out, graus_in) para grafos dirigidos
        tipo (int): Tipo do grafo (determina se é multigrafo/pseudografo)
        n (int): Número de vértices
    
    Returns:
        nx.DiGraph or nx.MultiDiGraph: Grafo dirigido construído
        
    Algorithm:
        1. Cria stubs de saída e entrada baseado nos graus
        2. Embaralha os stubs aleatoriamente
        3. Conecta stubs de saída com stubs de entrada
        4. Respeita restrições de laços e arestas múltiplas
        
    Example:
        >>> graus = ([3, 2, 1], [2, 2, 2])  # graus out/in
        >>> G = constroiGrafoDirigido(graus, 1, 3)
        >>> G.number_of_edges()
        6  # soma dos graus de saída
    """
    multigrafo = tipo in TIPOS_MULTIGRAFOS
    laco = tipo in TIPOS_PSEUDOGRAFOS
    
    # Cria grafo apropriado baseado no tipo
    G = nx.MultiDiGraph() if multigrafo else nx.DiGraph()
    G.add_nodes_from(range(n))

    # Processa graus (pode ser lista única ou tupla para dirigidos)
    if isinstance(graus, tuple):
        graus_out, graus_in = graus
    else:
        graus_out = graus_in = graus

    # Passo 1: Ajusta graus para garantir soma igual
    graus_out, graus_in = ajustaGrausDirigidos(graus_out, graus_in)

    if tipo == 1:
        return nx.directed_havel_hakimi_graph(
            graus_in, graus_out
        )
    # Passo 2: Cria stubs (pontas de arestas)
    out_stubs, in_stubs = [], []
    for node, k in enumerate(graus_out):
        out_stubs.extend([node] * k)  # k stubs de saída para o vértice
    for node, k in enumerate(graus_in):
        in_stubs.extend([node] * k)   # k stubs de entrada para o vértice

    # Passo 3: Embaralha stubs para randomização
    random.shuffle(out_stubs)
    random.shuffle(in_stubs)

    ## Passo 4: Conecta stubs respeitando restrições
    arestas = list(zip(reversed(out_stubs), reversed(in_stubs)))

    if not laco:
        corrigeLacos(arestas)

    G.add_edges_from(arestas)

    return G


def constroiGrafoNaoDirigido(graus, tipo, n):
    """Constrói grafo não dirigido usando stub matching."""
    multigrafo = tipo in TIPOS_MULTIGRAFOS
    laco = tipo in TIPOS_PSEUDOGRAFOS

    graus = list(graus)

    # A soma dos graus deve ser par
    if sum(graus) % 2:
        candidatos = [
            i for i, k in enumerate(graus)
            if multigrafo or k < n - 1
        ]

        if not candidatos:
            raise nx.NetworkXUnfeasible(
                "Soma de graus ímpar."
            )

        graus[random.choice(candidatos)] += 1

    if tipo == 0:
        return nx.havel_hakimi_graph(graus)
    
    G = nx.MultiGraph() if multigrafo else nx.Graph()
    G.add_nodes_from(range(n))

    # Cria stubs
    stubs = []
    for node, grau in enumerate(graus):
        stubs.extend([node] * grau)
    random.shuffle(stubs)

    # Conecta stubs
    stubs.reverse()
    arestas = list(zip(stubs[::2], stubs[1::2]))

    if not laco:
        corrigeLacos(arestas)

    G.add_edges_from(arestas)

    return G


def adicionaCaracteristicasEspeciais(G, tipo):
    """Garante características especiais preservando os graus."""
    multigrafo = tipo in TIPOS_MULTIGRAFOS
    laco = tipo in TIPOS_PSEUDOGRAFOS

    if not multigrafo:
        return G

    # Verifica as características necessárias
    def possuiMultipla(H):
        return any(
            H.number_of_edges(u, v) > 1
            for u, v in H.edges()
        )

    def possuiLaco(H):
        return nx.number_of_selfloops(H) > 0

    def valido(H):
        return (
            (laco or not possuiLaco(H))
            and (tipo not in (20, 21) or possuiMultipla(H))
            and (not laco or possuiLaco(H))
        )

    if valido(G):
        return G

    # Reorganiza arestas sem modificar os graus
    for _ in range(1000):
        arestas = list(G.edges())

        if len(arestas) < 2:
            break

        (u, v), (a, b) = random.sample(arestas, 2)

        if not G.is_directed() and random.random() < 0.5:
            a, b = b, a

        novas = [(u, b), (a, v)]

        # Impede laços quando não permitidos
        if not laco and any(x == y for x, y in novas):
            continue

        H = G.copy()

        H.remove_edge(u, v)
        H.remove_edge(a, b)
        H.add_edges_from(novas)

        if valido(H):
            return H

        G = H

    raise nx.NetworkXUnfeasible(
        "Não foi possível obter as características "
        "do tipo solicitado preservando os graus."
    )


def constroiGrafo(graus, tipo):
    """Constrói grafo baseado no tipo especificado."""
    n = len(graus) if isinstance(graus, list) else len(graus[0])
    dirigido = tipo in TIPOS_DIRIGIDOS

    if dirigido:
        G = constroiGrafoDirigido(graus, tipo, n)
    else:
        G = constroiGrafoNaoDirigido(graus, tipo, n)

    G = adicionaCaracteristicasEspeciais(G, tipo)
    return G


def geraGrafoPwl(numV, gamma=2.5, dirigido=False, tipo=0, seed=None, desequilibrado=False):
    """Função principal para gerar grafos power-law."""
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)

    if numV < (1 if tipo in TIPOS_PSEUDOGRAFOS else 2):
        raise ValueError("Número insuficiente de vértices.")

    if not GAMMA_MIN <= gamma <= GAMMA_MAX:
        raise ValueError("Expoente fora do intervalo permitido.")

    for _ in range(100):
        graus = geraGrausPwl(
            numV,
            gamma,
            kMax=max(1, numV - 1),
            desequilibrado=desequilibrado and tipo in TIPOS_DIRIGIDOS
        )

        try:
            G = constroiGrafo(graus, tipo)
            break
        except (nx.NetworkXError, nx.NetworkXUnfeasible):
            continue
    else:
        raise ValueError(
            "Não foi possível gerar uma sequência de graus realizável."
        )

    G.graph["graus_amostrados"] = graus

    if G.is_directed():
        graus_resultado = [
            G.out_degree(v) for v in range(numV)
        ]
    else:
        graus_resultado = [
            G.degree(v) for v in range(numV)
        ]

    arestas = list(G.edges())

    return arestas, G, graus_resultado


def tipoGrafo(G):
    """Detecta automaticamente o tipo do grafo."""
    dirigido = G.is_directed()
    multigrafo = G.is_multigraph()
    laco = any(u == v for u, v in G.edges())
    multipla = any(G.number_of_edges(u, v) > 1 for u, v in G.edges()) if multigrafo else False

    if dirigido and laco:
        return 31
    elif dirigido and multipla:
        return 21
    elif dirigido:
        return 1
    elif laco:
        return 30
    elif multipla:
        return 20
    else:
        return 0
