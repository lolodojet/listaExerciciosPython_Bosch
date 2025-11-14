litros = int(input("Quantos litros você abasteceu?: "))
tipoCombustivel = input("Informe o tipo de combustível que você usou, Álcool(A), Gasolina(G): ").upper()

precoGasolina = litros * 2.50
precoAlcool = litros * 1.90

if tipoCombustivel == "A" and litros <= 20:
    valorFinal = precoAlcool - (precoAlcool * (3/100))
elif tipoCombustivel == "A" and litros > 20:
    valorFinal = precoAlcool - (precoAlcool * (5/100))

elif tipoCombustivel == "G" and litros <= 20:
    valorFinal = precoGasolina - (precoGasolina * (4/100))
elif tipoCombustivel == "G" and litros > 20:
    valorFinal = precoGasolina - (precoGasolina * (6/100))
else:
    print("Tipo inválido. Digite A ou G")

print(f"Valor a pagar: R${valorFinal:.2f}")
