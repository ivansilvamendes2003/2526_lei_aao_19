import logging

# Definição de heurística de melhoria por pesquisa local de inserção
def heuristica_de_melhoria_insercao(conteudo_atual_da_mochila, elementos_nao_colocados, capacidade_mochila):
    logging.info("A iniciar algoritmo melhorado de inserçao de elementos!")
    print("A iniciar algoritmo melhorado de inserçao de elementos!")

    solucao_melhorada = list(conteudo_atual_da_mochila)  # Guardar os valores antes de modificar
    itens_fora_da_mochila = list(elementos_nao_colocados)  # Criar lista de valores nao colocados

    peso_solucao_melhorada = sum(item['peso'] for item in solucao_melhorada)
    valor_solucao_melhorada = sum(item['valor'] for item in solucao_melhorada)

    existe_melhoria = True  # Permite o início de ciclo while enquanto for verdade

    while existe_melhoria:
        existe_melhoria = False  # Termina o ciclo assim que a condição deixe de ser verdadeira

        for item_candidato in itens_fora_da_mochila:

            # Verificar se o elemento cabe na mochila sem alterar nada
            if peso_solucao_melhorada + item_candidato['peso'] <= capacidade_mochila:

                solucao_melhorada.append(item_candidato)
                peso_solucao_melhorada += item_candidato['peso']
                valor_solucao_melhorada += item_candidato['valor']
                itens_fora_da_mochila.remove(item_candidato)

                logging.info(f"O elemento: {item_candidato['id']} foi adicionado no espaço existente da mochila com sucesso.")
                existe_melhoria = True
                break  # Reinicia o ciclo

        if existe_melhoria:
            break

    return solucao_melhorada, valor_solucao_melhorada


# Definição de heurística de melhoria por pesquisa local de troca
def heuristica_de_melhoria_troca(conteudo_atual_da_mochila, elementos_nao_colocados, capacidade_mochila):
    logging.info("A iniciar algoritmo melhorado de troca de elementos!")
    print("A iniciar algoritmo melhorado de troca de elementos!")

    solucao_melhorada = list(conteudo_atual_da_mochila)  # Guardar os valores antes de modificar
    itens_fora_da_mochila = list(elementos_nao_colocados)  # Criar lista de valores nao colocados

    peso_solucao_melhorada = sum(item['peso'] for item in solucao_melhorada)
    valor_solucao_melhorada = sum(item['valor'] for item in solucao_melhorada)

    houve_troca_com_melhoria = True

    while houve_troca_com_melhoria:
        houve_troca_com_melhoria = False

        for indice_item_mochila in range(len(solucao_melhorada)):  # Percorrer os elementos da mochila
            for indice_item_fora in range(len(itens_fora_da_mochila)):  # Percorrer os elementos que nao estao na mochila

                item_removido = solucao_melhorada[indice_item_mochila]
                item_candidato = itens_fora_da_mochila[indice_item_fora]

                peso_apos_troca = peso_solucao_melhorada - item_removido['peso'] + item_candidato['peso']
                valor_apos_troca = valor_solucao_melhorada - item_removido['valor'] + item_candidato['valor']

                if peso_apos_troca <= capacidade_mochila and valor_apos_troca > valor_solucao_melhorada:
                    # Efetuar a troca real nas posições certas
                    solucao_melhorada[indice_item_mochila] = item_candidato
                    itens_fora_da_mochila[indice_item_fora] = item_removido

                    # Atualizar o estado global
                    peso_solucao_melhorada = peso_apos_troca
                    valor_solucao_melhorada = valor_apos_troca

                    logging.info(f"Foi realizada uma troca nos elementos da mochila binária!")
                    logging.info(f"Foi retirado o elemento : {item_removido['id']} | Entrou o elemento {item_candidato['id']}.")

                    houve_troca_com_melhoria = True
                    break  # Atualiza dados apos sair

            if houve_troca_com_melhoria:
                break  # Recomeca o ciclo while

    return solucao_melhorada, valor_solucao_melhorada