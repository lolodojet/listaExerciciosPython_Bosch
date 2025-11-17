num = int(input("Informe um numero inteiro menor do que 1000: "))

if num < 1000:
    unidade = num % 10  #   separa a unidade, pegando o resto, ex: 256 vai ficar 25,6 e vai pegar o 6
    dezenas = (num // 10) % 10  #  separa a dezena, divide inteiro ex: 256, vai ficar 25 dai vai dividir de novo, sobrando resto, sobra 5
    centenas = (num // 100) % 10    #  separa a centena, divide inteiro, ex: 256, vai ficar 20, dai vai dividir de novo pra sobrar resto 2 
else:
    print("Numero invalido")

print(f"{centenas} centenas, {dezenas} dezenas, {unidade} unidades")



