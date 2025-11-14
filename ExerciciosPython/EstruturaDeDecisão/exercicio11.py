salario = float(input("Informe o seu salário, R$: "))

if salario <= 280:
    aumento = salario * (20/100)
    novoSalario = salario + aumento
    print(f"Seu salário antes do reajuste {salario}, o percentual de aumento aplicado: 20%, valor do aumento: {aumento}, salário pós aumento: R$ {novoSalario}")

elif salario > 280 and salario < 700:
    aumento = salario * (15/100)
    novoSalario = salario + aumento
    print(f"Seu salário antes do reajuste {salario}, o percentual de aumento aplicado: 15%, valor do aumento: {aumento}, salário pós aumento: R$ {novoSalario}")

elif salario > 700 and salario < 1500:
    aumento = salario * (10/100)
    novoSalario = salario + aumento
    print(f"Seu salário antes do reajuste {salario}, o percentual de aumento aplicado: 10%, valor do aumento: {aumento}, salário pós aumento: R$ {novoSalario}")

elif salario > 1500:
    aumento = salario * (5/100)
    novoSalario = salario + aumento
    print(f"Seu salário antes do reajuste {salario}, o percentual de aumento aplicado: 5%, valor do aumento: {aumento}, salário pós aumento: R$ {novoSalario}")

