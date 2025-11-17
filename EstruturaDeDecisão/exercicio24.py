num1 = float(input("Informe o primeiro número: "))
num2 = float(input("Informe o segundo número: "))

escolha = input("Qual operação deseja realizar? (+, -, *, /): ")

if escolha == "+":
    soma = num1 + num2
    print(soma)

    if soma % 2 == 0:
        print("O número é par")
    elif soma % 2 != 0:
        print("O número é ímpar")
        
    if soma < 0:
        print("O número é negativo")
    elif soma > 0:
        print("O número é positivo")

    if soma.is_integer():
        print("O numero é inteiro")
    else:
        print("O número é decimal")


if escolha == "-":
    subtracao = num1 - num2
    print(subtracao)

    if subtracao % 2 == 0:
        print("O número é par")
    elif subtracao % 2 != 0:
        print("O número é ímpar")
        
    if subtracao < 0:
        print("O número é negativo")
    elif subtracao > 0:
        print("O número é positivo")

    if subtracao.is_integer():
        print("O numero é inteiro")
    else:
        print("O número é decimal")

if escolha == "*":
    multiplicacao = num1 * num2
    print(multiplicacao)

    if multiplicacao % 2 == 0:
        print("O número é par")
    elif multiplicacao % 2 != 0:
        print("O número é ímpar")
        
    if multiplicacao < 0:
        print("O número é negativo")
    elif multiplicacao > 0:
        print("O número é positivo")

    if multiplicacao.is_integer():
        print("O numero é inteiro")
    else:
        print("O número é decimal")

if escolha == "/":
    divisao = num1 / num2
    print(divisao)

    if divisao % 2 == 0:
        print("O número é par")
    elif divisao % 2 != 0:
        print("O número é ímpar")
        
    if divisao < 0:
        print("O número é negativo")
    elif divisao > 0:
        print("O número é positivo")

    if divisao.is_integer():
        print("O numero é inteiro")
    else:
        print("O número é decimal")

else:
    print("Operação inválida!")