import logging

def greedy_value(itens, capacidade):
    logging.info("Iniciando algoritmo Guloso por Valor Absoluto")
    print(f"A iniciar o algoritmo guloso por valor...")

    itens_ordenados = sorted(
        itens,
        key=lambda item: item['valor'],
        reverse=True
    )

    mochila = []
    peso_total = 0
    valor_total = 0

    for item in itens_ordenados:
        if peso_total + item['peso'] <= capacidade:
            mochila.append(item)
            peso_total += item['peso']
            valor_total += item['valor']
            logging.info(f"Item adicionado: {item['id']}")
        else:
            logging.info(f"Item rejeitado: {item['id']}")

    return mochila, valor_total