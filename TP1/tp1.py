import heapq
import sys

linha_inicial_str = sys.stdin.readline()
partes = linha_inicial_str.split()

num_regioes = int(partes[0])
num_ruas = int(partes[1])

arestas = []
for i in range(num_ruas):
    linha_rua_str = sys.stdin.readline()
    partes_rua = linha_rua_str.split()

    regiao_u = int(partes_rua[0])
    regiao_v = int(partes_rua[1])
    comprimento_rua = int(partes_rua[2])

    indice_original = i + 1
    arestas.append((regiao_u, regiao_v, comprimento_rua, indice_original))


