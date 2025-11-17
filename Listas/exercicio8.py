idade = []
altura = []

for pessoa in range (5):
    idades = int(input(f"Informe a idade da pessoa {pessoa+1}: "))
    idade.append(idades)

    alturas = float(input(f"Informe a altura da pessoa {pessoa+1}: "))
    altura.append(alturas)

print()
print(f"Idade na ordem informada: {idade}")
print(f"Altura na ordem informada: {altura}")
print()

idade.reverse()
altura.reverse()
print(f"Idade na ordem inversa: {idade}")
print(f"Altura na ordem inversa: {altura}")
