#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import random
import math
import numpy as np
import time
if __package__:
    from .constants import (
        TIPOS_DIRIGIDOS, TIPOS_MULTIGRAFOS, TIPOS_PSEUDOGRAFOS,
        MAX_TENTATIVAS
    )
    from .exceptions import (
        ParametrosInvalidosError, TentativasExcedidasError,
        ArestasInsuficientesError, ComponentesInvalidasError
    )
    from .utils import tipoGrafo, compConexas
else:
    from constants import (
        TIPOS_DIRIGIDOS, TIPOS_MULTIGRAFOS, TIPOS_PSEUDOGRAFOS,
        MAX_TENTATIVAS
    )
    from exceptions import (
        ParametrosInvalidosError, TentativasExcedidasError,
        ArestasInsuficientesError, ComponentesInvalidasError
    )
    from utils import tipoGrafo, compConexas


def verificaAresta(tipo, numV, numC, fator=0):
    """Calcula os limites válidos de arestas para o grafo."""

    if tipo not in (0, 1, 20, 21, 30, 31):
        raise ParametrosInvalidosError(
            "Tipo de grafo inválido."
        )

    if numV < 1:
        raise ParametrosInvalidosError(
            "O número de vértices deve ser positivo."
        )

    if not 0 <= numC <= numV:
        raise ComponentesInvalidasError(
            "Número de componentes inválido."
        )

    minimo = numV - numC if numC > 0 else 0

    vertices_efetivos = (
        numV - numC + 1 if numC > 0 else numV
    )

    # Calcula os limites considerando a distribuição balanceada
    if fator == 2 and numC > 0:
        verticesComp = alocaVertices(numV, numC, fator)

        minArestas, maxArestas = calculaLimitesArestas(
            verticesComp, tipo
        )

        minimo = sum(minArestas)
        maximo = sum(maxArestas)

        if tipo in (20, 21):
            if not any(v >= 2 for v in verticesComp):
                raise ParametrosInvalidosError(
                    "Um multigrafo sem laços precisa de pelo menos "
                    "dois vértices na mesma componente."
                )

            minimo += 1

        elif tipo in (30, 31):
            minimo += 1

        return minimo, maximo

    if tipo == 0:
        return minimo, (
            vertices_efetivos * (vertices_efetivos - 1) // 2
        )

    elif tipo == 1:
        return minimo, (
            vertices_efetivos * (vertices_efetivos - 1)
        )

    elif tipo in (20, 21):
        if vertices_efetivos < 2:
            raise ParametrosInvalidosError(
                "Um multigrafo sem laços precisa de pelo menos "
                "dois vértices na mesma componente."
            )

        return max(2, minimo + 1), math.inf

    else:
        return minimo + 1, math.inf


def alocaVertices(numV, numC, fator):
    """
    Aloca vértices para componentes conexas baseado na estratégia especificada.
    
    Estratégias de alocação:
    - fator = 0: Aleatório - Distribuição uniforme aleatória
    - fator = 1: Parcialmente Balanceado - Distribuição semi-aleatória
    - fator = 2: Balanceado - Distribuição o mais uniforme possível
    
    Args:
        numV (int): Número total de vértices
        numC (int): Número de componentes conexas
        fator (int): Estratégia de alocação (0, 1, ou 2)
    
    Returns:
        list: Lista com número de vértices por componente
        
    Example:
        >>> alocaVertices(10, 3, 2)
        [4, 3, 3]  # Distribuição balanceada
        >>> alocaVertices(10, 3, 0)
        [3, 4, 3]  # Distribuição aleatória
    """
    verticesComp = [0] * numC
    
    if fator == 2:
        resto = numV % numC
        vert = numV // numC

        verticesComp = [
            vert + (1 if i < resto else 0)
            for i in range(numC)
        ]
    else:  # Aleatório (fator=0) ou Parcialmente Balanceado (fator=1)
        for _ in range(numV):
            component = random.randint(0, numC - 1)
            verticesComp[component] += 1
    
    return verticesComp


