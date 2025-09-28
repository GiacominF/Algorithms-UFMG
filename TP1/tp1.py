import heapq
import sys

def criar_grafo(num_regioes, lista_ruas):
    """ Cria a estrutura do grafo como lista de adjacência baseado na lista de ruas (arestas) e regiões(vértices).

    Args:
        num_regioes: O número de regiões N 
        arestas: Uma lista de tuplas, que representam ruas no formato (u, v, peso, indice)

    Returns: 
        dict: Um dicionário representando o grafo no formato de lista de adjacência
    """

    #Criação do dicionário de regiões vazio
    grafo = {i: [] for i in range (1, num_regioes + 1)}

    #Adiciona as arestas ligando os vértices correspondentes
    for regiao_u, regiao_v, comprimento_rua, indice_original in lista_ruas:
        grafo[regiao_u].append((regiao_v, comprimento_rua, indice_original))
        grafo[regiao_v].append((regiao_u, comprimento_rua, indice_original))

    return grafo

def resolver_parte_1(grafo, inicio, fim):
    """ Calcula a menor distância entre um nó de início e um de fim usando o algoritmo de Dijkstra.

    Args:
        grafo (dict): O grafo da cidade no formato de lista de adjacência.
        inicio (int): A região de partida (neste caso, 1).
        fim (int): A região de destino (neste caso, N).

    Returns:
        int: A menor distância entre o início e o fim.
    """

    distancias = {inicio: 0}
    fila_prioridade = [(0, inicio)]

    while fila_prioridade:
        distancia_atual, no_atual = heapq.heappop(fila_prioridade)

        if no_atual == fim:
            return distancia_atual
        
        if distancia_atual > distancias.get(no_atual, float('inf')):
            continue

        for vizinho, comprimento_rua, _ in grafo[no_atual]:
            nova_distancia = distancia_atual + comprimento_rua

            if nova_distancia < distancias.get(vizinho, float('inf')):
                distancias[vizinho] = nova_distancia
                heapq.heappop(fila_prioridade(nova_distancia, vizinho))

    return float('inf')

def calcular_distancias_minimas(grafo, inicio):
    """ Calcula a menor distância entre um nó de início para todos os outros nós usando o algoritmo de Dijkstra.

    Args:
        grafo (dict): O grafo da cidade no formato de lista de adjacência.
        inicio (int): A região de partida (neste caso, 1).

    Returns:
        dict: Um dicionário mapeando cada nó a sua menor distância do início
    """

    distancias = {inicio: 0}
    fila_prioridade = [(0, inicio)]

    while fila_prioridade:
        distancia_atual, no_atual = heapq.heappop(fila_prioridade)

        if distancia_atual > distancias.get(no_atual, float('inf')):
            continue

        for vizinho, comprimento_rua, _ in grafo[no_atual]:
            nova_distancia = distancia_atual + comprimento_rua

            if nova_distancia < distancias.get(vizinho, float('inf')):
                distancias[vizinho] = nova_distancia
                heapq.heappop(fila_prioridade(nova_distancia, vizinho))

    return distancias

#Leitura da primeira linha do arquivo
linha_inicial_str = sys.stdin.readline()
partes = linha_inicial_str.split()

num_regioes = int(partes[0])
num_ruas = int(partes[1])

lista_ruas = [] #Lista de tuplas
#Leitura das demais M linhas do arquivo (ruas)
for i in range(num_ruas):
    linha_rua_str = sys.stdin.readline()
    partes_rua = linha_rua_str.split()

    regiao_u = int(partes_rua[0])
    regiao_v = int(partes_rua[1])
    comprimento_rua = int(partes_rua[2])

    indice_original = i + 1
    lista_ruas.append((regiao_u, regiao_v, comprimento_rua, indice_original))

    grafo = criar_grafo(num_regioes, lista_ruas)
    dist_parte_1 = resolver_parte_1(grafo, 1, num_regioes)

    print(f"Parte 1: {dist_parte_1}")
