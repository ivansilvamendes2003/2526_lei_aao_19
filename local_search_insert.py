import logging


def local_search_insertion(itens_na_mochila, itens_fora, capacidade_total):
    logging.info("Iniciando Pesquisa Local por Inserção")

    solucao_final = list(itens_na_mochila)
    peso_atual = sum(item['peso'] for item in solucao_final)

    for item in itens_fora:
        if peso_atual + item['peso'] <= capacidade_total:
            solucao_final.append(item)
            peso_atual += item['peso']

            logging.info(
                f"Inserção realizada: {item['nome']}"
            )

    valor_total = sum(item['valor'] for item in solucao_final)

    return solucao_final, valor_total