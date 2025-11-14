produto1 = float(input("Infor o preço do produto1: "))
produto2 = float(input("Infor o preço do produto2: "))
produto3 = float(input("Infor o preço do produto3: "))

if produto1 == produto2 == produto3:
    print("Os produtos tem os mesmos valores!")

else:
    if produto1 < produto2 and produto1 < produto3:
        print("O produto 1 é mais barato!")
    elif produto2 < produto1 and produto2 < produto3:
        print("O produto 2 é mais barato")
    elif produto3 < produto1 and produto3 < produto2:
        print("O produto 3 é mais barato")