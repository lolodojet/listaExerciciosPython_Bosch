import math
area = float(input("Informe o tamanho da area em metros quadrados: "))
litroLata = 18
valorLata = 80
pinturaTotal = 54

if area <= 54:
    print(f"Você irá precisar de 1 lata e gastara {valorLata}")
else:
    calculo = area / pinturaTotal
    quantidadeLatas = math.ceil(calculo)
    valorFinal = valorLata * quantidadeLatas
    print(f"Você precisará de {quantidadeLatas} latas e o preço total é: R${valorFinal} reais")