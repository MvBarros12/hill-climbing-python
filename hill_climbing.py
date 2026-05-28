# ==========================================
# HILL CLIMBING EM PYTHON
# ==========================================
# Autor: Michel Vieira
#
# Nesta versão o usuário pode:
# - Escolher o tamanho do array
# - Escolher preenchimento automático
# - Ou preenchimento manual
# - O array terá entre 15 e 30 posições
# - Valores permitidos entre 0 e 100
# - A posição inicial será aleatória
#
# Melhorias adicionadas:
# - Tratamento de erros (evita quebra com letras)
# - Validação de valores entre 0 e 100
# - Código mais seguro e organizado
# ==========================================

# ------------------------------------------
# IMPORTANDO BIBLIOTECA
# ------------------------------------------

import random

# ------------------------------------------
# FUNÇÃO PARA LER NÚMEROS INTEIROS
# ------------------------------------------

def ler_inteiro(mensagem):

    while True:

        try:

            valor = int(input(mensagem))
            return valor

        except ValueError:

            print("ERRO: Digite apenas números inteiros.")

# ------------------------------------------
# FUNÇÃO PARA VALIDAR INTERVALO
# ------------------------------------------

def ler_numero_intervalo(mensagem, minimo, maximo):

    while True:

        valor = ler_inteiro(mensagem)

        if minimo <= valor <= maximo:

            return valor

        else:

            print(f"ERRO: Digite um valor entre {minimo} e {maximo}.")

# ------------------------------------------
# 1. ESCOLHENDO O TAMANHO DO ARRAY
# ------------------------------------------

tamanho = ler_numero_intervalo(
    "Digite o tamanho do array (15 até 30): ",
    15,
    30
)

# ------------------------------------------
# 2. ESCOLHENDO O MODO DE PREENCHIMENTO
# ------------------------------------------

print("\nComo deseja preencher o array?")
print("1 - Automático (números aleatórios)")
print("2 - Manual")

opcao = input("\nEscolha uma opção: ")

# Lista do terreno
terreno = []

# ------------------------------------------
# PREENCHIMENTO AUTOMÁTICO
# ------------------------------------------

if opcao == "1":

    for i in range(tamanho):

        valor = random.randint(0, 100)
        terreno.append(valor)

# ------------------------------------------
# PREENCHIMENTO MANUAL
# ------------------------------------------

elif opcao == "2":

    print("\nDigite os valores do array (0 até 100):\n")

    for i in range(tamanho):

        valor = ler_numero_intervalo(
            f"Valor da posição {i}: ",
            0,
            100
        )

        terreno.append(valor)

# ------------------------------------------
# OPÇÃO INVÁLIDA
# ------------------------------------------

else:

    print("\nERRO: Opção inválida.")
    exit()

# ------------------------------------------
# 3. POSIÇÃO INICIAL ALEATÓRIA
# ------------------------------------------

posicao_atual = random.randint(0, tamanho - 1)

# ------------------------------------------
# MOSTRANDO O ARRAY
# ------------------------------------------

print("\n========== TERRENO GERADO ==========\n")

print(terreno)

print(f"\nPosição inicial aleatória: {posicao_atual}")
print(f"Valor inicial: {terreno[posicao_atual]}")

# ------------------------------------------
# INÍCIO DO HILL CLIMBING
# ------------------------------------------

print("\n========== INÍCIO DO HILL CLIMBING ==========\n")

passo = 1

# ------------------------------------------
# 4. HILL CLIMBING
# ------------------------------------------

while True:

    # Valor atual
    valor_atual = terreno[posicao_atual]

    # Valores padrão dos vizinhos
    vizinho_esquerda = float('-inf')
    vizinho_direita = float('-inf')

    # --------------------------------------
    # VIZINHO ESQUERDO
    # --------------------------------------

    if posicao_atual > 0:

        vizinho_esquerda = terreno[posicao_atual - 1]

    # --------------------------------------
    # VIZINHO DIREITO
    # --------------------------------------

    if posicao_atual < tamanho - 1:

        vizinho_direita = terreno[posicao_atual + 1]

    # --------------------------------------
    # MOSTRA O PROCESSO
    # --------------------------------------

    print(f"PASSO {passo}")
    print(f"Array: {terreno}")
    print(f"Posição atual: {posicao_atual}")
    print(f"Valor atual: {valor_atual}")

    print(f"Vizinho esquerdo: {vizinho_esquerda}")
    print(f"Vizinho direito: {vizinho_direita}")

    # --------------------------------------
    # ESCOLHE O MELHOR VIZINHO
    # --------------------------------------

    melhor_valor = valor_atual
    nova_posicao = posicao_atual

    # Verifica esquerda
    if vizinho_esquerda > melhor_valor:

        melhor_valor = vizinho_esquerda
        nova_posicao = posicao_atual - 1

    # Verifica direita
    if vizinho_direita > melhor_valor:

        melhor_valor = vizinho_direita
        nova_posicao = posicao_atual + 1

    # --------------------------------------
    # MOVE OU FINALIZA
    # --------------------------------------

    if nova_posicao != posicao_atual:

        if nova_posicao < posicao_atual:

            print("Decisão: subiu para a ESQUERDA")

        else:

            print("Decisão: subiu para a DIREITA")

        posicao_atual = nova_posicao

    else:

        print("Decisão: PAROU (ótimo local encontrado)")
        break

    print("-" * 50)

    passo += 1

# ------------------------------------------
# 5. RESULTADO FINAL
# ------------------------------------------

print("\n========== RESULTADO FINAL ==========\n")

print(f"Posição final do agente: {posicao_atual}")
print(f"Valor encontrado pelo agente: {terreno[posicao_atual]}")

# ------------------------------------------
# 6. COMPARAÇÃO COM O ÓTIMO GLOBAL
# ------------------------------------------

melhor_global = max(terreno)

posicao_global = terreno.index(melhor_global)

print(f"\nMaior valor do array: {melhor_global}")
print(f"Posição do ótimo global: {posicao_global}")

# Verifica se encontrou o ótimo global
if terreno[posicao_atual] == melhor_global:

    print("\nO agente encontrou o ÓTIMO GLOBAL.")

else:

    print("\nO agente ficou preso em um ÓTIMO LOCAL.")
