medias = []

for aluno in range (10):
    notasAluno = []

    for i in range (4):
        notas = (float(input(f"Insira a nota {i + 1} do aluno {aluno+1}: ")))
        notasAluno.append(notas)

    media = sum(notasAluno) / 4
    medias.append(media)

aprovado = 0
for med in medias:
    if med >= 7:
        aprovado += 1
print(f"Alunos com média maior que 7: {aprovado}")