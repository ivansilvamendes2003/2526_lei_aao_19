import time

#Mostrar itens na consola
def apresenta_na_consola(itens_escolhidos, valor_total):

    print("-" * 40)
    print("Itens na Mochila:")

    for item in itens_escolhidos:
        print(
            f"Item {item['id']} | "
            f"Valor: {item['valor']} | "
            f"Peso: {item['peso']}"
        )

    print("-" * 40)
    print(f"Valor Total Acumulado: {valor_total}")

#Calculo de desvio de solucao otima e solucao encontrada
def calculo_desvio_so_se(so, se):
    if so == 0:
        return 0
    else:
        return (so - se) / so * 100

#Obter solucao inicial
def calculo_solucao_inicial(greedy, instancia, capacidade):
    _, si = greedy(instancia, capacidade)
    return si

#Obter a solucao melhorada
def calculo_solucao_melhorada(tabu, instancia, capacidade):
    inicio = time.perf_counter()

    _, se = tabu(instancia, capacidade)

    tempo = time.perf_counter() - inicio

    return se, tempo