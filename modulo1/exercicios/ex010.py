print ('Conversor de R$ -> U$.')
real = float(input('Qual valor deseja converter? R$'))
dolar = real / 5.95
print ('R${:.0f} convertidos valem U${:.2f}.'.format(real, dolar))