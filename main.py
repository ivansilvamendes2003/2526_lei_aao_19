import time
from greedy_ratio import greedy_knapsack as greedy_r
from greedy_value import greedy_value as greedy_v
from local_search_switch import local_search_swap
from utilitarios import exibir

# Lista de itens e capacidade
lista_de_itens = [
    {"nome": "Telemóvel", "valor": 300, "peso": 3},
    {"nome": "Relógio de Pulso", "valor": 500, "peso": 4},
    {"nome": "Câmara Fotográfica", "valor": 600, "peso": 6},
    {"nome": "Portátil", "valor": 1200, "peso": 8},
    {"nome": "Tablet", "valor": 700, "peso": 5},
    {"nome": "Auriculares", "valor": 150, "peso": 1},
    {"nome": "Power Bank", "valor": 200, "peso": 2},
    {"nome": "Drone Compacto", "valor": 1500, "peso": 10},
    {"nome": "Livro Técnico", "valor": 100, "peso": 2},
    {"nome": "Consola Portátil", "valor": 900, "peso": 7},
    {"nome": "Smartwatch", "valor": 400, "peso": 2},
    {"nome": "Coluna Bluetooth", "valor": 250, "peso": 3},
    {"nome": "Disco Externo", "valor": 350, "peso": 2},
    {"nome": "Monitor Portátil", "valor": 800, "peso": 6},
    {"nome": "Kit Ferramentas", "valor": 450, "peso": 5}
]

capacidade_mochila = 15

if __name__ == "__main__":
    print("=" * 50)
    print("COMPARATIVO DE ALGORITMOS - KP 0-1")
    print("=" * 50)

    # --- 1. GULOSO POR RAZÃO ---
    print("\n[1] Executando: Guloso por Razão (Base para Pesquisa Local)")
    escolhidos_r, total_r = greedy_r(lista_de_itens, capacidade_mochila)
    exibir(escolhidos_r, total_r)

    # --- 2. GULOSO POR VALOR ---
    print("\n" + "-" * 30)
    print("[2] Executando: Guloso por Valor")
    escolhidos_v, total_v = greedy_v(lista_de_itens, capacidade_mochila)
    exibir(escolhidos_v, total_v)

    # --- 3. PESQUISA LOCAL (MELHORAMENTO) ---
    print("\n" + "-" * 30)
    print("[3] Executando: Pesquisa Local (Swap) a partir do Guloso por Razão")

    # Identificar itens que ficaram de fora no primeiro algoritmo
    itens_fora = [item for item in lista_de_itens if item not in escolhidos_r]

    inicio_pl = time.perf_counter()
    escolhidos_opt, total_opt = local_search_swap(escolhidos_r, itens_fora, capacidade_mochila)
    fim_pl = time.perf_counter()

    exibir(escolhidos_opt, total_opt)
    print(f"Tempo da Pesquisa Local: {fim_pl - inicio_pl:.6f}s")

    # --- RESUMO FINAL ---
    print("\n" + "=" * 50)
    print("RESUMO DE RESULTADOS")
    print("=" * 50)
    print(f"Guloso Razão:       {total_r}")
    print(f"Guloso Valor:       {total_v}")
    print(f"Pesquisa Local:     {total_opt}")

    melhoria = total_opt - total_r
    if melhoria > 0:
        print(f"\nA Pesquisa Local melhorou a solução inicial em {melhoria} unidades de valor!")
    else:
        print("\nA Pesquisa Local manteve a solução (já era um ótimo local).")