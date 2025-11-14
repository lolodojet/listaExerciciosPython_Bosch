valor = int(input("Informe o valor do saque: "))

if valor >= 10 and valor <= 600:
    valorInicial = valor

    nota_100 = (valor // 100) 
    valor = valor % 100

    nota_50 = (valor // 50)
    valor = valor % 50
   
    nota_10 = valor // 10
    valor = valor % 10

    nota_5 = valor // 5
    valor = valor % 5

    nota_1 = valor // 1
    valor = valor % 1

    print(f"Para sacar a quantia de {valorInicial} o programa fornece: {nota_100} nota(s) de 100, {nota_50} nota(s) de 50, {nota_10} nota(s) de 10, {nota_5} nota(s) de 5 e {nota_1} nota(s) de 1 ")
  
else:
    print("Valor inválido! Informe um valor a partir de 10 reais e no máximo 600 reais")
