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
                heapq.heappush(fila_prioridade, (nova_distancia, vizinho))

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
                heapq.heappush(fila_prioridade, (nova_distancia, vizinho))
                
    return distancias

def resolver_parte_2(grafo, num_regioes, lista_ruas):
    """ Encontra o índice de todas ruas que participam de pelo menos 1 menor caminho entre a região 1 e N

    Args:
        grafo (dict): O grafo da cidade no formato de lista de adjacência.
        num_regipes(int): Numero total de regiões
        lista_ruas(list): A lista original de todas as ruas

    Returns:
        list: Uma lista das ruas que pertencem à um caminho mínimo
    """

    #Calcular todas distâncias a partir do ínicio
    dist_do_inicio = calcular_distancias_minimas(grafo, 1)

    #Verificamos se N é alcançável. Se não for retornamos a lista vazia
    dist_total = dist_do_inicio.get(num_regioes)
    if dist_total is None:
        return []

    #Calcular todas distâncias até o fim, partindo de N
    dist_para_o_fim = calcular_distancias_minimas(grafo, num_regioes)

    #Verificar as ruas
    ruas_minimas = [] #Lista inicialmente vazia

    for regiao_u, regiao_v, peso, indice in lista_ruas:
        if dist_do_inicio.get(regiao_u, float('inf')) + peso + dist_para_o_fim.get(regiao_v, float('inf')) == dist_total:
            ruas_minimas.append(indice)
            continue

        if dist_do_inicio.get(regiao_v, float('inf')) + peso + dist_para_o_fim.get(regiao_u, float('inf')) == dist_total:
            ruas_minimas.append(indice)

    return ruas_minimas

if __name__ == "__main__":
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

    #Resolver e exibir parte 1:
    dist_parte_1 = resolver_parte_1(grafo, 1, num_regioes)
    print(f"Parte 1: {dist_parte_1}")
    
    #Resolver e exibir parte 2:
    indices_parte_2 = resolver_parte_2(grafo, num_regioes, lista_ruas)
    indices_ordenados = sorted(indices_parte_2)
    resultado_parte_2_str = ' '.join(map(str, indices_ordenados))
    print(f"Parte 2: {resultado_parte_2_str}")