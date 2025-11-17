vetor = ["a", "e", "i", "o", "u", "b", "c", "d", "e", "f"]
consoantes = 0
for letra in vetor:
    # poderia ter usado if letra no in ["a", "e", "i", "o", "u"]
    if letra != "a" and letra != "e" and letra != "i" and letra != "o" and letra != "u":
        consoantes += 1
        print(letra)
print(f"Quantidade de consoantes: {consoantes}")

