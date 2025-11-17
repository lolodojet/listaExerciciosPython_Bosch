#  Os intervalos
contador = [0]*9 

qtd = int(input("Quantos vendedores? "))

for i in range(qtd):
    vendasBrutas = float(input(f"Vendas brutas do vendedor {i+1}: "))
    salario = 200 + vendasBrutas * 0.9
    print(f"O salário com acréscimo dos 9%: R${salario}")
    # divido por 100, sobrando o valor inteiro. Ex: 275 -> 2, subtraindo por 2, fica 0, caindo no primeiro indice da lista
    indice = int(salario // 100) - 2

    # Vai deixar os valores acima no último índice
    if indice > 8:
        indice = 8
    
    # Vai deixar os valores menos no primeiro índice
    if indice < 0:
        indice = 0

    # conta quantas vezes a faixa de valor aparece, caso mais de um vendendor entre na mesma faixa de salário, soma mais 1
    contador[indice] += 1

faixa = [
    "200 - 299",
    "300 - 399",
    "400 - 499",
    "500 - 599",
    "600 - 699",
    "700 - 799",
    "800 - 899",
    "900 - 999",
    "1000 ou mais"
]

print("Vendedores por intervalo de salário")
for i in range(9):
    print(f"{faixa[i]}: {contador[i]} vendedores")

