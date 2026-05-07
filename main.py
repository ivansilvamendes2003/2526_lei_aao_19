import time
import logging

from greedy_ratio import greedy_knapsack as greedy_r
from greedy_value import greedy_value as greedy_v
from local_search_swap import local_search_swap
from local_search_insert import local_search_insertion
from tabu_search import tabu_search
from utilitarios import exibir


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='execucao.log',
    filemode='w'
)


lista_de_itens = [
    {"nome": "Telemóvel", "valor": 300, "peso": 3},
    {"nome": "Relógio de Pulso", "valor": 500, "peso": 4},
    {"nome": "Câmara Fotográfica", "valor": 600, "peso": 6},
    {"nome": "Portátil", "valor": 1000, "peso": 10},
    {"nome": "Tablet", "valor": 550, "peso": 5},
    {"nome": "Auriculares", "valor": 150, "peso": 1},
    {"nome": "Power Bank", "valor": 180, "peso": 2},
    {"nome": "Drone Compacto", "valor": 1300, "peso": 12},
    {"nome": "Livro Técnico", "valor": 100, "peso": 2},
    {"nome": "Consola Portátil", "valor": 1200, "peso": 9},
    {"nome": "Smartwatch", "valor": 400, "peso": 2},
    {"nome": "Coluna Bluetooth", "valor": 250, "peso": 3},
    {"nome": "Disco Externo", "valor": 350, "peso": 2},
    {"nome": "Monitor Portátil", "valor": 700, "peso": 7},
    {"nome": "Kit Ferramentas", "valor": 450, "peso": 5}
]

capacidade_mochila = 15


if __name__ == "__main__":

    print("=" * 50)
    print("COMPARATIVO DE ALGORITMOS - KP 0-1")
    print("=" * 50)

    # ---------------------------
    # 1. GREEDY RATIO
    # ---------------------------
    print("\n[1] Guloso por Razão")

    escolhidos_r, total_r = greedy_r(lista_de_itens, capacidade_mochila)
    exibir(escolhidos_r, total_r)

    # ---------------------------
    # 2. GREEDY VALUE
    # ---------------------------
    print("\n[2] Guloso por Valor")

    escolhidos_v, total_v = greedy_v(lista_de_itens, capacidade_mochila)
    exibir(escolhidos_v, total_v)

    # itens fora (base para local search)
    itens_fora = [
        item for item in lista_de_itens
        if item["nome"] not in [x["nome"] for x in escolhidos_r]
    ]

    # ---------------------------
    # 3. LOCAL SEARCH - SWAP
    # ---------------------------
    print("\n[3] Pesquisa Local (Swap)")

    inicio_swap = time.perf_counter()

    escolhidos_swap, total_swap = local_search_swap(
        escolhidos_r,
        itens_fora,
        capacidade_mochila
    )

    fim_swap = time.perf_counter()

    exibir(escolhidos_swap, total_swap)
    print(f"Tempo Swap: {fim_swap - inicio_swap:.6f}s")

    # ---------------------------
    # 4. LOCAL SEARCH - INSERT
    # ---------------------------
    print("\n[4] Pesquisa Local (Inserção)")

    escolhidos_ins, total_ins = local_search_insertion(
        escolhidos_r,
        itens_fora,
        capacidade_mochila
    )

    exibir(escolhidos_ins, total_ins)

    # ---------------------------
    # 5. TABU SEARCH
    # ---------------------------
    print("\n[5] Metaheurística: Tabu Search")

    inicio_tabu = time.perf_counter()

    escolhidos_tabu, total_tabu = tabu_search(
        lista_de_itens,
        capacidade_mochila
    )

    fim_tabu = time.perf_counter()

    exibir(escolhidos_tabu, total_tabu)
    print(f"Tempo Tabu: {fim_tabu - inicio_tabu:.6f}s")

    # ---------------------------
    # RESUMO FINAL
    # ---------------------------
    print("\n" + "=" * 50)
    print("RESUMO FINAL")
    print("=" * 50)

    print(f"Guloso Razão:       {total_r}")
    print(f"Guloso Valor:       {total_v}")
    print(f"Swap:               {total_swap}")
    print(f"Inserção:           {total_ins}")
    print(f"Tabu Search:        {total_tabu}")

    melhoria_swap = total_swap - total_r
    melhoria_tabu = total_tabu - total_r

    print("\nDiferenças:")
    print(f"Swap vs Razão:      {melhoria_swap}")
    print(f"Tabu vs Razão:      {melhoria_tabu}")
    print(f"Razão vs Valor:     {total_r - total_v}")

    # ---------------------------
    # RANKING
    # ---------------------------
    print("\nRanking de desempenho:")

    ranking = [
        ("Guloso Razão", total_r),
        ("Guloso Valor", total_v),
        ("Swap", total_swap),
        ("Inserção", total_ins),
        ("Tabu Search", total_tabu)
    ]

    for nome, valor in sorted(ranking, key=lambda x: x[1], reverse=True):
        print(f"{nome}: {valor}")