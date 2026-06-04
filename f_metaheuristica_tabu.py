import logging

def metaheuristica_pesquisa_tabu(
    solucao_inicial_mochila,
    elementos_nao_colocados,
    capacidade_mochila,
    numero_iteracoes=50,
    tamanho_lista_tabu=5
):

    logging.info("A iniciar algoritmo metaheurístico de pesquisa tabu!")
    print("A iniciar algoritmo metaheurístico de pesquisa tabu!")

    solucao_atual = list(solucao_inicial_mochila)
    itens_fora_da_mochila = list(elementos_nao_colocados)

    peso_solucao_atual = sum(item['peso'] for item in solucao_atual)
    valor_solucao_atual = sum(item['valor'] for item in solucao_atual)

    melhor_solucao_global = list(solucao_atual)
    melhor_valor_global = valor_solucao_atual

    lista_tabu = []

    for numero_iteracao in range(numero_iteracoes):

        melhor_troca = None
        melhor_valor_vizinho = float('-inf')
        melhor_peso_vizinho = None

        # explorar vizinhança
        for indice_item_mochila in range(len(solucao_atual)):
            for indice_item_fora in range(len(itens_fora_da_mochila)):

                item_atual_mochila = solucao_atual[indice_item_mochila]
                item_candidato = itens_fora_da_mochila[indice_item_fora]

                # tabu (bloqueia entrada recente)
                if item_candidato['id'] in lista_tabu:
                    continue

                peso_apos_troca = peso_solucao_atual - item_atual_mochila['peso'] + item_candidato['peso']

                if peso_apos_troca > capacidade_mochila:
                    continue

                valor_apos_troca = valor_solucao_atual - item_atual_mochila['valor'] + item_candidato['valor']

                if valor_apos_troca > melhor_valor_vizinho:
                    melhor_valor_vizinho = valor_apos_troca
                    melhor_troca = (
                        indice_item_mochila,
                        indice_item_fora,
                        item_atual_mochila,
                        item_candidato
                    )
                    melhor_peso_vizinho = peso_apos_troca

        if melhor_troca is None:
            logging.warning(f"Iteração {numero_iteracao}: sem vizinhos viáveis")
            break

        indice_item_mochila, indice_item_fora, item_removido, item_adicionado = melhor_troca

        # aplicar troca
        solucao_atual[indice_item_mochila] = item_adicionado
        itens_fora_da_mochila[indice_item_fora] = item_removido

        peso_solucao_atual = melhor_peso_vizinho
        valor_solucao_atual = melhor_valor_vizinho

        # atualizar tabu (FIFO simples)
        lista_tabu.append(item_removido['id'])
        if len(lista_tabu) > tamanho_lista_tabu:
            lista_tabu.pop(0)

        # atualizar melhor global
        if valor_solucao_atual > melhor_valor_global:
            melhor_valor_global = valor_solucao_atual
            melhor_solucao_global = list(solucao_atual)
            logging.info(f"Iteração {numero_iteracao}: novo melhor global {melhor_valor_global}")

    print(f"Tabu Search terminou. Melhor valor: {melhor_valor_global}")
    return melhor_solucao_global, melhor_valor_global