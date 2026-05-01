from algoritmos import greedy_knapsack
from utilitarios import exibir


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
    print("A iniciar o algoritmo guloso para resolver o Problema da Mochila...\n")

    escolhidos, total = greedy_knapsack(lista_de_itens, capacidade_mochila)

    exibir(escolhidos, total)