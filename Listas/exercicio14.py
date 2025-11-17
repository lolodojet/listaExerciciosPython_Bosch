perguntas = ["Telefonou para a vítima?", "Esteve no local do crime?","Mora perto da vítima?",
             "Devia para a vítima?","Já trabalhou com a vítima?"]

contador = 0
suspeita = 0

print("Use S (Sim) e N (Não) para responder!")

for i in range(5):
    resposta = input(f"{perguntas[i]} Informe sua resposta (S ou N): ").upper()
    
    if resposta == "S":
        contador += 1
        suspeita += 1
    elif resposta != "S" and resposta != "N":
        print("Letra inválida, use somente S para SIM ou N para NÃO!")
        exit()

if suspeita == 2:
    print("Suspeito")
elif suspeita == 3 or suspeita == 4:
    print("Cúmplice")
elif suspeita == 5:
    print("Assasino")
else:
    print("Inocente")