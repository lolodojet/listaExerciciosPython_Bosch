valorHora = float(input("Informe o valor que você ganha por hora: "))
horasTrabalhadas = float(input("Informe quantas horas você trabalhou este mês "))
salario = valorHora * horasTrabalhadas

impostoDeRenda = (salario * 11/100) 
inss = (salario * 8/100)
sindicato = (salario * 5/100)
salarioLiquido = salario - impostoDeRenda - inss - sindicato

print(f"O seu salário bruto esse mês foi: {salario}")
print(f"Foi pago de imposto de renda: R$ {impostoDeRenda}")
print(f"Foi pago de INSS: R$ {inss}")
print(f"Foi pago ao Sindicato: R$ {sindicato}")
print(f"Seu salário líquido foi: R${salarioLiquido}")
