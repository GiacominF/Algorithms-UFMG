#!/usr/bin/env python3

import sys

def gerar_mascaras(num_duendes, grafo_brigas):
    """ Converte o grafo de listas de adjacência para máscaras de bits e divide o problema.

    Args:
        num_duendes (int): O número total de duendes (N).
        grafo_brigas (dict): Dicionário onde a chave é o duende e o valor é um set de inimigos.

    Returns: 
        metade (int): O número de duendes na primeira metade (Lado A).
        adj_A (list[int]): Lista de máscaras representando as brigas internas do Lado A.
        adj_B (list[int]): Lista de máscaras representando as brigas internas do Lado B (índices normalizados de 0 a N/2).
        adj_cross (list[int]): Lista (indexada por A) das máscaras de inimigos que cada duende de A possui no Lado B.
    """

    #Divisão do problema para reduzir a complexidade (Problema NP-Difícil)
    metade = num_duendes // 2 

    adj_A = [0] * metade #Conflito interno dentro da primeira metade
    adj_B = [0] * (num_duendes - metade) #Conflito interno dentro da segunda metade
    adj_cross = [0] * metade #Conflito entre as duas metades

    for u in range(num_duendes):
        for v in grafo_brigas[u]:
            
            #Caso briga na primeira metade
            if u < metade and v < metade:
                adj_A[u] |= (1 << v)

            #Caso briga na segunda metade:
            elif u >= metade and v >= metade:
                #Ajsutamos os índices para começar de 0
                idx_u = u - metade
                idx_v = v - metade

                adj_B[idx_u] |= (1 << idx_v)

            #Caso de estarem em duas metades diferentes
            elif u < metade and v >= metade:
                idx_v = v - metade
                adj_cross[u] |= (1 << idx_v)

    return metade, adj_A, adj_B, adj_cross

def computar_melhor_subset(n_bits, adj):
    """ Calcula o Maior Conjunto Independente (MIS) para todas as máscaras possíveis de uma metade.

    Args:
        n_bits (int): O número de duendes nesta metade (tamanho do universo de bits).
        adj (list[int]): Lista de máscaras de adjacência (brigas) para esta metade.

    Returns: 
        dp (list[int]): Vetor onde dp[mask] é o tamanho numérico do maior time válido contido em 'mask'.
        best_mask (list[int]): Vetor onde best_mask[mask] é a máscara exata que representa esse melhor time.
    """

    #Criar o vetor todo vazio
    limite = 1 << n_bits
    dp = [0] * limite
    best_mask = [0] * limite

    #Iterar sobre todas combinações possíveis
    for mask in range(1, limite):
        bit_menos_significativo = mask & -mask
        #Removemos esse duende da máscara atual para reduzir o problema a um caso que já temos
        resto_grupo = mask ^ bit_menos_significativo

        #Se o grupo já era inválido, adicionar mais um duende não resolve
        if resto_grupo != 0 and dp[resto_grupo] == 0:
            dp[mask] = 0
            best_mask[mask] = 0
            continue
        
        #Recuperamos o índice do duende 
        duende_novo = bit_menos_significativo.bit_length() - 1
        
        tem_briga = (adj[duende_novo] & resto_grupo) != 0

        if not tem_briga: #Adicionamos o duende em caso de não existir briga, e o grupo anterior já ser válido
            dp[mask] = dp[resto_grupo] + 1
            best_mask[mask] = mask
        else:
            dp[mask] = 0
            best_mask[mask] = 0

    #Agora queremos saber se sub-equipes de equipes inválidas são válidas
    #Iteramos sobre todos duendes 
    for i in range(n_bits):
        bit_duende = (1 << i)

        for mask in range(limite):
            #Verificamos se o duende está presente na máscara
            if mask & bit_duende:
                #O removemos para avaliar sem ele
                mask_sem_ele = mask ^ bit_duende

                #Se a nota for melhor, a máscara herda a nota desse grupo melhor
                deve_atualizar = False
                if dp[mask_sem_ele] > dp[mask]:
                    deve_atualizar = True
                elif dp[mask_sem_ele] == dp[mask]:
                    if eh_lecoxigraficamente_menor(best_mask[mask_sem_ele], best_mask[mask]):
                        deve_atualizar = True

                if deve_atualizar:
                    dp[mask] = dp[mask_sem_ele]
                    best_mask[mask] = best_mask[mask_sem_ele]

    return dp, best_mask

