pesoPeixe = float(input("Informe o peso de peixes: "))

if pesoPeixe > 50:
    excesso = pesoPeixe - 50
    multa = excesso * 4
    print(f"A quantidade de kilos em excesso foi: {excesso} e a multa a se pagar é: {multa}")
else:
    print("Não excedeu o limite de quilos. Sem multas a pagar!")