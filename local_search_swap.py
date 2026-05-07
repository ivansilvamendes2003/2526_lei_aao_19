import logging


def local_search_swap(itens_na_mochila, itens_fora, capacidade_total):
    logging.info("Iniciando Pesquisa Local por Troca (Swap)")

    solucao_atual = list(itens_na_mochila)
    fora_da_mochila = list(itens_fora)

    peso_atual = sum(item['peso'] for item in solucao_atual)
    valor_atual = sum(item['valor'] for item in solucao_atual)

    melhorou = True

    while melhorou:
        melhorou = False

        for i, item_dentro in enumerate(solucao_atual):
            for j, item_fora in enumerate(fora_da_mochila):

                novo_peso = (
                    peso_atual
                    - item_dentro['peso']
                    + item_fora['peso']
                )

                novo_valor = (
                    valor_atual
                    - item_dentro['valor']
                    + item_fora['valor']
                )

                if (
                    novo_peso <= capacidade_total
                    and novo_valor > valor_atual
                ):
                    solucao_atual[i] = item_fora
                    fora_da_mochila[j] = item_dentro

                    peso_atual = novo_peso
                    valor_atual = novo_valor

                    logging.info(
                        f"Troca realizada: Sai {item_dentro['nome']} | "
                        f"Entra {item_fora['nome']}"
                    )

                    melhorou = True
                    break

            if melhorou:
                break

    return solucao_atual, valor_atual
