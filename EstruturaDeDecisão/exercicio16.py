import math
a = int(input("Informe o valor de a: "))
b = int(input("Informe o valor de b: "))
c = int(input("Informe o valor de c: "))

delta = b ** 2 - (4 * a * c)

if delta < 0:
    print("A equação não possui raízes reais. Programa Encerrado")
elif delta == 0:
    print("A equação possui apenas uma raiz real.")
    x = -b / (2 * a)
    print(f"a raiz é {x}")
elif delta > 0:
    print("A equação possui duas raízes reais.")
    x1 = (-b + math.sqrt(delta)) / (2 * a)
    x2 = (-b - math.sqrt(delta)) / (2 * a)
    print(f"As raízes são x1 = {x1} e x2 = {x2}")