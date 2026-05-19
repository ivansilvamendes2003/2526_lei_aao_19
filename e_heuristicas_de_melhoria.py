import logging

# Definição de heurística de melhoria por pesquisa local de inserção
def heuristica_de_melhoria_insercao (conteudo_atual_da_mochila, elementos_nao_colocados, capacidade_da_mochila):
    logging.info("A iniciar algoritmo melhorado de inserçao de elementos!")
    print("A iniciar algoritmo melhorado de inserçao de elementos!")

    nova_solucao_da_mochila = list(conteudo_atual_da_mochila)  # Guardar os valores antes de modificar
    elementos_fora_da_mochila = list(elementos_nao_colocados)  # Criar lista de valores nao colocados

    peso_depois_da_melhora = sum(elemento['peso'] for elemento in nova_solucao_da_mochila)
    valor_depois_da_melhora = sum(elemento['valor'] for elemento in nova_solucao_da_mochila)

    ha_melhoria = True  # Permite o início de ciclo while enquanto for verdade

    while ha_melhoria:
        ha_melhoria = False  # Termina o ciclo assim que a condição deixe de ser verdadeira

        for elemento_de_fora in elementos_fora_da_mochila:

            # Verificar se o elemento cabe na mochila sem alterar nada
            if peso_depois_da_melhora + elemento_de_fora['peso'] <= capacidade_da_mochila:

                nova_solucao_da_mochila.append(elemento_de_fora)
                peso_depois_da_melhora += elemento_de_fora['peso']
                valor_depois_da_melhora += elemento_de_fora['valor']
                elementos_fora_da_mochila.remove(elemento_de_fora)

                logging.info(f"O elemento: {elemento_de_fora['id']} foi adicionado no espaço existente da mochila com sucesso.")
                ha_melhoria = True
                break  # Reinicia o ciclo

        if ha_melhoria:
            break

    return nova_solucao_da_mochila, valor_depois_da_melhora


# Definição de heurística de melhoria por pesquisa local de troca
def heuristica_de_melhoria_troca (conteudo_atual_da_mochila, elementos_nao_colocados, capacidade_da_mochila):
    logging.info("A iniciar algoritmo melhorado de troca de elementos!")
    print("A iniciar algoritmo melhorado de troca de elementos!")

    nova_solucao_da_mochila = list(conteudo_atual_da_mochila)  # Guardar os valores antes de modificar
    elementos_fora_da_mochila = list(elementos_nao_colocados)  # Criar lista de valores nao colocados

    peso_depois_da_melhora = sum(elemento['peso'] for elemento in nova_solucao_da_mochila)
    valor_depois_da_melhora = sum(elemento['valor'] for elemento in nova_solucao_da_mochila)

    troca_melhorou = True

    while troca_melhorou:
        troca_melhorou = False

        for i in range(len(nova_solucao_da_mochila)):   # Percorrer os elementos da mochila
            for j in range(len(elementos_fora_da_mochila)):     # Percorrer os elementos que nao estao na mochila

                elemento_dentro_da_mochila = nova_solucao_da_mochila[i]
                elemento_fora_da_mochila_atual = elementos_fora_da_mochila[j]

                novo_peso = peso_depois_da_melhora - elemento_dentro_da_mochila['peso'] + elemento_fora_da_mochila_atual['peso']
                novo_valor = valor_depois_da_melhora - elemento_dentro_da_mochila['valor'] + elemento_fora_da_mochila_atual['valor']

                if novo_peso <= capacidade_da_mochila and novo_valor > valor_depois_da_melhora:
                    # Efetuar a troca real nas posições certas
                    nova_solucao_da_mochila[i] = elemento_fora_da_mochila_atual
                    elementos_fora_da_mochila[j] = elemento_dentro_da_mochila

                    # Atualizar o estado global
                    peso_depois_da_melhora = novo_peso
                    valor_depois_da_melhora = novo_valor

                    logging.info(f"Foi realizada uma troca nos elementos da mochila binária!")
                    logging.info(f"Foi retirado o elemento : {elemento_dentro_da_mochila['id']} | Entrou o elemento {elemento_fora_da_mochila_atual['id']}.")

                    troca_melhorou = True
                    break  # Atualiza dados apos sair

            if troca_melhorou:
                break  # Recomeca o ciclo while

    return nova_solucao_da_mochila, valor_depois_da_melhora