def calculaLimitesArestas(verticesComp, tipo):
    """Calcula limites mínimo e máximo de arestas para cada componente."""
    minArestas = [0] * len(verticesComp)
    maxArestas = [0] * len(verticesComp)

    for i, numVertices in enumerate(verticesComp):
        minArestas[i] = numVertices - 1

        if tipo == 0:
            maxArestas[i] = numVertices * (numVertices - 1) // 2

        elif tipo == 1:
            maxArestas[i] = numVertices * (numVertices - 1)

        elif tipo in (20, 21):
            maxArestas[i] = 0 if numVertices == 1 else math.inf

        elif tipo in (30, 31):
            maxArestas[i] = math.inf

    return minArestas, maxArestas


def alocaArestasBalanceado(numA, numC, minArestas, maxArestas):
    """Aloca arestas de forma balanceada entre componentes."""

    if numA < sum(minArestas) or numA > sum(maxArestas):
        raise ArestasInsuficientesError(
            "Não é possível distribuir o número de arestas solicitado."
        )

    arestasComp = minArestas.copy()
    restantes = numA - sum(arestasComp)

    while restantes > 0:
        candidatos = [
            i for i in range(numC)
            if arestasComp[i] < maxArestas[i]
        ]

        if not candidatos:
            raise ArestasInsuficientesError(
                "Não foi possível distribuir todas as arestas."
            )

        i = min(candidatos, key=lambda j: arestasComp[j])

        arestasComp[i] += 1
        restantes -= 1

    return arestasComp

def alocaArestasAleatorio(numA, numC, minArestas, maxArestas):
    """Aloca arestas de forma aleatória entre componentes."""
    arestasComp = [0] * numC
    arestasRestantes = numA

    if numA < sum(minArestas) or numA > sum(maxArestas):
        return None

    for i in range(numC):
        min_possivel = max(
            minArestas[i],
            arestasRestantes - sum(maxArestas[i + 1:])
        )

        max_possivel = min(
            maxArestas[i],
            arestasRestantes - sum(minArestas[i + 1:])
        )

        if min_possivel > max_possivel:
            return None

        arestasComp[i] = random.randint(
            int(min_possivel),
            int(max_possivel)
        )

        arestasRestantes -= arestasComp[i]

    return arestasComp


