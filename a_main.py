# Importacoes de bibliotecas internas

import os
import time
import csv

# Importacoes de bibliotecas modulares

from c_leitor_de_dados import carregar_instancia
from d_heuristicas_construtivas import heuristica_racio_peso, heuristica_valor_absoluto
from e_heuristicas_de_melhoria import heuristica_de_melhoria_insercao, heuristica_de_melhoria_troca
from f_metaheuristica_tabu import metaheuristica_pesquisa_tabu


# Criacao de Ferramentas para instancias

def verifica_diretorio(diretorio):
    os.makedirs(diretorio, exist_ok=True)


def tem_dados(nome_ficheiro):
    return os.path.exists(nome_ficheiro) and os.path.getsize(nome_ficheiro) > 0


def ver_ficheiro(nome_ficheiro):
    with open(nome_ficheiro, "r", encoding="utf-8") as ficheiro:
        linhas = ficheiro.readlines()

    for i, linha in enumerate(linhas):
        print(linha.strip())
        if i < len(linhas) - 1:
            comando = input("ENTER para continuar | Q para sair: ").upper()
            if comando == "Q":
                print("A sair da visualização...")
                break


def gerar_nome_versionado(nome_ficheiro):
    if not os.path.exists(nome_ficheiro):
        return nome_ficheiro
    base, ext = os.path.splitext(nome_ficheiro)
    i = 1
    while os.path.exists(f"{base}_{i}{ext}"):
        i += 1
    return f"{base}_{i}{ext}"


def gravar_dados(nome_ficheiro, resultados_obtidos, tentativas=3):
    cabecalho = ["Instancia", "Heuristica Racio", "Tempo Racio", "Heuristica Valor",
                 "Tempo Valor", "Melhoria Insercao", "Tempo Insercao", "Melhoria Troca",
                 "Tempo Troca", "Tabu", "Tempo Tabu"]

    for tentativa in range(tentativas):
        try:
            with open(nome_ficheiro, "w", newline="", encoding="utf-8") as ficheiro:
                writer = csv.writer(ficheiro)
                writer.writerow(cabecalho)
                writer.writerows(resultados_obtidos)

            if tem_dados(nome_ficheiro):
                print(f"Ficheiro gravado com sucesso: {nome_ficheiro}")
                return True

        except Exception:
            print(f"Erro ao gravar (tentativa {tentativa + 1})")
            time.sleep(0.5)

        print("Falhou gravação após várias tentativas.")
    return False


def gerir_ficheiro(diretorio, nome_base, resultados_obtidos):
    verifica_diretorio(diretorio)
    nome_ficheiro = os.path.join(diretorio, nome_base)

    if not tem_dados(nome_ficheiro):
        gravar_dados(nome_ficheiro, resultados_obtidos)
        return

    print("\nFicheiro já existe com dados")
    print("A - Sobrescrever")
    print("B - Ver ficheiro")
    print("C - Criar nova versão")
    escolha = input("Escolha: ").upper()
    if escolha == "A":
        gravar_dados(nome_ficheiro, resultados_obtidos)
    elif escolha == "B":
        ver_ficheiro(nome_ficheiro)
    elif escolha == "C":
        novo_nome = gerar_nome_versionado(nome_ficheiro)
        gravar_dados(novo_nome, resultados_obtidos)
    else:
        print("Opção inválida.")


# =====================================================================================
# Inicio do fluxo
# =====================================================================================

# Definicao de importacao de dados inicial

diretorio_de_instancias = "instancias"
diretorio_de_resultados = "resultados"
resultados_obtidos = []

lista_de_dados_de_instancias = sorted(os.listdir(diretorio_de_instancias))

for ficheiro in lista_de_dados_de_instancias:
    if not ficheiro.endswith(".txt"):
        continue

    caminho_de_ficheiro = os.path.join(diretorio_de_instancias, ficheiro)

    # Carregamento de ficheiros de dados
    print(f"\n{'=' * 60}\nInstancia carregada: {ficheiro}\n{'=' * 60}")
    valor_importado = carregar_instancia(caminho_de_ficheiro)
    elementos = valor_importado[0]
    capacidade_da_mochila = valor_importado[1]

    # Execucao de calculos heuristicos

    # Heuristica Construtiva - Gulosa por racio
    tempo_inicio = time.perf_counter()
    mochila_racio_peso, racio_peso = heuristica_racio_peso(elementos, capacidade_da_mochila)
    tempo_racio_peso = time.perf_counter() - tempo_inicio

    # Heuristica Construtiva - Gulosa por valor absoluto
    tempo_inicio = time.perf_counter()
    mochila_valor_absoluto, valor_absoluto = heuristica_valor_absoluto(elementos, capacidade_da_mochila)
    tempo_valor_absoluto = time.perf_counter() - tempo_inicio

    # Elementos fora da mochila
    elementos_fora_da_mochila = [e for e in elementos if e not in mochila_racio_peso]

    # Heuristica de Melhoria Local de Insercao
    tempo_inicio = time.perf_counter()
    mochila_insercao, melhoria_insercao = heuristica_de_melhoria_insercao(
        mochila_racio_peso,
        elementos_fora_da_mochila,
        capacidade_da_mochila
    )
    tempo_melhoria_insercao = time.perf_counter() - tempo_inicio

    # Heuristica de Melhoria Local de Troca
    tempo_inicio = time.perf_counter()
    mochila_troca, melhoria_troca = heuristica_de_melhoria_troca(
        mochila_racio_peso,
        elementos_fora_da_mochila,
        capacidade_da_mochila
    )
    tempo_melhoria_troca = time.perf_counter() - tempo_inicio

    # Heuristica de Pesquisa Tabu
    tempo_inicio = time.perf_counter()
    mochila_tabu, melhoria_tabu = metaheuristica_pesquisa_tabu(
        mochila_racio_peso,
        elementos_fora_da_mochila,
        capacidade_da_mochila
    )
    tempo_pesquisa_tabu = time.perf_counter() - tempo_inicio

    # Exportacao de resultados
    print(f"\n{'=' * 10}\nLista de resultados obtidos nas operações com instancias:\n{'=' * 10}")
    print(f"\n{'-' * 10}Resultados de operacoes com algoritmos heuristicos{'-' * 10}\n")
    print(f"O valor obtido com a heuristica gulosa de racio e peso e: ", racio_peso)
    print(f"O valor obtido com a heuristica gulosa de valor absoluto e: ", valor_absoluto)
    print(f"\n{'-' * 10}Resultados de operacoes com algoritmos de melhoria local{'-' * 10}\n")
    print(f"O valor obtido com a melhoria de pesquisa local de insercao e: ", melhoria_insercao)
    print(f"O valor obtido com a melhoria de pesquisa local de troca e: ", melhoria_troca)
    print(f"\n{'-' * 10}Resultados de operacoes com algoritmos metaheuristicos{'-' * 10}\n")
    print(f"O valor obtido com a melhoria de pesquisa tabu e: ", melhoria_tabu)

    # Armazenamento de resultados
    resultados_obtidos.append([
        ficheiro,
        racio_peso,
        tempo_racio_peso,
        valor_absoluto,
        tempo_valor_absoluto,
        melhoria_insercao,
        tempo_melhoria_insercao,
        melhoria_troca,
        tempo_melhoria_troca,
        melhoria_tabu,
        tempo_pesquisa_tabu
    ])

    time.sleep(1.5)

# Exportacao de resultados
gerir_ficheiro(diretorio_de_resultados, "resultados.csv", resultados_obtidos)  # Fora do loop propositado
# evita reescrever todas as vezes