import time
import logging

# Podes importar as cores do teu ficheiro de utilitários se preferires
CYAN = '\033[96m'
RESET = '\033[0m'

def greedy_value(itens, capacidade):
    logging.info("Iniciando algoritmo Greedy por Valor (Amicioso)")
    print(f"{CYAN}A iniciar o algoritmo guloso por valor...{RESET}")

    # AQUI ESTÁ A MUDANÇA: Ordenamos apenas pelo 'valor' de forma decrescente
    itens_ordenados = sorted(itens, key=lambda x: x['valor'], reverse=True)
    logging.info("Itens ordenados por valor absoluto.")

    mochila = []
    peso_total = 0
    valor_total = 0

    for item in itens_ordenados:
        if peso_total + item['peso'] <= capacidade:
            mochila.append(item)
            peso_total += item['peso']
            valor_total += item['valor']
            print(f"{CYAN}[+] Item adicionado: {item['nome']} (Valor: {item['valor']}){RESET}")
        else:
            logging.info(f"Item {item['nome']} muito pesado para o espaço restante.")

    return mochila, valor_total