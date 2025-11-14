escolha = input("Escolha somente UMA das carnes em promoção, File Duplo (F), Alcatra (A), Picanha (P): ").upper()
valorFinal = 0

if escolha == "F":
    kg = float(input("Informe quantos Kg de File Duplo você comprou: "))
    if kg <= 5:
        valorFinal= 4.90 * kg
    elif kg > 5:
        valorFinal = 5.80 * kg

elif escolha == "A":
    kg = float(input("Informe quantos Kg de Alcatra você comprou: "))
    if kg <= 5:
        valorFinal = 5.90 * kg
    elif kg > 5:
        valorFinal = 6.80 * kg

elif escolha == "P":
    kg = float(input("Informe quantos Kg de Picanha você comprou: "))
    if kg <= 5:
        valorFinal = 6.90 * kg
    elif kg > 5:
        valorFinal = 7.80 * kg
else:
    print("Escolha inválida! Digite F, A ou P,")  
    exit()

valorSemDesconto = valorFinal

cartao = input("Possui cartão Tabajara? Sim (S), Não (N): ").upper()

if cartao == "S":
    desconto = (valorFinal * (5/100))
    valorFinal = valorFinal - (valorFinal * (5/100))
else:
    valorFinal = valorFinal

print("")
print("---- CUPOM FISCAL ----")
print(f"- O tipo de carne comprada: {escolha}")
print(f"- Quantidade Kg: {kg}")
print(f"- Preço total: R${valorSemDesconto:.2f}")
if cartao == 'S':
    print(f"- Valor do desconto: R${desconto:.2f}")
else:
    print(f"- Sem desconto!")
print(f"- O valor final da compra foi: R${valorFinal:.2f}")
print("----------------------")

