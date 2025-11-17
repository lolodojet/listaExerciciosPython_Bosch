nota1 = float(input("Informe a primeira nota: "))
nota2 = float(input("Informe a segunda nota: "))

media = (nota1 + nota2) / 2
print(media)

if media >= 9 and media <= 10:
    conceito = "A"
    situacao = "Aprovado"
elif media >= 7.5 and media < 9.0:
    conceito = "B"
    situacao = "Aprovado"
elif media >= 6 and media < 7.5:
    conceito = "C"
    situacao = "Aprovado"
elif media >= 4 and media < 6:
    conceito = "D"
    situacao = "Reprovado"
elif media < 4 and media >= 0:
    conceito = "E"
    situacao = "Reprovado"

print(f"Informações: Nota 1: {nota1} | Nota 2: {nota2} | Média: {media} | Conceito: {conceito} | Situação: {situacao}")
