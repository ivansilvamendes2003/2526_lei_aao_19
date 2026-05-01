def exibir (itens_escolhidos, valor_total):
    print("-" * 30)
    print("Itens na Mochila:")

    for item in itens_escolhidos:
        print(item)

    print("-" * 30)
    print(f"Valor Total Acumulado: {valor_total}")