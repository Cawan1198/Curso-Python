print ('CALCULO DE DESCONTO')
valor = float(input('Informe o valor do produto: R$'))
des1 = float(input('Qual o desconto oferecido: %'))
des2 = valor * des1 / 100
novvalor = valor - des2
print ('{:.0f}% de desconto de R${:.2f} vale R${:.2f} e o novo valor total é R${:.2f}'.format(des1, valor, des2, novvalor))