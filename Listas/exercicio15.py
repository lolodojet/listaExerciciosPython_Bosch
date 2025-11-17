valores = []
for i in range (6):
    notas = (float(input(f"Insira as notas: ")))
    valores.append(notas)
    if notas < 0:
        print("O valor não pode ser armazenado")
        exit()

print(f"Quantidade de valores lidos: {len(valores)}")
print()

print(f"Valores informados: {valores}")
print()

for i in reversed(valores):
    print(f"Valores na ordem inversa: {i}")
print()

soma = sum(valores)
print(f"A soma dos valores: {soma}")
print()

media = sum(valores) / 6
print(f"{media:.2f}")
print()

for nota in valores:
    if nota > media:
        print(f"Valores acima da média calculada: {nota}")
    elif nota < 7:
        print(f"Valores abaixo de sete: {nota}")
print()

print("Programa Encerrado. Obrigado(a)!")