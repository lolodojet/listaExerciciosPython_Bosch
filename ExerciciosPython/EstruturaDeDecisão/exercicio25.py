suspeita = 0

pergunta_1 = input("Telefonou para a vítima?: ").upper()
if pergunta_1 == "SIM":
    suspeita += 1
elif pergunta_1 != "SIM" and pergunta_1!= "NAO":
    print("Resposta Inválida. Responda Sim ou Não!")
    exit()

pergunta_2 = input("Esteve no local do crime?: ").upper()
if pergunta_2 == "SIM":
    suspeita += 1
elif pergunta_2 != "SIM" and pergunta_2!= "NAO":
    print("Resposta Inválida. Responda Sim ou Não!")
    exit()

pergunta_3 = input("Mora perto da vítima?:  ").upper()
if pergunta_3 == "SIM":
    suspeita += 1
elif pergunta_3 != "SIM" and pergunta_3!= "NAO":
    print("Resposta Inválida. Responda Sim ou Não!")
    exit()

pergunta_4 = input("Devia para a vítima?: ").upper()
if pergunta_4 == "SIM":
    suspeita += 1
elif pergunta_4 != "SIM" and pergunta_4!= "NAO":
    print("Resposta Inválida. Responda Sim ou Não!")
    exit()

pergunta_5 = input("Já trabalhou com a vítima?: ").upper()
if pergunta_5 == "SIM":
    suspeita += 1
elif pergunta_5 != "SIM" and pergunta_5!= "NAO":
    print("Resposta Inválida. Responda Sim ou Não!")
    exit()

if suspeita == 2:
    print("Suspeito")
elif suspeita == 3 or suspeita == 4:
    print("Cúmplice")
elif suspeita == 5:
    print("Assasino")
else:
    print("Inocente")