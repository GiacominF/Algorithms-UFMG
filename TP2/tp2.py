#!/usr/bin/env python3

import sys
import math

def resolver_parte_1(qtd_pilhas, blocos):
    """ Retorna a solução da primeira parte usando outras funções auxiliares e lógica gulosa.

    Args:
        qtd_pilhas(int): O número de pilhas N.
        blocos(list): Uma lista da quantidade de blocos Bi em cada pilha.

    Returns: 
        altura_maxima(int): A altura máxima do triângulo isoscéles pedido.
    """

    #Calcular as duas rampas (Não sabemos para qual lado o triângulo está deslocado)
    rampa_esq = calcular_rampa_esquerda(qtd_pilhas, blocos)
    rampa_dir = calcular_rampa_direita(qtd_pilhas, blocos)

    altura_max = 0 #Inicializa altura como a menor possível
    for i in range(qtd_pilhas):
        altura_pilha_i = min(rampa_esq[i], rampa_dir[i]) #Verifica o limite superior para altura (a menor das duas)

        if altura_pilha_i > altura_max: #Se a nova altura é maior, atualiza
            altura_max = altura_pilha_i

    return altura_max

def calcular_rampa_esquerda(qtd_pilhas, blocos):
    """ Nos diz qual é a altura máxima de um triângulo que a rampa da esquerda (subindo 1, 2, 3...) permite ter como pico na pilha i.

    Args:
        qtd_pilhas(int): O número de pilhas N.
        blocos(list): Uma lista da quantidade de blocos Bi em cada pilha.

    Returns: 
        rampa_esq(list): A rampa construída.
    """
    rampa_esq = [0] * qtd_pilhas #Inicializar rampa vazia

    rampa_esq[0] = 1 #Extremidade
    for i in range (1, qtd_pilhas):
        rampa_esq[i] = min(rampa_esq[i-1] + 1, blocos[i]) #O menor valor é um limite superior

    return rampa_esq

def calcular_rampa_direita(qtd_pilhas, blocos):
    """ Nos diz qual é a altura máxima de um triângulo que a rampa da direita (subindo 1, 2, 3...) permite ter como pico na pilha i.

    Args:
        qtd_pilhas(int): O número de pilhas N.
        blocos(list): Uma lista da quantidade de blocos Bi em cada pilha.

    Returns: 
        rampa_dir(list): A rampa construída.
    """
    rampa_dir = [0] * qtd_pilhas #Inicializar rampa vazia

    rampa_dir[qtd_pilhas - 1] = 1 #Extremidade
    for i in range (qtd_pilhas -2, -1, -1):
        rampa_dir[i] = min(rampa_dir[i+1] + 1, blocos[i]) #O menor valor é um limite superior

    return rampa_dir

def resolver_parte_2(arvores):
    """ Retorna a solução da primeira parte usando outras funções auxiliares e lógica de divisão e conquista.

    Args:
        arvores(dict): Dicionário de pontos, contendo a coordenada como chave e índice da árvore como atributo

    Returns: 
        menor_perimetro(int): O menor perímetro possível para se formar com 3 árvores
        indices(tuple): A tripla de índices correspondente ao menor perímetro
    """

    #Pré ordenar os eixos X e Y
    arvores_ordenadas_x = sorted(list(arvores))
    arvores_ordenadas_y = sorted(list(arvores), key=lambda ponto: ponto[0][1])

    menor_perimetro, indices = perimetro_minimo_rec(arvores_ordenadas_x, arvores_ordenadas_y)

    return menor_perimetro, indices
 
