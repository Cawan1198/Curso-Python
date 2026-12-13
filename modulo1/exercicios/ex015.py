print ('-' * 16)
print ('Aluguel de carro')
print ('-' * 16)
aluguel = float(input('Cobramos R$60.00 por dia, esolha a quantidade de dias: '))
km = float(input('Cobramos R$0.50 por Km rodado, escolha o Km: '))
diaria = aluguel * 60
km1 = km * 0.50
total = diaria + km1
print ('A sua escolhe foi {:.0f} dias e {:.0f}Km'.format(aluguel, km))
print ('O valor total é de R${:.2f}'.format(total))
