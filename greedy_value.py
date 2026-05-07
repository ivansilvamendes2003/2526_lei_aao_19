import logging

CYAN = '\033[96m'
RESET = '\033[0m'


def greedy_value(itens, capacidade):
    logging.info("Iniciando algoritmo Guloso por Valor Absoluto")
    print(f"{CYAN}A iniciar o algoritmo guloso por valor...{RESET}")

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

            print(
                f"{CYAN}[+] Item adicionado: {item['nome']} "
                f"(Valor: {item['valor']}){RESET}"
            )

            logging.info(f"Item adicionado: {item['nome']}")
        else:
            logging.info(f"Item rejeitado: {item['nome']}")

    return mochila, valor_total