horasTrabalhadas = int(input("Informe quantas horas trabalhadas: "))
valorHora = float(input("Informe o valor da hora: "))

salario = horasTrabalhadas * valorHora
inss = (salario * 10/100)
sindicato = (salario * 3/100)
fgts = (salario * 11/100)

imposto = 0
impostoDeRenda = 0

if salario <= 900:
    imposto = 0
    impostoDeRenda = 0
elif salario <= 1500:
    imposto = 5
    impostoDeRenda = salario* (5/100)
elif salario <=2500:
    imposto = 10
    impostoDeRenda = salario* (10/100)
elif salario > 2500:
    imposto = 20
    impostoDeRenda = salario* (20/100)

descontos = impostoDeRenda + inss + sindicato
salarioLiquido = salario - descontos

print(f"Salário Bruto: {salario:.2f}")
print(f"Imposto de Renda: {imposto}% valor: R$ {impostoDeRenda:.2f}")
print(f"FGTS: 11% valor: R$: {fgts:.2f}")
print(f"Sindicato 3% valor: R$ {sindicato:.2f}")
print(f"Total de descontos: {descontos:.2f}")
print(f"O salario liquido é: R$ {salarioLiquido:.2f}")