def constroiComponentes(verticesComp, arestasComp, tipo, numV):
    """Constrói as componentes do grafo."""
    numC = len(verticesComp)
    
    # Calcula tamanhos acumulados
    tam = [0] * (numC + 1)
    for j in range(1, numC):
        tam[j] = tam[j - 1] + verticesComp[j - 1]
    tam[numC] = numV
    
    # Constrói matriz de adjacência
    matriz = np.array([[0] * numV for _ in range(numV)])
    arestas = []
    tem_laco = False
    tem_multipla = False
    
    for i in range(numC):
        # Lista de vértices da componente atual
        vertices = list(range(tam[i], tam[i + 1]))
        random.shuffle(vertices)
        
        # Conecta vértices da componente
        for j in range(len(vertices) - 1):
            u, v = vertices[j], vertices[j + 1]
            if tipo in [0, 20, 30]:  # Grafo não dirigido
                arestas.append((u, v))
                if tipo == 0:  # Simples: máximo 1 aresta
                    matriz[u][v] = 1
                    matriz[v][u] = 1
                else:  # Multigrafo/Pseudografo: pode ter múltiplas
                    matriz[u][v] += 1

                    if u != v:
                        matriz[v][u] += 1
            else:  # Grafo dirigido
                arestas.append((u, v))
                if tipo == 1:  # Digrafo: máximo 1 aresta
                    matriz[u][v] = 1
                else:  # Multigrafo-Dirigido/Pseudografo-Dirigido: pode ter múltiplas
                    matriz[u][v] += 1
        
        # Adiciona arestas extras se necessário
        arestas_necessarias = arestasComp[i] - (len(vertices) - 1)
        tentativas_aresta = 0
        arestas_adicionadas = 0
        
        # Garante as características especiais do tipo de grafo
        if arestas_necessarias > 0:

            if tipo in TIPOS_PSEUDOGRAFOS and not tem_laco:
                u = random.choice(vertices)

                arestas.append((u, u))
                matriz[u][u] += 1

                arestas_necessarias -= 1
                tem_laco = True

            elif tipo in (20, 21) and not tem_multipla:
                if len(vertices) >= 2:
                    u, v = vertices[0], vertices[1]

                    if tipo == 20:
                        arestas.append((min(u, v), max(u, v)))
                        matriz[u][v] += 1
                        matriz[v][u] += 1
                    else:
                        arestas.append((u, v))
                        matriz[u][v] += 1

                    arestas_necessarias -= 1
                    tem_multipla = True
        
        # Limite proporcional ao número de arestas necessárias
        limite_tentativas = MAX_TENTATIVAS * max(1, arestas_necessarias)
        while arestas_adicionadas < arestas_necessarias and tentativas_aresta < limite_tentativas:
            u = random.choice(vertices)
            v = random.choice(vertices)
            tentativas_aresta += 1
            
            # Verifica se a aresta é válida
            if u != v or tipo in TIPOS_PSEUDOGRAFOS:
                if tipo in [0, 20, 30]:  # Grafo não dirigido
                    # Para grafos simples, verifica se a aresta já existe
                    if tipo == 0 and matriz[u][v] > 0:
                        continue  # Aresta já existe, tenta outra
                    
                    arestas.append((min(u, v), max(u, v)))
                    if tipo == 0:  # Simples: máximo 1 aresta
                        matriz[u][v] = 1
                        matriz[v][u] = 1
                    else:  # Multigrafo/Pseudografo: pode ter múltiplas
                        matriz[u][v] += 1
                        matriz[v][u] += 1
                    arestas_adicionadas += 1
                else:  # Grafo dirigido
                    # Para digrafos, verifica se a aresta já existe
                    if tipo == 1 and matriz[u][v] > 0:
                        continue  # Aresta já existe, tenta outra
                    
                    arestas.append((u, v))
                    if tipo == 1:  # Digrafo: máximo 1 aresta
                        matriz[u][v] = 1
                    else:  # Multigrafo-Dirigido/Pseudografo-Dirigido: pode ter múltiplas
                        matriz[u][v] += 1
                    arestas_adicionadas += 1
    
    # Verifica as características especiais sem adicionar novas arestas
    if tipo in TIPOS_PSEUDOGRAFOS:
        if not tem_laco:
            raise ArestasInsuficientesError(
                "Não foi possível gerar um pseudografo com laços."
            )

    if tipo in (20, 21):
        if not tem_multipla:
            raise ArestasInsuficientesError(
                "Não foi possível gerar um multigrafo com arestas paralelas."
            )

    return arestas
        
    
def contaComponentes(numV, arestas):
    pais = list(range(numV))

    def raiz(v):
        while pais[v] != v:
            pais[v] = pais[pais[v]]
            v = pais[v]
        return v

    componentes = numV

    for u, v in arestas:
        ru, rv = raiz(u), raiz(v)

        if ru != rv:
            pais[ru] = rv
            componentes -= 1

    return componentes