def perimetro_minimo_rec (arvores_ordenadas_x, arvores_ordenadas_y):
    """ Calcula com o paradigma de divisão e conquista os dados requisitados na parte 2.

    Args:
        arvores_ordenadas_x(dict): Dicionário das árvores ordenadas pela coordenada x
        arvores_ordenadas_y(dict): Dicionário das árvores ordenadas pela coordenada y

    Returns: 
        menor_perimetro(int): O menor perímetro possível para se formar com 3 árvores
        indices(tuple): A tripla de índices correspondente ao menor perímetro
    """

    #Caso base (5 não da para dividir em duas metades de pelo menos 3 árvores)
    if len(arvores_ordenadas_x) <= 5:

        #Inicializar valores como os maiores possíveis (infinito)
        menor_perimetro = float('inf')
        indices_menor = (float('inf'), float('inf'), float('inf'))

        #Testar todas combinações de perímetro 
        for i in range(len(arvores_ordenadas_x)):
            for j in range (i + 1, len(arvores_ordenadas_x)):
                for k in range (j + 1, len(arvores_ordenadas_x)):

                    p1, idx1 = arvores_ordenadas_x[i]
                    p2, idx2 = arvores_ordenadas_x[j]
                    p3, idx3 = arvores_ordenadas_x[k]

                    perimetro_atual = calcular_perimetro(p1, p2, p3)
                    indices_atuais = tuple(sorted([idx1, idx2, idx3]))

                    #Atualizar os valores quando achar o menor perímetro ou menor tripla
                    if (perimetro_atual < menor_perimetro or (perimetro_atual == menor_perimetro and indices_atuais < indices_menor)):
                        menor_perimetro = perimetro_atual
                        indices_menor = indices_atuais

        return menor_perimetro, indices_menor
    
    #Caso recursivo:
    #Dividir
    meio = len(arvores_ordenadas_x) // 2
    
    #Dividir nas duas metades x
    Hx_L = arvores_ordenadas_x[:meio]
    Hx_R = arvores_ordenadas_x[meio:]
    valor_mediana = Hx_R[0][0][0]

    #Dividimos y ordenados da esquerda da mediana e da direita para recursão
    ordenadas_y_L = []
    ordenadas_y_R = []

    for arvore in arvores_ordenadas_y:
        if arvore[0][0] < valor_mediana:
            ordenadas_y_L.append(arvore)
        else:
            ordenadas_y_R.append(arvore)

    #Conquistar
    #Calculamos recursivamente o menor perímetro das duas metades, estipulando um delta para cada
    delta_L, indices_L = perimetro_minimo_rec(Hx_L, ordenadas_y_L)
    delta_R, indices_R = perimetro_minimo_rec(Hx_R, ordenadas_y_R)

    #Combinar
    #O delta_min geral tem que ser o mínino entre o da esquerda e o da direita por enquanto
    if (delta_L < delta_R or (delta_L == delta_R and indices_L < indices_R)): #Caso esquerda ser mínimo
        delta_min = delta_L
        indices_menor = indices_L
    
    else: #Caso direita ser mínimo
        delta_min = delta_R
        indices_menor = indices_R

    #Estipulamos um filtro de pontos
    #Se ponto está a mais de delta_min / 2 de distância horizontal da mediana, não serve para um triângulo de perímetro mínimo
    limite_faixa = delta_min / 2.0

    #O filtro vertical é dinâmico, então temos que iterar sobre ele para escolher todos valores de y que estão dentro
    faixa_ordenada_y = []

    for arvore in arvores_ordenadas_y:
        if abs(arvore[0][0] - valor_mediana) < limite_faixa: #Verifica se a árvore está dentro da faixa especificada
            faixa_ordenada_y.append(arvore)

    #Estipulamos uma quantidade constante de vizinhos
    k_vizinhos = 15

    #Repetimos a lógica do caso base, mas agora com um teto de 15 vizinhos (constante)
    for i in range(len(faixa_ordenada_y)):
        for j in range(i + 1, min(i + k_vizinhos, len(faixa_ordenada_y))):
            for k in range(j + 1, min(i + k_vizinhos, len(faixa_ordenada_y))):
            
                #Testamos todas combinações dos pontos na faixa
                p1, idx1 = faixa_ordenada_y[i]
                p2, idx2 = faixa_ordenada_y[j]
                p3, idx3 = faixa_ordenada_y[k]
    
                perimetro_atual = calcular_perimetro(p1, p2, p3)
                indices_atuais = tuple(sorted([idx1, idx2, idx3]))

                #Se acharmos um perímetro menor, atualizamos
                if (perimetro_atual < delta_min or (perimetro_atual == delta_min and indices_atuais < indices_menor)):
                    delta_min = perimetro_atual
                    indices_menor = indices_atuais

    return delta_min, indices_menor

def calcular_distancia(p1, p2):
    """
    Calcula a distância Euclidiana entre dois pontos (tuplas (x, y)).
    """

    dist_x = p2[0] - p1[0]
    dist_y = p2[1] - p1[1]

    return math.sqrt((dist_x ** 2) + (dist_y ** 2))

def calcular_perimetro(p1, p2, p3):
    """
    Calcula o perímetro de um triângulo formado por três pontos.
    """

    d1 = calcular_distancia(p1, p2)
    d2 = calcular_distancia(p2, p3)
    d3 = calcular_distancia(p3, p1)

    perimetro = d1 + d2 + d3

    return perimetro

if __name__ == "__main__":

    #Leitura das informações
    qtd_pilhas_str = sys.stdin.readline()
    qtd_pilhas = int(qtd_pilhas_str.strip())

    blocos_pilha_str = sys.stdin.readline()
    blocos_string = blocos_pilha_str.split()

    blocos = []

    for i in blocos_string:
        blocos.append(int(i))

    qtd_arvores_str = sys.stdin.readline()
    qtd_arvores = int(qtd_arvores_str.strip())

    arvores = []

    for i in range(qtd_arvores):
        coordenadas_arvore_str = sys.stdin.readline()
        coord_arvore = coordenadas_arvore_str.split()

        x = int(coord_arvore[0])
        y = int(coord_arvore[1])

        arvores.append(((x,y), i + 1)) #Insere a coordenada e índices no dicionário de árvores

    #Parte 1:
    altura_max_triangulo = resolver_parte_1(qtd_pilhas, blocos)
    print(f"Parte 1: {altura_max_triangulo}")

    #Parte 2:
    menor_perimetro, indices = resolver_parte_2(arvores)
    idx1, idx2, idx3 = indices
    print(f"Parte 2: {menor_perimetro:.4f} {idx1} {idx2} {idx3}")