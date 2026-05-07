import logging

CYAN = '\033[96m'
RESET = '\033[0m'


def greedy_knapsack(itens, capacidade):
    logging.info("Iniciando algoritmo Guloso por Razão Valor/Peso")
    print(f"{CYAN}A iniciar o algoritmo guloso por razão...{RESET}")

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

            print(
                f"{CYAN}[+] Item adicionado: {item['nome']} "
                f"({peso_atual}/{capacidade}){RESET}"
            )

            logging.info(f"Item adicionado: {item['nome']}")
        else:
            logging.info(f"Item rejeitado: {item['nome']}")

    logging.info(f"Valor final obtido: {valor_total}")

    return mochila, valor_total