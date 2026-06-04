import os
import time
import csv


# Criacao de Ferramentas para instancias

def verifica_diretorio(diretorio):
    os.makedirs(diretorio, exist_ok=True)


def tem_dados(caminho_ficheiro):
    return os.path.exists(caminho_ficheiro) and os.path.getsize(caminho_ficheiro) > 0


def ver_ficheiro(caminho_ficheiro):
    with open(caminho_ficheiro, "r", encoding="utf-8") as ficheiro_aberto:
        linhas_ficheiro = ficheiro_aberto.readlines()

    for indice_linha, linha in enumerate(linhas_ficheiro):
        print(linha.strip())

        if indice_linha < len(linhas_ficheiro) - 1:
            comando = input("ENTER para continuar | Q para sair: ").upper()

            if comando == "Q":
                print("A sair da visualização...")
                break


def gerar_nome_versionado(caminho_ficheiro):

    if not os.path.exists(caminho_ficheiro):
        return caminho_ficheiro

    nome_sem_extensao, extensao = os.path.splitext(caminho_ficheiro)

    numero_versao = 1

    while os.path.exists(f"{nome_sem_extensao}_{numero_versao}{extensao}"):
        numero_versao += 1

    return f"{nome_sem_extensao}_{numero_versao}{extensao}"


def gravar_dados(caminho_ficheiro, resultados_das_instancias, numero_tentativas=3):

    cabecalho = [
        "Instancia",
        "SO",
        "SI",
        "SE",
        "% Desvio",
        "Tempo"
    ]

    for tentativa in range(numero_tentativas):

        try:
            with open(caminho_ficheiro, "w", newline="", encoding="utf-8") as ficheiro_aberto:

                escritor_csv = csv.writer(ficheiro_aberto)

                escritor_csv.writerow(cabecalho)
                escritor_csv.writerows(resultados_das_instancias)

            if tem_dados(caminho_ficheiro):
                print(f"Ficheiro gravado com sucesso: {caminho_ficheiro}")
                return True

        except Exception:
            print(f"Erro ao gravar (tentativa {tentativa + 1})")
            time.sleep(0.5)

    print("Falhou gravação após várias tentativas.")
    return False


def gerir_ficheiro(diretorio, nome_base, resultados_das_instancias):

    verifica_diretorio(diretorio)

    caminho_ficheiro = os.path.join(diretorio, nome_base)

    if not tem_dados(caminho_ficheiro):
        gravar_dados(caminho_ficheiro, resultados_das_instancias)
        return

    print("\nFicheiro já existe com dados")
    print("A - Sobrescrever")
    print("B - Ver ficheiro")
    print("C - Criar nova versão")

    escolha = input("Escolha: ").upper()

    if escolha == "A":
        gravar_dados(caminho_ficheiro, resultados_das_instancias)

    elif escolha == "B":
        ver_ficheiro(caminho_ficheiro)

    elif escolha == "C":
        novo_caminho_ficheiro = gerar_nome_versionado(caminho_ficheiro)
        gravar_dados(novo_caminho_ficheiro, resultados_das_instancias)

    else:
        print("Opção inválida.")


# Calculo de desvio de solucao otima e solucao encontrada

def calcular_desvio_percentual(solucao_otima, solucao_encontrada):
    if solucao_otima == 0:
        return 0
    else:
        return (solucao_otima - solucao_encontrada) / solucao_otima * 100


# Mostrar resumo da solucao na consola

def apresentar_resumo_solucao(itens_escolhidos, valor_total):
    peso_total = sum(item["peso"] for item in itens_escolhidos)

    print("-" * 40)
    print(f"Número de itens escolhidos: {len(itens_escolhidos)}")
    print(f"Peso total: {peso_total}")
    print(f"Valor total acumulado: {valor_total}")
    print("-" * 40)