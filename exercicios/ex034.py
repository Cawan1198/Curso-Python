sal = float(input('Qual o seu salário atual? R$'))
if sal >= 1250:
    aum = sal * 10 / 100
    novsal = sal + aum
    print('Como o seu salário é superior a R$1250.00 você recebeu 10% de aumento, e o seu novo salário é R${:.2f}'.format(novsal))
else:
    aum = sal * 15 / 100
    novsal = sal + aum
    print('Como o seu salário é inferior a R$1250.00 você recebeu 15% de aumento, e o seu novo salário é R${:.2f}'.format(novsal))