def combinar_resultados(metade_A, adj_cross, dp_A, best_mask_A, dp_B, best_mask_B):
    """ Combina as soluções das duas metades para encontrar a solução global ótima.

    Args:
        metade_A (int): O número de duendes no Lado A.
        adj_cross (list[int]): As máscaras de restrição cruzada (quem de A odeia quem de B).
        dp_A (list[int]): Tabela de tamanhos do Lado A.
        best_mask_A (list[int]): Tabela de melhores máscaras do Lado A.
        dp_B (list[int]): Tabela de tamanhos do Lado B (usada como oráculo).
        best_mask_B (list[int]): Tabela de melhores máscaras do Lado B.

    Returns: 
        max_duendes (int): O tamanho total da maior equipe encontrada.
        mask_final_A (int): A máscara representando os duendes escolhidos na metade A.
        mask_final_B (int): A máscara representando os duendes escolhidos na metade B (índices 0 a N/2).
    """

    max_duendes = -1
    mask_final_A = 0
    mask_final_B = 0

    limite_A = 1 << metade_A
    
    #Calcular a máscara contendo todos duendes de B. será usado para inverter os bits probidos
    num_bits_B = len(dp_B).bit_length() - 1
    mascara_cheia_B = (1 << num_bits_B) - 1

    for mask_A in range(limite_A):
        #Verifica se não há brigas, ou se está vazia (Escolhemos apenas do lado B)
        if (dp_A[mask_A] > 0 or mask_A == 0) and (best_mask_A[mask_A] == mask_A):
            proibidos_em_B = 0
            temp = mask_A
            while temp: #Itera apenas pelos duendes escolhidos em mask_A, para achar inimigos do lado B
                bit_menos_significativo = temp & -temp
                idx = bit_menos_significativo.bit_length() - 1 #Recupera o índice do duende
                proibidos_em_B |= adj_cross[idx] #Acumula as restrições
                temp ^= bit_menos_significativo #Remove o bit processado para avançar para o próximo
            
            #Permitidos = Universo XOR proibidos
            permitidos_em_B = mascara_cheia_B ^ proibidos_em_B

            #Apenas consultamos o melhor subconjunto possível agora
            cand_mask_B = best_mask_B[permitidos_em_B]
            tamanho_B = dp_B[permitidos_em_B]

            tamanho_total = dp_A[mask_A] + dp_B[permitidos_em_B]

            #Procura de soluções melhores
            deve_atualizar = False
            if tamanho_total > max_duendes: #Se a equipe for maior, atualiza
                deve_atualizar = True
            elif tamanho_total == max_duendes:
                if eh_lecoxigraficamente_menor(mask_A, mask_final_A): #Se for igual, mas lecoxigraficamente menor atualiza
                    deve_atualizar = True

                elif mask_A == mask_final_A: #Se a parte A for idêntica, o desempate fica por conta do lado B.
                    if eh_lecoxigraficamente_menor(cand_mask_B, mask_final_B):
                        deve_atualizar = True

            if deve_atualizar: #Salvamos a máscara real retornada por B
                max_duendes = tamanho_total
                mask_final_A = mask_A
                mask_final_B = best_mask_B[permitidos_em_B]
    
    return max_duendes, mask_final_A, mask_final_B

def eh_lecoxigraficamente_menor(mask1, mask2):
    """ Verifica se a mask1 é lexicograficamente menor que a mask2.
    
    Compara os conjuntos de índices representados pelos bits. Um conjunto é menor
    se, na primeira posição onde diferem, ele possui o índice menor (bit de menor ordem).

    Args:
        mask1 (int): A primeira máscara de bits a ser comparada.
        mask2 (int): A segunda máscara de bits a ser comparada.

    Returns: 
        bool: True se mask1 for lexicograficamente menor que mask2, False caso contrário.
    """

    if mask1 == mask2: return False
    diff = mask1 ^ mask2 
    menor_bit_diferente = diff & -diff

    return (mask1 & menor_bit_diferente) != 0


if __name__ == "__main__":
    #Leitura de todo input de uma vez para evitar chamadas lentas
    input_data = sys.stdin.read().split()

    iterator = iter(input_data)

    num_duendes = int(next(iterator))
    num_brigas = int(next(iterator))

    #Definição do dicionário do grafo
    grafo_brigas = {i: set() for i in range(num_duendes)}

    #Criação do grafo (duendes com briga estão ligados por arestas)
    for i in range(num_brigas):
        duende_A = int(next(iterator))
        duende_B = int(next(iterator))

        grafo_brigas[duende_A].add(duende_B)
        grafo_brigas[duende_B].add(duende_A)

    #Chamada das funções auxiliares para o cálculo das informações
    metade, adj_A, adj_B, adj_cross = gerar_mascaras(num_duendes, grafo_brigas)

    dp_A, best_mask_A = computar_melhor_subset(metade, adj_A)
    dp_B, best_mask_B = computar_melhor_subset(len(adj_B), adj_B)

    total, mask_A, mask_B = combinar_resultados(metade, adj_cross, dp_A, best_mask_A, dp_B, best_mask_B)

    resultado = []
    for i in range(metade):
        if(mask_A >> i) & 1:
            resultado.append(i)
    
    for i in range(len(adj_B)):
        if(mask_B >> i) & 1:
            resultado.append(i + metade)

    resultado.sort()
    print(total)
    print(*(resultado))