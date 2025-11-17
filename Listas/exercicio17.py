saltos = []

nome = input('Insira o nome do atleta: ')
while nome != '':    
    for i in range(5):
        salto = float(input(f'Insira o valor do {i + 1}° salto: '))
        saltos.append(salto)
   
    media = sum(saltos) / 5

    print()
    print(f"Seu nome: {nome}")
    print(f"Primeiro Salto: {saltos[0]}m")
    print(f"Primeiro Salto: {saltos[1]}m")
    print(f"Primeiro Salto: {saltos[2]}m")
    print(f"Primeiro Salto: {saltos[3]}m")
    print(f"Primeiro Salto: {saltos[4]}m")
    print(f"A média é: {media}")

    print()
    print("Resultado Final:")
    print(f"Atleta: {nome}")
    print(f"Saltos: {saltos}")

    nome = input('Insira o nome do atleta: ')
print("Nenhum nome informado. Programa Encerrado!")