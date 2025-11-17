listaNum = []
for i in range (20):
    num = int(input(f"Informe um valor {i+1}: "))
    listaNum.append(num)

listaPar = []
for num in listaNum:
    if num % 2 == 0:
        listaPar.append(num)

listaImpar = []
for num in listaNum:
    if num % 2 != 0:
        listaImpar.append(num)

print(f"Lista com os 20 números: {listaNum}")
print(f"Lista com os números pares: {listaPar}")
print(f"Lista com os números ímpares: {listaImpar}")