import logging

def greedy_knapsack(itens, capacidade):
    logging.info("Iniciando algoritmo Guloso por Razão Valor/Peso")
    print(f"A iniciar o algoritmo guloso por razão...")

    itens_ordenados = sorted(
        itens,
        key=lambda item: item['valor'] / item['peso'],
        reverse=True
    )

    mochila = []
    peso_atual = 0
    valor_total = 0

    for item in itens_ordenados:
        if peso_atual + item['peso'] <= capacidade:
            mochila.append(item)
            peso_atual += item['peso']
            valor_total += item['valor']
            logging.info(f"Item adicionado: {item['id']}")
        else:
            logging.info(f"Item rejeitado: {item['id']}")

    logging.info(f"Valor final obtido: {valor_total}")

    return mochila, valor_total