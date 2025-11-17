lista = []
for i in range (4):
    nota = float(input(f"Informe suas notas {i+1}: "))
    lista.append(nota)

# poderia usar o sum(lista) que soma tudo de uma vez, e dividia por len(lista) que pega a quantidade de elemetentos da lista

media = (lista[0] + lista[1] + lista[2] + lista[3]) / 4

print(f"Notas: {lista}")
print(f"Sua média é: {media}")