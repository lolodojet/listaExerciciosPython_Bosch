kg_morango = float(input("Informe quantos Kg de morango você comprou: "))
kg_maca = float(input("Informe quantos Kg de maça você comprou: "))
valorMorango = 0
valorMaca = 0

if kg_morango <= 5:
    valorMorango = 2.50 * kg_morango
elif kg_morango > 5:
    valorMorango = 2.20 * kg_morango

if kg_maca <= 5:
    valorMaca = 1.80 * kg_maca
elif kg_maca > 5:
    valorMaca = 1.50 * kg_maca

kilosTotal = kg_morango + kg_maca
valorCompra = valorMaca + valorMorango

if kilosTotal > 8 or valorCompra > 25:
    valorFinal = valorCompra - (valorCompra * (10/100))
else:
    valorFinal = valorCompra
print(f"O valor final é: R${valorFinal:.2f}")


