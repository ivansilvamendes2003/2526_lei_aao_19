import logging

# Definicao de heuristica gulosa que agrupa por valor e peso

def heuristica_racio_peso(itens_disponiveis, capacidade_mochila):
    logging.info("A iniciar algoritmo guloso por razão de valor e peso de cada elemento escolhido!")
    print("A iniciar algoritmo guloso por razão de valor e peso de cada elemento escolhido!")

    itens_ordenados = sorted(itens_disponiveis, key=lambda item: item['valor'] / item['peso'], reverse=True)

    itens_na_mochila = []
    peso_atual_mochila = 0  # Estes valores iniciam o array da mochila, o peso e o valor, que vao ser acumulados abaixo
    valor_atual_mochila = 0

    for item in itens_ordenados:
        if peso_atual_mochila + item['peso'] <= capacidade_mochila:
            itens_na_mochila.append(item)
            peso_atual_mochila += item['peso']
            valor_atual_mochila += item['valor']
            logging.info(f"O elemento: {item['id']} foi adicionado a mochila.")
        else:
            logging.info(f"O elemento: {item['id']} ultrapassa requisitos.")

    logging.info(f"Valor final da mochila com heuristica por razão de valor e peso: {valor_atual_mochila}")

    return itens_na_mochila, valor_atual_mochila


# Definicao de heuristica gulosa por valor absoluto do item escolhido

def heuristica_valor_absoluto(itens_disponiveis, capacidade_mochila):
    logging.info("A iniciar algoritmo guloso por valor absoluto de cada elemento escolhido!")
    print("A iniciar algoritmo guloso por valor absoluto de cada elemento escolhido!")

    itens_ordenados = sorted(itens_disponiveis, key=lambda item: item['valor'], reverse=True)

    itens_na_mochila = []
    peso_atual_mochila = 0  # Estes valores iniciam o array da mochila, o peso e o valor, que vao ser acumulados abaixo
    valor_atual_mochila = 0

    for item in itens_ordenados:
        if peso_atual_mochila + item['peso'] <= capacidade_mochila:
            itens_na_mochila.append(item)
            peso_atual_mochila += item['peso']
            valor_atual_mochila += item['valor']
            logging.info(f"O elemento: {item['id']} foi adicionado a mochila.")
        else:
            logging.info(f"O elemento: {item['id']} ultrapassa requisitos.")

    return itens_na_mochila, valor_atual_mochila