def geraComponente(tipo, numV, numA, numC, fator):
    """
    Gera um grafo com múltiplas componentes conexas.
    
    Esta função implementa o algoritmo principal de geração de grafos com componentes
    conexas. Utiliza uma abordagem de tentativa e erro com validação rigorosa.
    
    Algoritmo:
    1. Aloca vértices para componentes baseado na estratégia
    2. Calcula limites válidos de arestas para cada componente
    3. Aloca arestas respeitando os limites calculados
    4. Constrói as componentes usando stub matching
    5. Repete em caso de falha até MAX_TENTATIVAS
    
    Args:
        tipo (int): Tipo do grafo (0, 1, 20, 21, 30, 31)
        numV (int): Número total de vértices
        numA (int): Número total de arestas
        numC (int): Número de componentes conexas
        fator (int): Estratégia de alocação (0=aleatório, 1=parcial, 2=balanceado)
    
    Returns:
        list: Lista de tuplas (u, v) representando as arestas do grafo
        
    Raises:
        TentativasExcedidasError: Se não conseguir gerar após MAX_TENTATIVAS
        ArestasInsuficientesError: Se parâmetros de arestas são inválidos
        ComponentesInvalidasError: Se configuração de componentes é inválida
        
    Example:
        >>> geraComponente(0, 10, 15, 2, 2)
        [(0, 1), (1, 2), (2, 3), (4, 5), ...]  # Grafo simples com 2 componentes
    """
    tentativas = 0
    
    while tentativas < MAX_TENTATIVAS:
        # Passo 1: Aloca vértices para componentes baseado na estratégia
        verticesComp = alocaVertices(numV, numC, fator)
        if not all(verticesComp):  # Valida se todas as componentes têm vértices
            tentativas += 1
            continue
        
        # Passo 2: Calcula limites válidos de arestas para cada componente
        minArestas, maxArestas = calculaLimitesArestas(verticesComp, tipo)
        
        # Passo 3: Aloca arestas respeitando os limites calculados
        if fator == 2:  # Balanceado: distribuição uniforme
            try:
                arestasComp = alocaArestasBalanceado(numA, numC, minArestas, maxArestas)
            except ArestasInsuficientesError:
                tentativas += 1
                continue
        else:  # Aleatório ou Parcialmente Balanceado
            arestasComp = alocaArestasAleatorio(numA, numC, minArestas, maxArestas)
            if arestasComp is None:  # Falha na alocação
                tentativas += 1
                continue
        
        # Passo 4: Ordena se parcialmente balanceado para consistência
        if fator == 1:
            componentes = sorted(zip(verticesComp, arestasComp))

            verticesComp = [v for v, a in componentes]
            arestasComp = [a for v, a in componentes]
        
        # Passo 5: Constrói as componentes usando stub matching
        try:
            arestas = constroiComponentes(verticesComp, arestasComp, tipo, numV)
            # Validação: verifica se número de arestas geradas corresponde ao solicitado
            if len(arestas) != numA or contaComponentes(numV, arestas) != numC:
                tentativas += 1
                continue
            return arestas
        except Exception:  # Falha na construção
            tentativas += 1
            continue
    
    return None


def geraGrafoSimples(numV, numA):
    """Gera grafo simples com otimização para grafos densos."""
    max_arestas = numV * (numV - 1) // 2
    if numA > max_arestas:
        raise ArestasInsuficientesError(
            "Número de arestas excede o máximo permitido para um grafo simples."
        )
    
    # Para grafos muito densos (>80% da densidade máxima), usa algoritmo determinístico
    densidade = numA / max_arestas if max_arestas > 0 else 0
    if densidade > 0.8:
        # Algoritmo determinístico para grafos densos (evita travamentos)
        arestas = []
        for u in range(numV):
            for v in range(u + 1, numV):
                if len(arestas) >= numA:
                    break
                arestas.append((u, v))
            if len(arestas) >= numA:
                break
        return arestas[:numA]
    
    # Algoritmo aleatório para grafos esparsos (comportamento normal)
    arestas_set = set()
    tentativas = 0
    limite = MAX_TENTATIVAS * max(1, numA)
    while len(arestas_set) < numA and tentativas < limite:
        u = random.randint(0, numV - 1)
        v = random.randint(0, numV - 1)
        tentativas += 1
        if u != v:
            aresta = (u, v) if u < v else (v, u)
            if aresta not in arestas_set:
                arestas_set.add(aresta)
    
    return list(arestas_set)


def geraGrafoDirigido(numV, numA):
    """Gera grafo dirigido."""
    if numA > numV * (numV - 1):
        raise ArestasInsuficientesError(
            "Número de arestas excede o máximo permitido para um digrafo."
        )
    
    arestas_set = set()
    tentativas = 0
    limite = MAX_TENTATIVAS * max(1, numA)
    while len(arestas_set) < numA and tentativas < limite:
        u = random.randint(0, numV - 1)
        v = random.randint(0, numV - 1)
        tentativas += 1
        if u != v:
            aresta = (u, v)
            if aresta not in arestas_set:
                arestas_set.add(aresta)
    
    return list(arestas_set)

