print ('Vamos descobrir quantos cm e mm temos dentro da metragem escolhida')
m = float(input('Quantos metros você vai escolher: '))
cm = m * 100
mm = m * 1000
print ('Em {:.2f}m temos {:.0f}cm e {:.0f}mm.'.format(m, cm, mm))