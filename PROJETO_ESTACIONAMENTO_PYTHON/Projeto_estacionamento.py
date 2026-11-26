
# SISTEMA DE ESTACIONAMENTO
# Professora: Micaella

# Constantes
CAPACIDADE = 20
VALOR_HORA = 8.00

# Variáveis
veiculos_estacionados = 0
faturamento = 0.0


# Função para registrar entrada
def registrar_entrada():
    global veiculos_estacionados

    if veiculos_estacionados < CAPACIDADE:
        placa = input("Digite a placa do veículo: ")

        veiculos_estacionados += 1

        print("\nEntrada registrada com sucesso!")
        print("Placa do veículo:", placa)

    else:
        print("\nEstacionamento lotado!")


# Função para registrar saída
def registrar_saida():
    global veiculos_estacionados
    global faturamento

    if veiculos_estacionados > 0:
        placa = input("Digite a placa do veículo: ")
        horas = float(input("Quantas horas o veículo ficou estacionado? "))

        valor = horas * VALOR_HORA

        print("\n===== COMPROVANTE =====")
        print("Placa:", placa)
        print("Horas estacionadas:", horas)
        print("Valor a pagar: R$", format(valor, ".2f"))

        faturamento += valor
        veiculos_estacionados -= 1

        print("Saída registrada com sucesso!")

    else:
        print("\nNão existem veículos estacionados!")


# Função para consultar vagas
def consultar_vagas():
    vagas_disponiveis = CAPACIDADE - veiculos_estacionados

    print("\n===== VAGAS DO ESTACIONAMENTO =====")
    print("Capacidade total:", CAPACIDADE)
    print("Veículos estacionados:", veiculos_estacionados)
    print("Vagas disponíveis:", vagas_disponiveis)


# Função para consultar faturamento
def consultar_faturamento():
    print("\n===== FATURAMENTO =====")
    print("Total arrecadado: R$", format(faturamento, ".2f"))


# Programa principal
while True:

    print("\n===== SISTEMA DE ESTACIONAMENTO =====")
    print("1 - Registrar entrada de veículo")
    print("2 - Registrar saída de veículo")
    print("3 - Consultar vagas disponíveis")
    print("4 - Consultar faturamento")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        registrar_entrada()

    elif opcao == "2":
        registrar_saida()

    elif opcao == "3":
        consultar_vagas()

    elif opcao == "4":
        consultar_faturamento()

    elif opcao == "0":
        print("\nSistema encerrado. Obrigado!")
        break

    else:
        print("\nOpção inválida! Tente novamente.")
