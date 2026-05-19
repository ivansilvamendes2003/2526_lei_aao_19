import logging

def metaheuristica_pesquisa_tabu (
    conteudo_atual_da_mochila,
    elementos_nao_colocados,
    capacidade_da_mochila,
    iteracoes=50,
    tabu_size=5
):

    logging.info("A iniciar algoritmo metaheurístico de pesquisa tabu!")
    print("A iniciar algoritmo metaheurístico de pesquisa tabu!")

    solucao_atual = list(conteudo_atual_da_mochila)
    fora = list(elementos_nao_colocados)

    peso_atual = sum(e['peso'] for e in solucao_atual)
    valor_atual = sum(e['valor'] for e in solucao_atual)

    melhor_solucao = list(solucao_atual)
    melhor_valor = valor_atual

    tabu_lista = []

    for k in range(iteracoes):

        melhor_vizinho = None
        melhor_valor_vizinho = float('-inf')
        melhor_peso_vizinho = None
        indices = None

        # explorar vizinhança
        for i in range(len(solucao_atual)):
            for j in range(len(fora)):

                dentro = solucao_atual[i]
                fora_item = fora[j]

                # tabu (bloqueia entrada recente)
                if fora_item['id'] in tabu_lista:
                    continue

                novo_peso = peso_atual - dentro['peso'] + fora_item['peso']

                if novo_peso > capacidade_da_mochila:
                    continue

                novo_valor = valor_atual - dentro['valor'] + fora_item['valor']

                if novo_valor > melhor_valor_vizinho:
                    melhor_valor_vizinho = novo_valor
                    melhor_vizinho = (i, j, dentro, fora_item)
                    melhor_peso_vizinho = novo_peso

        if melhor_vizinho is None:
            logging.warning(f"Iteração {k}: sem vizinhos viáveis")
            break

        i, j, sai, entra = melhor_vizinho

        # aplicar troca
        solucao_atual[i] = entra
        fora[j] = sai

        peso_atual = melhor_peso_vizinho
        valor_atual = melhor_valor_vizinho

        # atualizar tabu (FIFO simples)
        tabu_lista.append(sai['id'])
        if len(tabu_lista) > tabu_size:
            tabu_lista.pop(0)

        # atualizar melhor global
        if valor_atual > melhor_valor:
            melhor_valor = valor_atual
            melhor_solucao = list(solucao_atual)
            logging.info(f"Iteração {k}: novo melhor global {melhor_valor}")

    print(f"Tabu Search terminou. Melhor valor: {melhor_valor}")
    return melhor_solucao, melhor_valor