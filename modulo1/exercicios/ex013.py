print('CALCULO DE AUMENTO')
sal = float(input('Qual o seu salário atual? R$'))
taxa = int(input('Qual a taxa em porcentagem oferecida? %'))
aum = sal * taxa / 100
novosal = sal + aum
print ('{:.0f}% de R${:.2f} é igual a R${:.2f}, o seu novo salário é R${:.2f}.'.format(taxa, sal, aum, novosal))