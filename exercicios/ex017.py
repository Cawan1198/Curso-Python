from math import hypot
co = float(input('Informe o valor do cateto oposto: '))
ca = float(input('Informe o valor do cateto adjacente: '))
hip = hypot(co , ca)
print ('O comprimento da hipotenusa é {:.2f}'.format(hip))