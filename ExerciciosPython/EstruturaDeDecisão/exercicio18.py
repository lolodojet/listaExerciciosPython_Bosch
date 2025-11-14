dia = int(input("Informe um dia (dd/mm/aaaa) - Dia: "))
mes = int(input("Informe um mês (dd/mm/aaaa) - Mês: "))
ano = int(input("Informe um ano (dd/mm/aaaa) - Ano: "))

if mes < 1 or mes > 12 or dia < 1:
    print("Data inválida")

elif mes == 2:
    if (ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0)) and dia <= 29:
        print("Data válida")

    elif (ano % 4 != 0 or (ano % 100 == 0 and ano % 400 != 0)) and dia <= 28:
        print("Data válida")

    else:
        print("Data inválida")

elif (mes == 4 or mes == 6 or mes == 9 or mes == 11) and dia <= 30:
    print("Data válida")

elif (mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12) and dia <=31:
    print("Data válida")

else:
    print("Data inválida")

