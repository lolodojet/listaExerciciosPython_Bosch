temperaturas = []
meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
         "setembro", "outubro", "novembro", "dezembro"]

contador = 0

for i in range(12):
    temp = float(input(f"Informe a temperatura média do mês {i+1}: "))
    temperaturas.append(temp)

media = sum(temperaturas) / len(temperaturas)
print(f"Média anual das temperaturas: {media:.2f}°C")