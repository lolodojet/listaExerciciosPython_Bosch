idade = [12, 25, 34, 43, 75, 16, 7, 18, 91, 10, 12, 24, 34, 19, 
         52, 13, 71, 18, 92, 14, 8, 22, 33, 11, 54, 15, 70, 18, 95, 12,
         16, 24, 31, 17, 50, 15, 71, 65, 60, 42]

altura = [1.62, 1.75, 1.58, 1.83, 1.91, 1.47, 1.66, 1.72, 1.59, 1.68,
 1.80, 1.55, 1.98, 1.69, 1.74, 1.57, 1.88, 1.95, 1.63, 1.52,
 1.70, 1.49, 1.77, 1.84, 1.60, 1.54, 1.73, 1.86, 1.67, 1.79]


media = sum(altura) / len(altura)

contador = 0

for i in range (30):
    if idade[i] > 13 and altura[i] < media:
        contador += 1
print(f"Média de altura: {media:.2f}")
print(f"Alunos com mais de 13 anos, abaixo da média: {contador}")