import logging

#Definicao de heuristica gulosa que agrupa por valor e peso

def heuristica_racio_peso (elementos, capacidade_da_mochila):
    logging.info("A iniciar algoritmo guloso por razão de valor e peso de cada elemento escolhido!")
    print("A iniciar algoritmo guloso por razão de valor e peso de cada elemento escolhido!")

    lista_ordenada = sorted(elementos, key=lambda elemento: elemento['valor'] / elemento['peso'], reverse=True)

    conteudo_atual_da_mochila = []
    peso_atual_da_mochila = 0           #Estes valores iniciam o array da mochila, o peso e o valor, que vao ser acumulados abaixo
    valor_atual_da_mochila = 0

    for elemento in lista_ordenada:
        if peso_atual_da_mochila + elemento['peso'] <= capacidade_da_mochila:
            conteudo_atual_da_mochila.append(elemento)
            peso_atual_da_mochila += elemento['peso']
            valor_atual_da_mochila += elemento['valor']
            logging.info(f"O elemento: {elemento['id']} foi adicionado a mochila.")
        else:
            logging.info(f"O elemento: {elemento['id']} ultrapassa requisitos.")

    logging.info(f"Valor final da mochila com heuristica por razão de valor e peso: {valor_atual_da_mochila}")

    return conteudo_atual_da_mochila, valor_atual_da_mochila

#Definicao de heuristica gulosa por valor absoluto do item escolhido

def heuristica_valor_absoluto (elementos, capacidade_da_mochila):
    logging.info("A iniciar algoritmo guloso por valor absoluto de cada elemento escolhido!")
    print("A iniciar algoritmo guloso por valor absoluto de cada elemento escolhido!")

    lista_ordenada = sorted(elementos, key=lambda elemento: elemento['valor'], reverse=True)

    conteudo_atual_da_mochila = []
    peso_atual_da_mochila = 0       #Estes valores iniciam o array da mochila, o peso e o valor, que vao ser acumulados abaixo
    valor_atual_da_mochila = 0

    for elemento in lista_ordenada:
        if peso_atual_da_mochila + elemento['peso'] <= capacidade_da_mochila:
            conteudo_atual_da_mochila.append(elemento)
            peso_atual_da_mochila += elemento['peso']
            valor_atual_da_mochila += elemento['valor']
            logging.info(f"O elemento: {elemento['id']} foi adicionado a mochila.")
        else:
            logging.info(f"O elemento: {elemento['id']} ultrapassa requisitos.")

    return conteudo_atual_da_mochila, valor_atual_da_mochila