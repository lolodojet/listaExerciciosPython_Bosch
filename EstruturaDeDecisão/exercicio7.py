num1 = int(input("Informe o primeiro numero: "))
num2 = int(input("Informe o segundo numero: "))
num3 = int(input("Informe o terceiro numero: "))

if num1 == num2 == num3:
    print("Os numeros são iguais")

else:
    if num1 > num2 and num1 > num3:
        print("O primeiro número é maior")
    elif num2 > num1 and num2 > num3:
        print("O segundo número é maior")
    elif num3 > num1 and num3 > num2:
        print("O terceiro número é maior")

    if num1 < num2 and num1 < num3:
        print("O primeiro número é menor")
    elif num2 < num1 and num2 < num3:
        print("O segundo número é menor")
    elif num3 < num1 and num3 < num2:
        print("O terceiro número é menor")

    if num1 == num2 != num3:
        print("O primeiro e o segundo numero são iguais")
    elif num2 == num3 != num1:
        print("O segundo e terceiro numero são iguais")
    elif num1 == num3 != num2:
        print("O primeiro e o terceiro numero são iguais")