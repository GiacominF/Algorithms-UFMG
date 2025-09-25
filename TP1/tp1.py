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