def geraMultigrafo(numV, numA, dirigido=False):
    """Gera multigrafo simples ou dirigido."""
    arestas = []

    # Gera numA - 1 arestas
    while len(arestas) < numA - 1:
        u = random.randint(0, numV - 1)
        v = random.randint(0, numV - 1)

        if u != v:
            if dirigido:
                aresta = (u, v)
            else:
                aresta = (min(u, v), max(u, v))

            arestas.append(aresta)

    # Adiciona uma aresta paralela, garantindo
    # a característica de multigrafo
    arestas.append(random.choice(arestas))

    return arestas

    # Garante pelo menos uma aresta múltipla
    if len(set(arestas)) == len(arestas):
        aresta_existente = random.choice(arestas)
        arestas.append(aresta_existente)

    # Completa a quantidade de arestas solicitada
    while len(arestas) < numA:
        u = random.randint(0, numV - 1)
        v = random.randint(0, numV - 1)

        if u != v:
            if dirigido:
                aresta = (u, v)
            else:
                aresta = (min(u, v), max(u, v))

            arestas.append(aresta)

def geraPseudografo(numV, numA, dirigido=False):
    """Gera pseudografo simples ou dirigido."""
    arestas = []
    loop = False

    # Gera as primeiras numA - 1 arestas
    while len(arestas) < numA - 1:
        u = random.randint(0, numV - 1)
        v = random.randint(0, numV - 1)

        if dirigido:
            aresta = (u, v)
        else:
            aresta = (min(u, v), max(u, v))

        arestas.append(aresta)

        if u == v:
            loop = True

    # Garante que há pelo menos um laço
    if not loop:
        u = random.randint(0, numV - 1)
        arestas.append((u, u))

    # Completa a quantidade de arestas solicitada
    while len(arestas) < numA:
        u = random.randint(0, numV - 1)
        v = random.randint(0, numV - 1)

        if dirigido:
            aresta = (u, v)
        else:
            aresta = (min(u, v), max(u, v))

        arestas.append(aresta)

    return arestas


def geraDataset(tipo, numV, numA, seed, n, numC, fator, medir_tempo=False):
    """Função principal para gerar datasets de grafos."""
    random.seed(seed)
    datasets = []
    
    if numC >= 1:
        # Geração com múltiplas componentes
        tentativas = 0
        while len(datasets) != n and tentativas < MAX_TENTATIVAS:
            tentativas += 1
            t0 = time.perf_counter()
            grafo = geraComponente(tipo, numV, numA, numC, fator)
            if grafo is not None:
                tempo_s = time.perf_counter() - t0
                if medir_tempo:
                    datasets.append((sorted(list(grafo)), tempo_s))
                else:
                    datasets.append(sorted(list(grafo)))
                tentativas = 0
            else:
                continue
        
        if tentativas >= MAX_TENTATIVAS:
            raise TentativasExcedidasError(
                "Número máximo de tentativas atingido. Considere alterar parâmetros."
            )
    else:
        # Geração de grafo conexo
        for _ in range(n):
            if tipo == 0:
                t0 = time.perf_counter()
                arestas = geraGrafoSimples(numV, numA)
            elif tipo == 1:
                t0 = time.perf_counter()
                arestas = geraGrafoDirigido(numV, numA)
            elif tipo == 20:
                t0 = time.perf_counter()
                arestas = geraMultigrafo(numV, numA, dirigido=False)
            elif tipo == 21:
                t0 = time.perf_counter()
                arestas = geraMultigrafo(numV, numA, dirigido=True)
            elif tipo == 30:
                t0 = time.perf_counter()
                arestas = geraPseudografo(numV, numA, dirigido=False)
            elif tipo == 31:
                t0 = time.perf_counter()
                arestas = geraPseudografo(numV, numA, dirigido=True)
            else:
                raise ParametrosInvalidosError(f"Tipo de grafo inválido: {tipo}")
            
            tempo_s = time.perf_counter() - t0
            if medir_tempo:
                datasets.append((sorted(list(arestas)), tempo_s))
            else:
                datasets.append(sorted(list(arestas)))
    
    return datasets