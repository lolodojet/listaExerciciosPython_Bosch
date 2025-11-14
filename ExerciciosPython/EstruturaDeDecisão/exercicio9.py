num1 = int(input("Informe o primeiro numero: "))
num2 = int(input("Informe o segundo numero: "))
num3 = int(input("Informe o terceiro numero: "))

if num1 == num1 == num3:
    print("Os numeros são iguais")
else:
    if num1 >= num2 >= num3:
        print(f"A ordem é: {num1}, {num2}, {num3}")
    elif num1 >= num3 >= num2:
        print(f"A ordem é: {num1}, {num3}, {num2}")
    elif num2 >= num1 >= num3:
        print(f"A ordem é: {num2}, {num1}, {num3}")
    elif num2 >= num3 >= num1:
        print(f"A ordem é: {num2}, {num3}, {num1}")
    elif num3 >= num1 >= num2:
        print(f"A ordem é: {num3}, {num1}, {num2}")
    elif num3 >= num2 >= num1:
        print(f"A ordem é: {num3}, {num2}, {num1}")