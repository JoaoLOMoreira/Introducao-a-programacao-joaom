def exibe_menu():
    print("1 - Café preto (R$3,00)")
    print("2 - Capuccino (R$5,00)")
    print("3 - Chocolate quente (R$4,50)")

def obter_opcao():
    return int(input("Digite a opção desejada: "))

def obter_valor_pago():
    return float(input("Digite o valor pago: "))

def verificar_preco(opcao):
    if opcao == 1:
        return 3.00
    elif opcao == 2:
        return 5.00
    elif opcao == 3:
        return 4.50
    else:
        return 0.00

def calcular_troco(valor_pago, valor_a_pagar):
    valor = valor_pago - valor_a_pagar
    if valor > 0:
        return "Seu troco é de: " + str(valor)
    else:
        valor = valor * -1
        return "Ainda faltam: R$" + str(valor) + " para pagar"

def exibir_recibo(valor_a_pagar, valor_pago, troco):
    print("=============================================================")
    print("Valor a pagar: R$", valor_a_pagar)
    print("Valor pago: R$", valor_pago)
    print(troco)
    print("Obrigado pela compra!")
    print("=============================================================")

exibe_menu()
opcao = obter_opcao()
valor_pago = obter_valor_pago()
valor_a_pagar = verificar_preco(opcao)
troco = calcular_troco(valor_pago, valor_a_pagar)
exibir_recibo(valor_a_pagar, valor_pago, troco)