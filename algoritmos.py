import time
import logging

# Cores ANSI
CYAN = '\033[96m'
RESET = '\033[0m'

# 1. Configuração do Log para Ficheiro (Completo)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='execucao.log',  # Cria o ficheiro automaticamente
    filemode='w'  # 'w' para sobrescrever a cada execução
)


def greedy_knapsack(itens, capacidade):
    logging.info("Iniciando algoritmo Greedy para Mochila")
    print(f"{CYAN}A iniciar o algoritmo guloso...{RESET}")

    # Ordenação
    itens_ordenados = sorted(itens, key=lambda x: x['valor'] / x['peso'], reverse=True)
    logging.info("Itens ordenados por razão valor/peso.")

    mochila = []
    peso_atual = 0
    valor_total = 0

    for item in itens_ordenados:
        logging.info(f"Analisando item: {item['nome']} (Peso: {item['peso']})")

        time.sleep(0.3)  # Simulação de processamento

        if peso_atual + item['peso'] <= capacidade:
            mochila.append(item)
            peso_atual += item['peso']
            valor_total += item['valor']
            # No terminal, apenas um feedback curto
            print(f"{CYAN}[+] Item adicionado: {item['nome']} ({peso_atual}/{capacidade}){RESET}")
            logging.info(f"Item {item['nome']} ADICIONADO.")
        else:
            logging.info(f"Item {item['nome']} REJEITADO por falta de espaço.")

    logging.info(f"Fim da execução. Valor total: {valor_total}")
    print(f"\n{CYAN}Concluído! Valor Total: {valor_total}{RESET}")

    return mochila, valor_total