import math
area = float(input("Informe o tamanho da area em metros quadrados: "))

# Info das Latas
litroLata = 18
valorLata = 80
pinturaTotalLata = 108

# Info dos galões
litroGalao = 3.6
pinturaTotalGaloes = 21.6
valorGalao = 25

areaFolga = area + (area * (10/100))

# Calculo lata
calculoLata = areaFolga / pinturaTotalLata
quantidadeLatas = math.ceil(calculoLata)
valorFinal = valorLata * quantidadeLatas
print(f"Você precisará de {quantidadeLatas} latas e o preço total é: R${valorFinal} reais")

# Calculo galões
calculoGalao = areaFolga / pinturaTotalGaloes
quantidadeGaloes = math.ceil(calculoGalao)
valorFinalGalao = valorGalao * quantidadeGaloes
print(f"Você precisará de {quantidadeGaloes} galões e o preço total é: R${valorFinalGalao} reais")

# Calculo Latas e Galões
lataInteira = areaFolga // pinturaTotalLata
resto = areaFolga % pinturaTotalLata
galoesParaCobrir = math.ceil(resto / pinturaTotalGaloes )

precoFinal = (lataInteira * 80) + (galoesParaCobrir * valorGalao)
print(f"Você precisará de {lataInteira} latas, {galoesParaCobrir} galões para o resto e o preço total é: R${precoFinal} reais")


